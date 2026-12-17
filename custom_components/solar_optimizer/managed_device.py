""" A ManagedDevice represent a device than can be managed by the optimisatiion algorithm"""
import logging
import math
from datetime import datetime, timedelta, time

from homeassistant.core import HomeAssistant, Context
from homeassistant.helpers.template import Template
from homeassistant.components.select import SelectEntity
from homeassistant.const import STATE_OFF, STATE_ON, STATE_UNAVAILABLE, STATE_UNKNOWN

from homeassistant.components.light import DOMAIN as LIGHT_DOMAIN
from homeassistant.components.fan import DOMAIN as FAN_DOMAIN

from .const import (
    get_tz,
    name_to_unique_id,
    get_template_or_value,
    get_safe_float,
    convert_to_template_or_value,
    CONF_ACTION_MODE_ACTION,
    CONF_ACTION_MODE_EVENT,
    CONF_ACTION_MODES,
    CONF_MAX_ON_TIME_OFFPEAK_MIN,
    CONF_OFFPEAK_POWER,
    CONF_OFFPEAK_USE_ENTITY,
    CONF_OFFPEAK_TIME,
    CONF_ACTIVE_SWITCH_IS_OVERRIDE,
    ConfigurationError,
    EVENT_TYPE_SOLAR_OPTIMIZER_CHANGE_POWER,
    EVENT_TYPE_SOLAR_OPTIMIZER_STATE_CHANGE,
    EVENT_TYPE_SOLAR_OPTIMIZER_ENABLE_STATE_CHANGE,
    EVENT_TYPE_SOLAR_OPTIMIZER_ACTION,
)

ACTION_ACTIVATE = "Activate"
ACTION_DEACTIVATE = "Deactivate"
ACTION_CHANGE_POWER = "ChangePower"

# Entity domains that require attribute to change power
POWERED_ENTITY_DOMAINS_NEED_ATTR = (
    LIGHT_DOMAIN,
    FAN_DOMAIN,
)

_LOGGER = logging.getLogger(__name__)

async def do_service_action(
    hass: HomeAssistant,
    entity_id,
    action_type,
    service_name,
    current_power,
    requested_power,
    convert_power_divide_factor,
    context: Context | None = None,
):
    """Activate an entity via a service call"""

    if service_name is None or len(service_name) == 0:
        _LOGGER.info(
            "No service name defined for entity %s. Cannot call service",
            entity_id,
        )
        return

    _LOGGER.info("Calling service %s for entity %s", service_name, entity_id)
    parties = service_name.split("/")
    if len(parties) < 2:
        raise ConfigurationError(
            f"Incorrect service declaration for entity {entity_id}. Service {service_name} should be formatted with: 'domain/action[/option:value]'"
        )

    service_data = {}
    domain = parties[0]
    action = parties[1]
    parameter = parties[2] if len(parties) == 3 else None

    attributes = "value" # default data key for most entities

    if action_type == ACTION_CHANGE_POWER:
        value = round(requested_power / convert_power_divide_factor)
        if parameter:
            attributes = parameter
        service_data = {attributes: value}
    else:
        if parameter:
            args = parameter.split(":")
            if len(args) >= 2:
                service_data = {args[0]: args[1]}

    target = {
        "entity_id": entity_id,
    }

    try:
        # Passing our own context lets Home Assistant's history/logbook trace this
        # state change back to Solar Optimizer instead of leaving it unattributed -
        # see ManagedDeviceSwitch.async_added_to_hass which sets the same context on
        # its own entity state.
        await hass.services.async_call(
            domain, action, service_data=service_data, target=target, context=context
        )
    except Exception as err:  # pylint: disable=broad-except
        _LOGGER.exception(err)

    # Also send an event to inform
    do_event_action(
        hass,
        entity_id,
        action_type,
        current_power,
        requested_power,
        EVENT_TYPE_SOLAR_OPTIMIZER_CHANGE_POWER if action_type == ACTION_CHANGE_POWER else EVENT_TYPE_SOLAR_OPTIMIZER_STATE_CHANGE,
        context,
    )


def do_event_action(
    hass: HomeAssistant,
    entity_id,
    action_type,
    current_power,
    requested_power,
    event_type: str,
    context: Context | None = None,
):
    """Activate an entity via an event"""
    _LOGGER.info(
        "Sending event %s with action %s for entity %s with requested_power %s and current_power %s",
        event_type,
        action_type,
        entity_id,
        requested_power,
        current_power,
    )

    hass.bus.fire(
        event_type=event_type,
        event_data={
            "action_type": action_type,
            "requested_power": requested_power,
            "current_power": current_power,
            "entity_id": entity_id,
        },
        context=context,
    )


