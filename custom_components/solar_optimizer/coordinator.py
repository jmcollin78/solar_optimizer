""" The data coordinator class """

import logging
import math
from datetime import datetime, timedelta, time
from typing import Any

from homeassistant.core import HomeAssistant, Event, EventStateChangedData, callback
from homeassistant.const import EVENT_HOMEASSISTANT_STOP
from homeassistant.components.select import SelectEntity

from homeassistant.helpers.event import (
    async_track_state_change_event,
    async_track_time_change,
)

from homeassistant.helpers.update_coordinator import (
    DataUpdateCoordinator,
)

from homeassistant.util.unit_conversion import (
    BaseUnitConverter,
    PowerConverter
)

from homeassistant.config_entries import ConfigEntry

from .const import (
    DEFAULT_REFRESH_PERIOD_SEC,
    name_to_unique_id,
    SOLAR_OPTIMIZER_DOMAIN,
    DEFAULT_RAZ_TIME,
    ConfigurationError,
    CONF_OFFPEAK_ENTITY_ID,
)
from .managed_device import ManagedDevice
from .simulated_annealing_algo import SimulatedAnnealingAlgorithm

_LOGGER = logging.getLogger(__name__)


def get_safe_float(hass, entity_id: str, unit: str = None):
    """Get a safe float state value for an entity.
    Return None if entity is not available"""
    if entity_id is None or not (state := hass.states.get(entity_id)) or state.state == "unknown" or state.state == "unavailable":
        return None

    float_val = float(state.state)

    if (unit is not None) and ('device_class' in state.attributes) and (state.attributes["device_class"] == "power"):
        float_val = PowerConverter.convert(float_val,
            state.attributes["unit_of_measurement"],
            unit
        )

    return None if math.isinf(float_val) or not math.isfinite(float_val) else float_val