class ManagedDevice:
    """A Managed device representation"""

    def __init__(self, hass: HomeAssistant, device_config, coordinator):
        """Initialize a manageable device"""
        self._now = None  # For testing purpose only
        self._current_tz = get_tz(hass)

        self._hass = hass
        self._coordinator = coordinator
        self._name = device_config.get("name")
        self._unique_id = name_to_unique_id(self._name)
        self._entity_id = device_config.get("entity_id")
        self._power_entity_id = device_config.get("power_entity_id")
        # Display-only: real consumption sensor shown in the card, never used by the algorithm
        self._measured_power_entity_id = device_config.get("measured_power_entity_id")
        self._power_max = convert_to_template_or_value(hass, device_config.get("power_max"))
        self._offpeak_power = convert_to_template_or_value(hass, device_config.get(CONF_OFFPEAK_POWER))

        self._power_min = (
            int(device_config.get("power_min"))
            if device_config.get("power_min") is not None
            else -1
        )
        self._power_step = (
            int(device_config.get("power_step"))
            if device_config.get("power_step") is not None
            else 0
        )
        self._can_change_power = self._power_min >= 0
        self._convert_power_divide_factor = int(
            device_config.get("convert_power_divide_factor") or 1
        )

        self._current_power = self._requested_power = 0
        duration_min = float(device_config.get("duration_min"))
        self._duration_sec = round(duration_min * 60)
        self._duration_power_sec = round(
            float(device_config.get("duration_power_min") or duration_min) * 60
        )

        self._duration_stop_sec = round(
            float(device_config.get("duration_stop_min") or duration_min) * 60
        )

        if device_config.get("check_usable_template"):
            self._check_usable_template = Template(
                device_config.get("check_usable_template"), hass
            )
        else:
            # If no template for usability, the device is supposed to be always usable
            self._check_usable_template = Template("{{ True }}", hass)
        if device_config.get("check_active_template"):
            self._check_active_template = Template(
                device_config.get("check_active_template"), hass
            )
        else:
            template_string = (
                "{{ is_state('" + self._entity_id + "', '" + STATE_ON + "') }}"
            )
            self._check_active_template = Template(template_string, hass)
        self._next_date_available_power = self._next_date_available = self.now
        self._action_mode = device_config.get("action_mode")
        self._activation_service = device_config.get("activation_service")
        self._deactivation_service = device_config.get("deactivation_service")
        self._change_power_service = device_config.get("change_power_service")

        self._battery_soc = None
        self._battery_soc_threshold = convert_to_template_or_value(hass, device_config.get("battery_soc_threshold") or 0)

        self._max_on_time_per_day_min = convert_to_template_or_value(hass, device_config.get("max_on_time_per_day_min") or 60 * 24)
        self._max_on_time_offpeak_min = convert_to_template_or_value(hass, device_config.get(CONF_MAX_ON_TIME_OFFPEAK_MIN))
        self._on_time_sec = 0

        self._min_on_time_per_day_min = convert_to_template_or_value(hass, device_config.get("min_on_time_per_day_min") or 0)

        self._offpeak_use_entity = device_config.get(CONF_OFFPEAK_USE_ENTITY) is True
        self._last_offpeak_error: tuple[str | None, str] | None = None
        offpeak_time = device_config.get(CONF_OFFPEAK_TIME)
        self._offpeak_time = None

        if offpeak_time and not self._offpeak_use_entity:
            self._offpeak_time = datetime.strptime(offpeak_time, "%H:%M").time()

        if self.is_active:
            self._requested_power = self._current_power = self.power_max if not self._can_change_power else self._power_min

        self._enable = True

        self._forced_end_time: datetime | None = None

        # Manual override tracking (see trigger_manual_override/clear_override):
        # _last_commanded_state remembers the last on/off state Solar Optimizer itself
        # requested, so a later mismatch with the real state can be recognized as a
        # manual override, and a later match again can be recognized as the user having
        # put the device back the way SO wanted it.
        self._last_commanded_state: bool | None = self.is_active
        self._override_active: bool = False
        self._override_since: datetime | None = None
        self._override_baseline_state: bool | None = None
        # Off by default: SO puts back the device as it decides, like it always did.
        # On: a manual change of the device is respected as an override (see the
        # "Respect manual changes" switch).
        self._respect_manual_changes: bool = False
        # Off by default: the SO "Active" switch is a plain command the algorithm may revert.
        # On: with respect_manual_changes, it is respected as an override like a change on the device.
        self._active_switch_is_override: bool = device_config.get(CONF_ACTIVE_SWITCH_IS_OVERRIDE) is True
        self._last_context: Context | None = None

        # Some checks
        # A minimum daily runtime requires a configured off-peak source.
        if self.min_on_time_per_day_sec > 0 and not (
            self._offpeak_time or self._offpeak_use_entity
        ):
            msg = (
                f"configuration of device ${self.name} is incorrect. "
                "min_on_time_per_day_sec requires an off-peak time or enabled entity"
            )
            _LOGGER.error("%s - %s", self, msg)
            raise ConfigurationError(msg)

        if self.min_on_time_per_day_sec > self.max_on_time_per_day_sec:
            msg = f"configuration of device ${self.name} is incorrect. min_on_time_per_day_sec should < max_on_time_per_day_sec"
            _LOGGER.error("%s - %s", self, msg)
            raise ConfigurationError(msg)

        try:
            self.offpeak_power
            self.max_on_time_offpeak_sec
        except ConfigurationError as err:
            _LOGGER.error("%s - invalid off-peak configuration: %s", self, err)
            raise

        self._priority_entity = None

    async def _apply_action(self, action_type: str, requested_power=None):
        """Apply an action to a managed device.
        This method is a generical method for activate, deactivate, change_requested_power
        """
        _LOGGER.debug(
            "Applying action %s for entity %s. requested_power=%s",
            action_type,
            self._entity_id,
            requested_power,
        )

        if requested_power is None:
            requested_power = self._requested_power

        if action_type == ACTION_ACTIVATE:
            self._last_commanded_state = True
        elif action_type == ACTION_DEACTIVATE:
            self._last_commanded_state = False

        # A fresh Context per action, shared with the resulting service/event call and
        # with our own switch entity's state write, so Home Assistant's history/logbook
        # can trace the change back to Solar Optimizer instead of leaving it unattributed.
        context = self._last_context = Context()

        if self._action_mode == CONF_ACTION_MODE_ACTION:
            method = None
            entity_id = self._entity_id
            if action_type == ACTION_ACTIVATE:
                method = self._activation_service
                self.reset_next_date_available(action_type)
                if self._can_change_power:
                    self.reset_next_date_available_power()
            elif action_type == ACTION_DEACTIVATE:
                method = self._deactivation_service
                self.reset_next_date_available(action_type)
            elif action_type == ACTION_CHANGE_POWER:
                assert (
                    self._can_change_power
                ), f"Equipment {self._name} cannot change its power. We should not be there."
                method = self._change_power_service
                entity_id = self._power_entity_id
                self.reset_next_date_available_power()

            self._announce_action(action_type, method, entity_id, requested_power, context)
            await do_service_action(
                self._hass,
                entity_id,
                action_type,
                method,
                self._current_power,
                requested_power,
                self._convert_power_divide_factor,
                context,
            )
        elif self._action_mode == CONF_ACTION_MODE_EVENT:
            self._announce_action(action_type, None, self._entity_id, requested_power, context)
            do_event_action(
                self._hass,
                self._entity_id,
                action_type,
                self._current_power,
                requested_power,
                EVENT_TYPE_SOLAR_OPTIMIZER_CHANGE_POWER,
                context,
            )
        else:
            raise ConfigurationError(
                f"Incorrect action_mode declaration for entity '{self._entity_id}'. Action_mode '{self._action_mode}' is not supported. Use one of {CONF_ACTION_MODES}"
            )

        self._current_power = requested_power

    def _announce_action(self, action_type: str, service: str | None, entity_id: str, requested_power, context: Context):
        """Fire the solar_optimizer_action event before applying an action. Being the first
        event of the Context, it becomes its origin and the logbook describes the change of
        the device as triggered by Solar Optimizer. service is the configured service of the
        device (None in event mode)."""
        self._hass.bus.async_fire(
            EVENT_TYPE_SOLAR_OPTIMIZER_ACTION,
            {
                "device_name": self._name,
                "entity_id": entity_id,
                "action": action_type,
                "service": service,
                "requested_power": requested_power,
            },
            context=context,
        )

    async def activate(self, requested_power=None):
        """Use this method to activate this ManagedDevice"""
        return await self._apply_action(ACTION_ACTIVATE, requested_power)

    async def deactivate(self):
        """Use this method to deactivate this ManagedDevice"""
        if self._forced_end_time is not None:
            _LOGGER.info("%s - deactivate: clearing active forced_end_time timer", self.name)
            self._forced_end_time = None
            # Notifie le switch HA pour qu'il mette à jour l'attribut forced_end_time
            self.publish_enable_state_change()
        return await self._apply_action(ACTION_DEACTIVATE, 0)

    async def start_forced(self, duration_hours: float | None = None) -> None:
        """Force the activation of this device for an optional duration (in hours).
        Sets enable=False and activates the device. The forced_end_time is set if duration is given."""
        self.set_enable(False)
        if duration_hours is not None:
            self._forced_end_time = self.now + timedelta(hours=float(duration_hours))
            _LOGGER.info("%s - start_forced with duration=%.1fh, end_time=%s", self.name, duration_hours, self._forced_end_time)
        else:
            self._forced_end_time = None
            _LOGGER.info("%s - start_forced without duration limit", self.name)
        await self.activate()

    async def stop_forced(self) -> None:
        """Stop the forced activation of this device. Clears the timer and deactivates."""
        _LOGGER.info("%s - stop_forced", self.name)
        self._forced_end_time = None
        await self.deactivate()
        # Notifie le switch HA pour qu'il mette à jour ses attributs (forced_end_time → null)
        self.publish_enable_state_change()

    async def expire_forced_activation(self) -> bool:
        """Called periodically to check if the forced timer has expired.
        If so, deactivates the device and re-enables SO management.
        Returns True if the timer expired and the device was stopped."""
        if self._forced_end_time is None or self.now < self._forced_end_time:
            return False
        _LOGGER.info("%s - Forced activation timer expired, stopping and re-enabling SO management", self.name)
        self._forced_end_time = None
        await self.deactivate()
        self.set_enable(True)
        return True

    async def change_requested_power(self, requested_power, current_power=None):
        """Use this method to change the requested power of this ManagedDevice"""
        return await self._apply_action(ACTION_CHANGE_POWER, requested_power)

    def reset_next_date_available(self, action_type):
        """Incremente the next availability date to now + _duration_sec"""
        if action_type == ACTION_ACTIVATE:
            self._next_date_available = self.now + timedelta(seconds=self._duration_sec)
        else:
            self._next_date_available = self.now + timedelta(
                seconds=self._duration_stop_sec
            )

        _LOGGER.debug(
            "Next availability date for %s is %s", self._name, self._next_date_available
        )

    def reset_next_date_available_power(self):
        """Incremente the next availability date for power change to now + _duration_power_sec"""
        self._next_date_available_power = self.now + timedelta(
            seconds=self._duration_power_sec
        )
        _LOGGER.debug(
            "Next availability date for power change for %s is %s",
            self._name,
            self._next_date_available_power,
        )
        """Lors d'un changement de puissance, si _next_date_available ne respect pas
        le temps min de puissance, on le remet à jour pour assusrer un temps min à la
        nouvelle puissance avant de pouvoir autoriser une coupure"""
        if self._next_date_available <= self._next_date_available_power:
            self._next_date_available = self._next_date_available_power
            _LOGGER.info(
                "Mise à jour de Next availability date suite au changmement de puissance %s is %s",
                self._name,
                self._next_date_available,
            )

    def set_current_power_with_device_state(self):
        """Set the current power according to the real device state"""
        if not self.is_active:
            self._current_power = 0
            _LOGGER.debug(
                "Set current_power to 0 for device %s cause not active", self._name
            )
            return

        if not self._power_entity_id:
            # No power monitoring entity configured: fall back to the planning value
            # (power_max for a fixed device, power_min otherwise) since it's the best
            # estimate we have of the real consumption.
            self._current_power = self.power_max if not self._can_change_power else self._power_min
            _LOGGER.debug(
                "Set current_power to %s for device %s cause active and no power_entity_id configured",
                self._current_power,
                self._name,
            )
            return

        power_entity_state = self._hass.states.get(self._power_entity_id)
        if not power_entity_state or power_entity_state.state in [None, STATE_UNKNOWN, STATE_UNAVAILABLE]:
            # Fall back to the planning value (power_max for a fixed device, power_min
            # otherwise) while the real measurement is unavailable.
            self._current_power = self.power_max if not self._can_change_power else self._power_min
            _LOGGER.debug(
                "Set current_power to %s for device %s cause power_entity_id state is %s",
                self._current_power,
                self._name,
                power_entity_state,
            )
            return

        if self._power_entity_id.startswith(POWERED_ENTITY_DOMAINS_NEED_ATTR):
            # TODO : move this part to device initialisation, make new instance variable
            service_name = self._change_power_service # retrieve attribute from power service
            parties = self._change_power_service.split("/")
            if len(parties) < 2:
                raise ConfigurationError(
                    f"Incorrect service declaration for power entity. Service {service_name} should be formatted with: 'domain/action/attribute'"
                )
            parameter = parties[2]
            power_entity_value = power_entity_state.attributes[parameter]
        else:
            power_entity_value = power_entity_state.state

        self._current_power = round(
            float(power_entity_value) * self._convert_power_divide_factor
        )
        _LOGGER.debug(
            "Set current_power to %s for device %s cause can_change_power and amps is %s",
            self._current_power,
            self._name,
            power_entity_value,
        )

    def set_enable(self, enable: bool):
        """Enable or disable the ManagedDevice for Solar Optimizer"""
        _LOGGER.info("%s - Set enable=%s", self.name, enable)
        self._enable = enable
        # Re-enabling (by the user, an automation calling the Enable switch, or the
        # forced-activation timer expiring) always clears a pending manual override:
        # there is nothing left to protect the user's action from once SO is back in
        # control.
        if enable and self._override_active:
            self._override_active = False
            self._override_since = None
            self._override_baseline_state = None
        # Resuming control: the real state becomes the new reference. Whatever happened
        # while SO was not managing the device is not an override, otherwise the stale
        # last command re-triggers one right away (and loops at every re-enable).
        if enable:
            self._last_commanded_state = self.is_active
        self.publish_enable_state_change()

    def trigger_manual_override(self, baseline: bool | None = None) -> None:
        """Called either by the coordinator, when the underlying entity's real on/off
        state no longer matches what Solar Optimizer itself last commanded, or directly
        by the 'Active' switch when the user (or an automation) toggles it by hand.
        Pauses SO management for this device, reusing the existing Enable flag, until
        the override is cleared (see clear_override and clear_override_if_resolved).

        `baseline` is the state Solar Optimizer had last requested *before* this
        override, i.e. the state that, if the real device returns to it, means the
        override is resolved. When omitted (the coordinator-detected case), it defaults
        to `_last_commanded_state`, which at that point still holds SO's last real
        decision. Callers that go through activate()/deactivate() to apply the manual
        change themselves (which overwrites `_last_commanded_state`) must capture and
        pass that previous value explicitly."""
        if self._override_active:
            return
        _LOGGER.info(
            "%s - Manual override detected (real state differs from what Solar Optimizer commanded). Pausing management.",
            self.name,
        )
        self._override_active = True
        self._override_since = self.now
        self._override_baseline_state = baseline if baseline is not None else self._last_commanded_state
        self.set_enable(False)

    def clear_override(self) -> None:
        """Clear an active manual override and resume Solar Optimizer management for
        this device. Called when the daily reset time is reached, when the user (or an
        automation) turns the Enable switch back on, when the solar_optimizer.clear_override
        service is called, or automatically once the device's real state matches again
        what Solar Optimizer last requested (see clear_override_if_resolved)."""
        if not self._override_active:
            return
        _LOGGER.info("%s - Manual override cleared, resuming Solar Optimizer management", self.name)
        self._override_active = False
        self._override_since = None
        self._override_baseline_state = None
        self.set_enable(True)

    def clear_override_if_resolved(self) -> bool:
        """Called periodically by the coordinator. If an override is active and the
        device's real state now matches what Solar Optimizer had last requested before
        the override, the override is considered resolved and is cleared automatically.
        Returns True if the override was cleared."""
        if not self._override_active:
            return False
        if self._override_baseline_state is not None and self.is_active == self._override_baseline_state:
            self.clear_override()
            return True
        return False

    def set_respect_manual_changes(self, respect: bool) -> None:
        """Turn on/off the manual override feature for this device. Turning it off
        releases a pending override so SO manages the device again."""
        _LOGGER.info("%s - Set respect_manual_changes=%s", self.name, respect)
        self._respect_manual_changes = respect
        if not respect:
            self.clear_override()

    @property
    def respect_manual_changes(self) -> bool:
        """True if a manual change of the device is respected as an override"""
        return self._respect_manual_changes

    @property
    def active_switch_override(self) -> bool:
        """True if turning the SO "Active" switch on or off is respected as an override"""
        return self._respect_manual_changes and self._active_switch_is_override

    def check_for_manual_override(self, ignore_waiting: bool = False) -> None:
        """Called periodically by the coordinator to detect a manual override: the
        underlying entity changed state without Solar Optimizer having commanded it.
        Does nothing for a device already disabled (whatever the reason, including an
        already active override or an explicit forced activation) or still waiting out
        its own last command's debounce delay (unless `ignore_waiting`, used when the
        underlying entity has just changed state: if it no longer matches the last
        command, the change was not made by SO). Does nothing (and releases a pending
        override) when manual changes are not respected for this device."""
        if not self._respect_manual_changes:
            self.clear_override()
            return
        if self.clear_override_if_resolved():
            return
        if not self._enable or self._forced_end_time is not None or (self.is_waiting and not ignore_waiting):
            return
        if self._last_commanded_state is not None and self.is_active != self._last_commanded_state:
            self.trigger_manual_override()

    def set_override_state(self, active: bool, since: datetime | None, baseline: bool | None = None) -> None:
        """Restore the manual override state (used at HA restart)"""
        self._override_active = active
        self._override_since = since
        self._override_baseline_state = baseline

    def set_forced_end_time(self, end_time: datetime | None) -> None:
        """Restore the forced_end_time (used at HA restart)"""
        self._forced_end_time = end_time

    def set_on_time(self, on_time_sec: int):
        """Set the time the underlying device was on per day"""
        _LOGGER.info("%s - Set on_time=%s", self.name, on_time_sec)
        self._on_time_sec = on_time_sec

    def set_requested_power(self, requested_power: int):
        """Set the requested power of the ManagedDevice"""
        self._requested_power = requested_power

    @property
    def is_enabled(self) -> bool:
        """return true if the managed device is enabled for solar optimisation"""
        return self._enable

    @property
    def override_active(self) -> bool:
        """True if a manual override is currently pausing Solar Optimizer management"""
        return self._override_active

    @property
    def override_since(self) -> "datetime | None":
        """The datetime the current manual override started, or None"""
        return self._override_since

    @property
    def last_commanded_state(self) -> "bool | None":
        """The last on/off state Solar Optimizer itself requested via activate()/deactivate()"""
        return self._last_commanded_state

    @property
    def last_context(self) -> "Context | None":
        """The Context of the last action Solar Optimizer applied to this device,
        shared with the entity that mirrors its state so history/logbook can trace
        changes back to Solar Optimizer (see switch.py)."""
        return self._last_context

    @property
    def override_baseline_state(self) -> "bool | None":
        """The on/off state Solar Optimizer had requested before the current manual
        override started (None if there is no active override). The override is
        considered resolved once the device's real state matches this again."""
        return self._override_baseline_state

    @property
    def forced_end_time(self) -> "datetime | None":
        """Returns the end time of the forced activation, or None if no forced activation"""
        return self._forced_end_time

    @property
    def is_active(self) -> bool:
        """Check if device is active by getting the underlying state of the device"""
        result = self._check_active_template.async_render(context={})
        if result:
            _LOGGER.debug("%s is active", self._name)

        return result

    def check_usable(self, check_battery=True) -> bool:
        """Check if the device is usable. The battery is checked optionally"""
        if self._on_time_sec >= self.max_on_time_per_day_sec:
            _LOGGER.debug(
                "%s is not usable due to max_on_time_per_day_min exceeded %d >= %d",
                self._name,
                self._on_time_sec,
                self.max_on_time_per_day_sec,
            )
            result = False
        else:
            context = {}
            now = self.now
            result = self._check_usable_template.async_render(context)
            if self._can_change_power:
                result = result and now >= self._next_date_available_power
            else:
                result = result and now >= self._next_date_available

            if not result:
                _LOGGER.debug("%s is not usable", self._name)

            if result and check_battery and self._battery_soc is not None and self.battery_soc_threshold is not None:
                if self._battery_soc < self.battery_soc_threshold:
                    result = False
                    _LOGGER.debug(
                        "%s is not usable due to battery soc threshold (%s < %s)",
                        self._name,
                        self._battery_soc,
                        self.battery_soc_threshold,
                    )

        return result

    @property
    def is_usable(self) -> bool:
        """A device is usable for optimisation if the check_usable_template returns true and
        if the device is not waiting for the end of its cycle and if the battery_soc_threshold is >= battery_soc
        and the _max_on_time_per_day_sec is not exceeded"""
        return self.check_usable(True)

    @property
    def should_be_forced_offpeak(self) -> bool:
        """True is we are offpeak and the max_on_time is not exceeded"""
        if not self._offpeak_use_entity and not self._offpeak_time:
            return False

        offpeak_entity_state = (
            self._get_offpeak_entity_state() if self._offpeak_use_entity else None
        )

        try:
            if not self.check_usable(False):
                return False
            max_offpeak_sec = self.max_on_time_offpeak_sec
        except (ConfigurationError, TypeError, ValueError) as err:
            _LOGGER.error("%s - invalid off-peak configuration: %s", self._name, err)
            return False

        if self._offpeak_use_entity:
            in_offpeak_period = offpeak_entity_state == STATE_ON
        else:
            if self._offpeak_time is None:
                return False
            if self._offpeak_time >= self._coordinator.raz_time:
                in_offpeak_period = (
                    self.now.time() >= self._offpeak_time
                    or self.now.time() < self._coordinator.raz_time
                )
            else:
                in_offpeak_period = (
                    self.now.time() >= self._offpeak_time
                    and self.now.time() < self._coordinator.raz_time
                )

        return (
            in_offpeak_period
            and self._on_time_sec < self.max_on_time_per_day_sec
            and self._on_time_sec < max_offpeak_sec
            and self._on_time_sec < self.min_on_time_per_day_sec
        )

    @property
    def is_waiting(self):
        """A device is waiting if the device is waiting for the end of its cycle"""
        result = self.now < self._next_date_available

        if result:
            _LOGGER.debug("%s is waiting", self._name)

        return result

    @property
    def name(self):
        """The name of the ManagedDevice"""
        return self._name

    @property
    def unique_id(self):
        """The id of the ManagedDevice"""
        return self._unique_id

    @property
    def power_max(self):
        """The power max of the managed device"""
        return get_template_or_value(self._hass, self._power_max)

    @property
    def offpeak_power_configured(self) -> bool:
        """True when an explicit off-peak power is configured (value or template)."""
        return self._offpeak_power is not None

    @property
    def offpeak_power(self):
        """The explicit power setpoint used during off-peak forcing.

        Kept as an alias of `offpeak_setpoint` for backward compatibility
        (external calls and existing tests)."""

        return self.offpeak_setpoint

    @property
    def offpeak_setpoint(self):
        """The resolved off-peak power setpoint for the current cycle.

        This is the single source of truth for the off-peak setpoint: it renders
        the template (if any), applies the `power_max` fallback and validates the
        value. It must be resolved once per coordinator cycle and the result
        reused for both `activate` and `change_requested_power`.

        Raises `ConfigurationError` when the device cannot change its power and
        an off-peak power is configured, or when the resolved value is invalid."""
        if not self._can_change_power:
            if self._offpeak_power is not None:
                raise ConfigurationError(CONF_OFFPEAK_POWER)
            return None

        configured = self._offpeak_power is not None
        value = self.power_max if not configured else get_template_or_value(self._hass, self._offpeak_power)
        try:
            value = float(value)
            power_max = float(self.power_max)
        except (TypeError, ValueError) as err:
            raise ConfigurationError(CONF_OFFPEAK_POWER) from err
        if (
            not math.isfinite(value)
            or value <= 0
            or value < self._power_min
            or value > power_max
            or (
                configured
                and not math.isclose(
                    (value - self._power_min) % self._power_step,
                    0,
                    abs_tol=1e-9,
                )
            )
        ):
            raise ConfigurationError(CONF_OFFPEAK_POWER)
        return value

    @property
    def power_min(self):
        """The power min of the managed device"""
        return self._power_min

    @property
    def power_step(self):
        """The power step of the managed device"""
        return self._power_step

    @property
    def duration_sec(self) -> int:
        """The duration a device is not available after a change of the managed device"""
        return self._duration_sec

    @property
    def duration_stop_sec(self) -> int:
        """The duration a device is not available after a change of the managed device to stop"""
        return self._duration_stop_sec

    @property
    def duration_power_sec(self) -> int:
        """The duration a device is not available after a change of the managed device for power change"""
        return self._duration_power_sec

    @property
    def entity_id(self) -> str:
        """The entity_id of the device"""
        return self._entity_id

    @property
    def measured_power_entity_id(self) -> str | None:
        """The sensor measuring the real consumption of the device (display only)"""
        return self._measured_power_entity_id

    @property
    def power_entity_id(self) -> str:
        """The entity_id of the device which gives the current power"""
        return self._power_entity_id

    @property
    def current_power(self) -> int:
        """The current_power of the device"""
        return self._current_power

    @property
    def requested_power(self) -> int:
        """The requested_power of the device"""
        return self._requested_power

    @property
    def can_change_power(self) -> bool:
        """true is the device can change its power"""
        return self._can_change_power

    @property
    def next_date_available(self) -> datetime:
        """returns the next available date for state change"""
        return self._next_date_available

    @property
    def next_date_available_power(self) -> datetime:
        """return the next available date for power change"""
        return self._next_date_available_power

    @property
    def convert_power_divide_factor(self) -> int:
        """return"""
        return self._convert_power_divide_factor

    @property
    def max_on_time_per_day_sec(self) -> int:
        """The max_on_time_per_day_sec configured"""
        return get_template_or_value(self._hass, self._max_on_time_per_day_min) * 60

    @property
    def max_on_time_offpeak_sec(self) -> int:
        """The maximum duration allowed during off-peak forcing."""
        value = self._max_on_time_per_day_min if self._max_on_time_offpeak_min is None else self._max_on_time_offpeak_min
        try:
            value = float(get_template_or_value(self._hass, value))
            max_daily = float(self.max_on_time_per_day_sec) / 60
            min_daily = float(self.min_on_time_per_day_sec) / 60
        except (TypeError, ValueError) as err:
            raise ConfigurationError(CONF_MAX_ON_TIME_OFFPEAK_MIN) from err
        if not math.isfinite(value) or value < 0 or value > max_daily or (min_daily > 0 and value < min_daily):
            raise ConfigurationError(CONF_MAX_ON_TIME_OFFPEAK_MIN)
        return value * 60

    @property
    def min_on_time_per_day_sec(self) -> int:
        """The min_on_time_per_day_sec configured"""
        return get_template_or_value(self._hass, self._min_on_time_per_day_min) * 60

    @property
    def offpeak_time(self) -> int:
        """The offpeak_time configured"""
        return self._offpeak_time

    @property
    def offpeak_entity_id(self) -> str | None:
        """The shared entity whose state indicates off-peak hours, if configured."""
        return self._coordinator.offpeak_entity_id if self._offpeak_use_entity else None

    @property
    def offpeak_entity_available(self) -> bool | None:
        """Whether the shared off-peak entity currently has a usable state."""
        if not self._offpeak_use_entity:
            return None
        return self._get_offpeak_entity_state() is not None

    def _get_offpeak_entity_state(self) -> str | None:
        """Return the shared entity state, logging once while it is unavailable."""
        entity_id = self.offpeak_entity_id
        state = self._hass.states.get(entity_id) if entity_id else None
        state_value = state.state if state is not None else None
        if state_value not in {STATE_ON, STATE_OFF}:
            error_kind = "not configured" if not entity_id else "unavailable"
            error_key = (entity_id, state_value or error_kind)
            if self._last_offpeak_error != error_key:
                _LOGGER.error(
                    "%s - off-peak hours are unavailable: entity %s has state %s",
                    self.name,
                    entity_id or "(not configured)",
                    state_value or "(missing)",
                )
            self._last_offpeak_error = error_key
            return None

        if self._last_offpeak_error is not None:
            _LOGGER.info(
                "%s - off-peak entity %s is available again",
                self.name,
                entity_id,
            )
            self._last_offpeak_error = None
        return state_value

    @property
    def offpeak_use_entity(self) -> bool:
        """Whether a boolean entity, rather than a configured time, defines off-peak hours."""
        return self._offpeak_use_entity

    @property
    def battery_soc(self) -> int:
        """The battery soc"""
        return self._battery_soc

    @property
    def battery_soc_threshold(self) -> int:
        """The battery soc"""
        return get_template_or_value(self._hass, self._battery_soc_threshold)

    def set_battery_soc(self, battery_soc):
        """Define the battery soc. This is used with is_usable
        to determine if the device is usable"""
        self._battery_soc = battery_soc

    def publish_enable_state_change(self) -> None:
        """Publish an event when the state is changed"""

        self._hass.bus.fire(
            event_type=EVENT_TYPE_SOLAR_OPTIMIZER_ENABLE_STATE_CHANGE,
            event_data={
                "device_unique_id": self._unique_id,
                "is_enabled": self.is_enabled,
                "is_active": self.is_active,
                "is_usable": self.is_usable,
                "is_waiting": self.is_waiting,
                "forced_end_time": self._forced_end_time.isoformat() if self._forced_end_time else None,
                "override_active": self._override_active,
                "override_since": self._override_since.isoformat() if self._override_since else None,
            },
        )

    def set_priority_entity(self, entity: SelectEntity):
        """Set the priority entity"""
        self._priority_entity = entity

    @property
    def priority(self) -> int:
        """Get the priority"""
        if self._priority_entity is None:
            return 0
        return self._priority_entity.current_priority

    # For testing purpose only
    def _set_now(self, now: datetime):
        """Set the now timestamp. This is only for tests purpose"""
        self._now = now

    @property
    def now(self) -> datetime:
        """Get now. The local datetime or the overloaded _set_now date"""
        return self._now if self._now is not None else datetime.now(self._current_tz)