class SolarOptimizerCoordinator(DataUpdateCoordinator):
    """The coordinator class which is used to coordinate all update"""

    hass: HomeAssistant

    def __init__(self, hass: HomeAssistant, config):
        """Initialize the coordinator"""
        SolarOptimizerCoordinator.hass = hass
        self._devices: list[ManagedDevice] = []
        self._power_consumption_entity_id: str = None
        self._power_production_entity_id: str = None
        self._subscribe_to_events: bool = False
        self._unsub_events = None
        self._unsub_raz_override = None
        hass.bus.async_listen_once(EVENT_HOMEASSISTANT_STOP, self._async_cancel_listeners)
        self._sell_cost_entity_id: str = None
        self._buy_cost_entity_id: str = None
        self._sell_tax_percent_entity_id: str = None
        self._smooth_production: bool = True
        self._last_production: float = 0.0
        self._battery_soc_entity_id: str = None
        self._battery_charge_power_entity_id: str = None
        self._offpeak_entity_id: str | None = None
        self._raz_time: time = None

        self._central_config_done = False
        self._priority_weight_entity = None

        super().__init__(hass, _LOGGER, name="Solar Optimizer")

        init_temp = 1000
        min_temp = 0.05
        cooling_factor = 0.95
        max_iteration_number = 1000

        if config and (algo_config := config.get("algorithm")):
            init_temp = float(algo_config.get("initial_temp", 1000))
            min_temp = float(algo_config.get("min_temp", 0.05))
            cooling_factor = float(algo_config.get("cooling_factor", 0.95))
            max_iteration_number = int(algo_config.get("max_iteration_number", 1000))

        self._algo = SimulatedAnnealingAlgorithm(
            init_temp, min_temp, cooling_factor, max_iteration_number
        )
        self.config = config

    async def configure(self, config: ConfigEntry) -> None:
        """Configure the coordinator from configEntry of the integration"""
        refresh_period_sec = (
            config.data.get("refresh_period_sec") or DEFAULT_REFRESH_PERIOD_SEC
        )
        self.update_interval = timedelta(seconds=refresh_period_sec)

        self._power_consumption_entity_id = config.data.get(
            "power_consumption_entity_id"
        )
        self._power_production_entity_id = config.data.get("power_production_entity_id")
        self._subscribe_to_events = config.data.get("subscribe_to_events")
        self._offpeak_entity_id = config.data.get(CONF_OFFPEAK_ENTITY_ID)

        self._refresh_state_listener()

        self._sell_cost_entity_id = config.data.get("sell_cost_entity_id")
        self._buy_cost_entity_id = config.data.get("buy_cost_entity_id")
        self._sell_tax_percent_entity_id = config.data.get("sell_tax_percent_entity_id")
        self._battery_soc_entity_id = config.data.get("battery_soc_entity_id")
        self._battery_charge_power_entity_id = config.data.get(
            "battery_charge_power_entity_id"
        )
        self._smooth_production = config.data.get("smooth_production") is True
        self._last_production = 0.0

        self._raz_time = datetime.strptime(
            config.data.get("raz_time") or DEFAULT_RAZ_TIME, "%H:%M"
        ).time()

        if self._unsub_raz_override is not None:
            self._unsub_raz_override()
            self._unsub_raz_override = None

        self._unsub_raz_override = async_track_time_change(
            self.hass,
            self._async_on_raz_time,
            hour=self._raz_time.hour,
            minute=self._raz_time.minute,
            second=0,
        )

        self._central_config_done = True

    @callback
    def _async_cancel_listeners(self, _event=None) -> None:
        """Cancel the time/state listeners when HA stops"""
        for attr in ("_unsub_events", "_unsub_raz_override"):
            if (unsub := getattr(self, attr)) is not None:
                unsub()
                setattr(self, attr, None)

    def _refresh_state_listener(self) -> None:
        """Listen to configured input sensors and off-peak state entities."""
        if self._unsub_events is not None:
            self._unsub_events()
            self._unsub_events = None

        entity_ids = {
            device.offpeak_entity_id
            for device in self._devices
            if device.offpeak_entity_id
        }
        if self._subscribe_to_events:
            entity_ids.update(
                entity_id
                for entity_id in (
                    self._power_consumption_entity_id,
                    self._power_production_entity_id,
                )
                if entity_id
            )

        if entity_ids:
            self._unsub_events = async_track_state_change_event(
                self.hass, list(entity_ids), self._async_on_change
            )

    async def _async_on_raz_time(self, _now=None) -> None:
        """Called each day at raz_time: clears any pending manual override so Solar
        Optimizer resumes managing the device, same as the daily on_time reset."""
        for device in self._devices:
            if device.override_active:
                _LOGGER.info("%s - Clearing manual override at raz_time", device.name)
                device.clear_override()

    async def on_ha_started(self, _) -> None:
        """Listen the homeassistant_started event to initialize the first calculation"""
        _LOGGER.info("First initialization of Solar Optimizer")

    async def _async_on_change(self, event: Event[EventStateChangedData]) -> None:
        await self.async_refresh()

    async def _async_update_data(self):
        _LOGGER.info("Refreshing Solar Optimizer calculation")

        calculated_data = {}

        # Check forced activation timers — stop and re-enable any device whose timer has expired
        stopped_devices = set()
        for device in self._devices:
            expired = await device.expire_forced_activation()
            if expired:
                stopped_devices.add(device.unique_id)
                _LOGGER.info("Forced activation expired for %s — SO management re-enabled", device.name)

        # Add a device state attributes
        for _, device in enumerate(self._devices):
            # Initialize current power depending or reality
            device.set_current_power_with_device_state()
            # Detect a manual override (the underlying entity changed state without SO
            # having commanded it) and auto-clear a resolved one - see managed_device.py
            device.check_for_manual_override()

        # Add a power_consumption and power_production
        power_production = get_safe_float(self.hass, self._power_production_entity_id, "W")
        if power_production is None:
            _LOGGER.warning(
                "Power production is not valued. Solar Optimizer will be disabled"
            )
            return None

        power_consumption = get_safe_float(self.hass, self._power_consumption_entity_id, "W")
        if power_consumption is None:
            _LOGGER.warning("Power consumption is not valued. Solar Optimizer will be disabled")
            return None
        calculated_data["power_consumption"] = power_consumption

        if not self._smooth_production:
            calculated_data["power_production"] = power_production
        else:
            self._last_production = round(
                0.5 * self._last_production + 0.5 * power_production
            )
            calculated_data["power_production"] = self._last_production

        calculated_data["power_production_brut"] = power_production

        calculated_data["sell_cost"] = get_safe_float(
            self.hass, self._sell_cost_entity_id
        )

        calculated_data["buy_cost"] = get_safe_float(
            self.hass, self._buy_cost_entity_id
        )

        calculated_data["sell_tax_percent"] = get_safe_float(
            self.hass, self._sell_tax_percent_entity_id
        )

        soc = get_safe_float(self.hass, self._battery_soc_entity_id)
        calculated_data["battery_soc"] = soc if soc is not None else 0

        charge_power = get_safe_float(self.hass, self._battery_charge_power_entity_id)
        calculated_data["battery_charge_power"] = (
            charge_power if charge_power is not None else 0
        )

        calculated_data["priority_weight"] = self.priority_weight

        cycle_states: dict[str, dict[str, Any]] = {}
        for device in self._devices:
            device.set_battery_soc(calculated_data["battery_soc"])
            is_active = device.is_active
            should_force_offpeak = device.should_be_forced_offpeak
            offpeak_setpoint = None
            offpeak_error = None
            if should_force_offpeak and device.can_change_power:
                try:
                    offpeak_setpoint = device.offpeak_setpoint
                except (ConfigurationError, TypeError, ValueError) as err:
                    offpeak_error = err
                    _LOGGER.error(
                        "%s - invalid off-peak power configuration: %s",
                        device.name,
                        err,
                    )
            cycle_states[device.unique_id] = {
                "is_active": is_active,
                "is_enabled": device.is_enabled,
                "is_usable": device.is_usable,
                "is_waiting": device.is_waiting,
                "should_be_forced_offpeak": should_force_offpeak,
                "offpeak_setpoint": offpeak_setpoint,
                "offpeak_error": offpeak_error,
            }

        #
        # Call Algorithm Recuit simulé
        #
        best_solution, best_objective, total_power = self._algo.recuit_simule(
            self._devices,
            calculated_data["power_consumption"] + calculated_data["battery_charge_power"],
            calculated_data["power_production"],
            calculated_data["sell_cost"],
            calculated_data["buy_cost"],
            calculated_data["sell_tax_percent"],
            calculated_data["battery_soc"],
            calculated_data["priority_weight"],
            cycle_states,
        )

        calculated_data["best_solution"] = best_solution
        calculated_data["best_objective"] = best_objective
        calculated_data["total_power"] = total_power

        planned_stops = set(stopped_devices)
        planned_starts = set()
        for equipment in best_solution:
            device = self.get_device_by_name(equipment["name"])
            if not device:
                continue
            device_cycle_state = cycle_states[device.unique_id]
            if device_cycle_state["offpeak_error"] is not None:
                continue
            is_active = device_cycle_state["is_active"]
            should_force_offpeak = device_cycle_state["should_be_forced_offpeak"]
            if is_active and not equipment["state"] and not should_force_offpeak:
                planned_stops.add(device.unique_id)
            elif not is_active and (equipment["state"] or should_force_offpeak):
                planned_starts.add(device.unique_id)

        stop_in_cycle = bool(planned_stops)

        # Uses the result to turn on or off or change power
        should_log = False
        for _, equipement in enumerate(best_solution):
            name = equipement["name"]
            requested_power = equipement.get("requested_power")
            state = equipement["state"]
            _LOGGER.debug("Dealing with best_solution for %s - %s", name, equipement)
            device = self.get_device_by_name(name)
            if not device:
                continue

            device_cycle_state = cycle_states[device.unique_id]
            if device_cycle_state["offpeak_error"] is not None:
                continue
            if stop_in_cycle and device.unique_id in planned_starts:
                _LOGGER.info(
                    "%s - activation postponed because a device is stopped in this cycle",
                    device.name,
                )
                calculated_data[name_to_unique_id(name)] = device
                continue

            old_requested_power = device.requested_power
            is_active = device_cycle_state["is_active"]
            should_force_offpeak = device_cycle_state["should_be_forced_offpeak"]
            effective_requested_power = requested_power
            offpeak_forcing = should_force_offpeak and device.can_change_power
            fallback_offpeak = False
            if offpeak_forcing:
                effective_requested_power = device_cycle_state["offpeak_setpoint"]
                fallback_offpeak = not device.offpeak_power_configured
                _LOGGER.debug(
                    "%s - off-peak setpoint imposed: %s (algorithm state=%s, algorithm power=%s ignored)",
                    device.name,
                    effective_requested_power,
                    state,
                    requested_power,
                )
                if fallback_offpeak:
                    _LOGGER.debug(
                        "%s - off-peak setpoint fallback to power_max (%s): no offpeak_power configured",
                        device.name,
                        effective_requested_power,
                    )
            else:
                _LOGGER.debug(
                    "%s - off-peak setpoint not applicable (forcing=%s, can_change_power=%s)",
                    device.name,
                    should_force_offpeak,
                    device.can_change_power,
                )
            if should_force_offpeak:
                _LOGGER.debug("%s - we should force %s name", self, name)
            if is_active and not state and not should_force_offpeak:
                _LOGGER.debug("Extinction de %s", name)
                should_log = True
                old_requested_power = 0
                await device.deactivate()
            elif not is_active and (state or should_force_offpeak):
                _LOGGER.debug("Allumage de %s", name)
                should_log = True
                old_requested_power = effective_requested_power
                await device.activate(effective_requested_power)

            # Send change power if state is now on and change power is accepted and (power have change or eqt is just activated).
            # While off-peak forcing is active, compare against the last planned value
            # (device.requested_power) instead of the measurement, to avoid spurious
            # re-issuance when the power measurement is unavailable (falls back to power_min).
            reference_power = device.requested_power if offpeak_forcing else device.current_power
            if (state or should_force_offpeak) and device.can_change_power and (reference_power != effective_requested_power or not is_active):
                _LOGGER.debug(
                    "Change power of %s to %s",
                    equipement["name"],
                    effective_requested_power,
                )
                should_log = True
                await device.change_requested_power(effective_requested_power)
                old_requested_power = effective_requested_power

            device.set_requested_power(old_requested_power)

            # Add updated data to the result
            calculated_data[name_to_unique_id(name)] = device

        if should_log:
            _LOGGER.info("Calculated data are: %s", calculated_data)
        else:
            _LOGGER.debug("Calculated data are: %s", calculated_data)

        return calculated_data

    @classmethod
    def get_coordinator(cls) -> Any:
        """Get the coordinator from the hass.data"""
        if (
            not hasattr(SolarOptimizerCoordinator, "hass")
            or SolarOptimizerCoordinator.hass is None
            or SolarOptimizerCoordinator.hass.data[SOLAR_OPTIMIZER_DOMAIN] is None
        ):
            return None

        return SolarOptimizerCoordinator.hass.data[SOLAR_OPTIMIZER_DOMAIN][
            "coordinator"
        ]

    @classmethod
    def reset(cls) -> Any:
        """Reset the coordinator from the hass.data"""
        if (
            not hasattr(SolarOptimizerCoordinator, "hass")
            or SolarOptimizerCoordinator.hass is None
            or SolarOptimizerCoordinator.hass.data[SOLAR_OPTIMIZER_DOMAIN] is None
        ):
            return

        SolarOptimizerCoordinator.hass.data[SOLAR_OPTIMIZER_DOMAIN][
            "coordinator"
        ] = None

    @property
    def is_central_config_done(self) -> bool:
        """Return True if the central config is done"""
        return self._central_config_done

    @property
    def offpeak_entity_id(self) -> str | None:
        """Return the globally configured entity used to indicate off-peak hours."""
        return self._offpeak_entity_id

    @property
    def devices(self) -> list[ManagedDevice]:
        """Get all the managed device"""
        return self._devices

    def get_device_by_name(self, name: str) -> ManagedDevice | None:
        """Returns the device which name is given in argument"""
        for _, device in enumerate(self._devices):
            if device.name == name:
                return device
        return None

    def get_device_by_unique_id(self, uid: str) -> ManagedDevice | None:
        """Returns the device which name is given in argument"""
        for _, device in enumerate(self._devices):
            if device.unique_id == uid:
                return device
        return None

    def set_priority_weight_entity(self, entity: SelectEntity):
        """Set the priority weight entity"""
        self._priority_weight_entity = entity

    @property
    def priority_weight(self) -> int:
        """Get the priority weight"""
        if self._priority_weight_entity is None:
            return 0
        return self._priority_weight_entity.current_priority_weight

    @property
    def raz_time(self) -> time:
        """Get the raz time with default to DEFAULT_RAZ_TIME"""
        return self._raz_time

    def add_device(self, device: ManagedDevice):
        """Add a new device to the list of managed device"""
        # Append or replace the device
        for i, dev in enumerate(self._devices):
            if dev.unique_id == device.unique_id:
                self._devices[i] = device
                self._refresh_state_listener()
                return
        self._devices.append(device)
        self._refresh_state_listener()

    def remove_device(self, unique_id: str):
        """Remove a device from the list of managed device"""
        for i, dev in enumerate(self._devices):
            if dev.unique_id == unique_id:
                self._devices.pop(i)
                self._refresh_state_listener()
                return
