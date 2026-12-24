""" Le Config Flow """

import logging
import math
import voluptuous as vol

from homeassistant.core import callback
from homeassistant.config_entries import (
    ConfigFlow,
    FlowResult,
    OptionsFlow,
    ConfigEntry,
)
from homeassistant.data_entry_flow import FlowHandler
from homeassistant.helpers import selector
from homeassistant.helpers.service import async_get_all_descriptions
from homeassistant.helpers.template import Template

from .const import *  # pylint: disable=wildcard-import, unused-wildcard-import
from .config_schema import (
    types_schema_devices,
    central_config_schema,
    managed_device_schema,
    power_managed_device_schema,
)

from .coordinator import SolarOptimizerCoordinator

_LOGGER = logging.getLogger(__name__)

_SERVICE_FIELDS = {
    CONF_ACTIVATION_SERVICE,
    CONF_DEACTIVATION_SERVICE,
    CONF_CHANGE_POWER_SERVICE,
}
_DEFAULT_SERVICES = {
    CONF_ACTIVATION_SERVICE: "switch/turn_on",
    CONF_DEACTIVATION_SERVICE: "switch/turn_off",
    CONF_CHANGE_POWER_SERVICE: "number/set_value",
}


def _schema_key_name(key):
    """Return the config key for a voluptuous schema marker or plain key."""
    return key.schema if isinstance(key, vol.Marker) else key


def _service_fields_schema(device_schema, service_options, current_values):
    """Build the device form with service suggestions and manual entry."""
    schema = {}
    for key, value in device_schema.schema.items():
        key_name = _schema_key_name(key)
        if key_name in _SERVICE_FIELDS:
            options = service_options.get(key_name, [])
            if not options:
                # Keep one usable choice if the service registry is empty;
                # custom values remain available.
                fallback = current_values.get(key_name) or _DEFAULT_SERVICES.get(
                    key_name, ""
                )
                options = [fallback]
            value = selector.SelectSelector(
                selector.SelectSelectorConfig(
                    options=options,
                    custom_value=True,
                    mode="dropdown",
                )
            )
        schema[key] = value
    return vol.Schema(schema)


def _service_target_domains(description):
    """Return explicitly declared entity domains for a service description."""
    target = description.get("target") or {}
    entity_targets = target.get("entity") or {}
    entity_filters = (
        entity_targets if isinstance(entity_targets, list) else [entity_targets]
    )
    domains = set()
    for entity_filter in entity_filters:
        if not isinstance(entity_filter, dict):
            continue
        entity_domains = entity_filter.get("domain") or []
        if isinstance(entity_domains, str):
            entity_domains = [entity_domains]
        domains.update(entity_domains)
    return domains


class SolarOptimizerBaseConfigFlow(FlowHandler):
    """La classe qui implémente le config flow pour notre DOMAIN.
    Elle doit dériver de FlowHandler"""

    # La version de notre configFlow. Va permettre de migrer les entités
    # vers une version plus récente en cas de changement
    VERSION = CONFIG_VERSION
    MINOR_VERSION = CONFIG_MINOR_VERSION

    def __init__(self, infos) -> None:
        super().__init__()
        _LOGGER.debug("CTOR BaseConfigFlow infos: %s", infos)
        self._infos: dict = infos

        # Coordinator should be initialized
        self._coordinator = SolarOptimizerCoordinator.get_coordinator()
        if not self._coordinator:
            _LOGGER.warning("Coordinator is not initialized yet. First run ?")

        self._user_inputs: dict = {}
        self._placeholders: dict = {}

    async def generic_step(self, step_id, data_schema, user_input, next_step_function):
        """A generic method step"""
        _LOGGER.debug(
            "Into ConfigFlow.async_step_%s user_input=%s", step_id, user_input
        )

        defaults = self._infos.copy()
        errors = {}

        if user_input is not None:
            defaults.update(user_input or {})
            try:
                await self.validate_input(user_input, step_id)
            except UnknownEntity as err:
                errors[str(err)] = "unknown_entity"
            except InvalidTime as err:
                errors[str(err)] = "format_time_invalid"
            except ConfigurationError as err:
                errors[str(err)] = "invalid_offpeak_duration" if str(err) == CONF_MAX_ON_TIME_OFFPEAK_MIN else "invalid_value"
            except Exception:  # pylint: disable=broad-except
                _LOGGER.exception("Unexpected exception")
                errors["base"] = "unknown"
            else:
                self.merge_user_input(data_schema, user_input)
                # Add default values for central config flags
                _LOGGER.debug("_info is now: %s", self._infos)
                return await next_step_function()

        # ds = schema_defaults(data_schema, **defaults)  # pylint: disable=invalid-name
        ds = self.add_suggested_values_to_schema(
            data_schema=data_schema, suggested_values=defaults
        )  # pylint: disable=invalid-name

        return self.async_show_form(
            step_id=step_id,
            data_schema=ds,
            errors=errors,
            description_placeholders=self._placeholders,
        )

    def merge_user_input(self, data_schema: vol.Schema, user_input: dict):
        """For each schema entry not in user_input, set or remove values in infos"""
        self._infos.update(user_input)
        for key, _ in data_schema.schema.items():
            if key not in user_input and isinstance(key, vol.Marker):
                _LOGGER.debug(
                    "add_empty_values_to_user_input: %s is not in user_input", key
                )
                if key in self._infos:
                    self._infos.pop(key)
            # else:  This don't work but I don't know why. _infos seems broken after this (Not serializable exactly)
            #     self._infos[key] = user_input[key]

        _LOGGER.debug("merge_user_input: infos is now %s", self._infos)

    async def validate_input(
        self, data: dict, step_id  # pylint: disable=unused-argument
    ) -> None:
        """Validate the user input."""

        # check the entity_ids
        for conf in [
            CONF_POWER_CONSUMPTION_ENTITY_ID,
            CONF_POWER_PRODUCTION_ENTITY_ID,
            CONF_SELL_COST_ENTITY_ID,
            CONF_BUY_COST_ENTITY_ID,
            CONF_SELL_TAX_PERCENT_ENTITY_ID,
        ]:
            d = data.get(conf, None)  # pylint: disable=invalid-name
            if not isinstance(d, list):
                d = [d]
            for e in d:
                if e is not None and self.hass.states.get(e) is None:
                    _LOGGER.error(
                        "Entity id %s doesn't have any state. We cannot use it in the Versatile Thermostat configuration",  # pylint: disable=line-too-long
                        e,
                    )
                    raise UnknownEntity(conf)

        for conf in [CONF_RAZ_TIME, CONF_OFFPEAK_TIME]:
            try:
                d = data.get(conf, None)
                if d is not None:
                    validate_time_format(d)
            except vol.Invalid as err:
                raise InvalidTime(conf)

        if step_id not in {"device", "powered_device"}:
            return

        if step_id == "device" and data.get(CONF_OFFPEAK_POWER) not in (None, ""):
            raise ConfigurationError(CONF_OFFPEAK_POWER)

        self._validate_offpeak_values(data)
        merged_data = {**self._infos, **data}
        if (
            merged_data.get(CONF_ACTION_MODE, CONF_ACTION_MODE_ACTION)
            != CONF_ACTION_MODE_EVENT
        ):
            await self._validate_service_fields(merged_data, step_id)

    async def _get_service_options(self) -> list[str]:
        """Return all registered services for the manual, single-step form."""
        registered_services = self.hass.services.async_services()
        return sorted(
            f"{service_domain}/{service_name}"
            for service_domain, services in registered_services.items()
            for service_name in services
        )

    async def _validate_service_fields(self, data: dict, step_id: str) -> None:
        """Validate service syntax, registration, and declared target domains."""
        entity_id = data.get(CONF_ENTITY_ID)
        if not entity_id:
            return

        entity_domain = entity_id.partition(".")[0]
        service_targets = {
            CONF_ACTIVATION_SERVICE: {entity_domain},
            CONF_DEACTIVATION_SERVICE: {entity_domain},
        }
        if step_id == "powered_device":
            power_entity_id = data.get(CONF_POWER_ENTITY_ID)
            if power_entity_id:
                power_domain = power_entity_id.partition(".")[0]
                service_targets[CONF_CHANGE_POWER_SERVICE] = {power_domain}

        descriptions = await async_get_all_descriptions(self.hass)
        for field, target_domains in service_targets.items():
            service_value = data.get(field)
            if not service_value:
                continue
            if not isinstance(service_value, str):
                raise ConfigurationError(field)

            service_parts = service_value.split("/")
            if (
                len(service_parts) not in (2, 3)
                or not service_parts[0]
                or not service_parts[1]
                or (len(service_parts) == 3 and not service_parts[2])
                or not self.hass.services.has_service(
                    service_parts[0], service_parts[1]
                )
            ):
                raise ConfigurationError(field)

            if len(service_parts) == 3 and field != CONF_CHANGE_POWER_SERVICE:
                parameter_parts = service_parts[2].split(":")
                if len(parameter_parts) != 2 or not all(parameter_parts):
                    raise ConfigurationError(field)

            description = descriptions.get(service_parts[0], {}).get(
                service_parts[1], {}
            )
            described_domains = _service_target_domains(description)
            if described_domains and not (target_domains & described_domains):
                raise ConfigurationError(field)

    @staticmethod
    def _static_number(value, key):
        """Return a finite static value, or None when a template must be resolved later."""
        if value in (None, ""):
            return None
        if isinstance(value, str) and is_template_string(value):
            return None
        try:
            number = float(value)
        except (TypeError, ValueError) as err:
            raise ConfigurationError(key) from err
        if not math.isfinite(number):
            raise ConfigurationError(key)
        return number

    def _resolved_number(self, value, key):
        """Return a finite number after rendering a template with current states."""
        if value in (None, ""):
            return None
        if isinstance(value, str) and is_template_string(value):
            try:
                value = Template(value, self.hass).async_render(context={})
            except Exception as err:  # pylint: disable=broad-except
                raise ConfigurationError(key) from err
        return self._static_number(value, key)

    def _validate_offpeak_values(self, data: dict) -> None:
        """Validate static off-peak values; templates are validated when resolved."""
        offpeak_power = self._static_number(data.get(CONF_OFFPEAK_POWER), CONF_OFFPEAK_POWER)
        if offpeak_power is not None:
            power_min = self._static_number(data.get(CONF_POWER_MIN), CONF_OFFPEAK_POWER)
            power_max = self._static_number(data.get(CONF_POWER_MAX), CONF_OFFPEAK_POWER)
            power_step = self._static_number(data.get(CONF_POWER_STEP), CONF_OFFPEAK_POWER)
            if (
                offpeak_power <= 0
                or (power_min is not None and offpeak_power < power_min)
                or (power_max is not None and offpeak_power > power_max)
                or (
                    power_min is not None
                    and power_step is not None
                    and not math.isclose(
                        (offpeak_power - power_min) % power_step,
                        0,
                        abs_tol=1e-9,
                    )
                )
            ):
                raise ConfigurationError(CONF_OFFPEAK_POWER)

        offpeak_max = self._static_number(data.get(CONF_MAX_ON_TIME_OFFPEAK_MIN), CONF_MAX_ON_TIME_OFFPEAK_MIN)
        if offpeak_max is not None:
            max_daily = self._static_number(data.get(CONF_MAX_ON_TIME_PER_DAY_MIN), CONF_MAX_ON_TIME_OFFPEAK_MIN)
            min_daily = self._static_number(data.get(CONF_MIN_ON_TIME_PER_DAY_MIN), CONF_MAX_ON_TIME_OFFPEAK_MIN)
            if offpeak_max < 0 or (max_daily is not None and offpeak_max > max_daily) or (min_daily is not None and min_daily > offpeak_max):
                raise ConfigurationError(CONF_MAX_ON_TIME_OFFPEAK_MIN)

        # Templates can be evaluated with the current Home Assistant states when
        # an entry is created or updated. Reject a value that would otherwise
        # cause setup to fail immediately after the form is accepted.
        resolved_offpeak_max = self._resolved_number(data.get(CONF_MAX_ON_TIME_OFFPEAK_MIN), CONF_MAX_ON_TIME_OFFPEAK_MIN)
        if resolved_offpeak_max is not None:
            resolved_max_daily = (
                self._resolved_number(
                    data.get(CONF_MAX_ON_TIME_PER_DAY_MIN),
                    CONF_MAX_ON_TIME_OFFPEAK_MIN,
                )
                or 24 * 60
            )
            resolved_min_daily = (
                self._resolved_number(
                    data.get(CONF_MIN_ON_TIME_PER_DAY_MIN),
                    CONF_MAX_ON_TIME_OFFPEAK_MIN,
                )
                or 0
            )
            if resolved_offpeak_max < 0 or resolved_offpeak_max > resolved_max_daily or resolved_min_daily > resolved_offpeak_max:
                raise ConfigurationError(CONF_MAX_ON_TIME_OFFPEAK_MIN)

    async def async_step_user(self, user_input: dict | None = None) -> FlowResult:
        """Handle the flow steps user"""
        _LOGGER.debug("Into ConfigFlow.async_step_user user_input=%s", user_input)

        if not self._coordinator or not self._coordinator.is_central_config_done:
            return await self.async_step_device_central(user_input)

        schema = types_schema_devices
        next_step = None
        if user_input is not None:
            if user_input.get(CONF_DEVICE_TYPE) == CONF_DEVICE:
                next_step = self.async_step_device
            elif user_input.get(CONF_DEVICE_TYPE) == CONF_POWERED_DEVICE:
                next_step = self.async_step_powered_device
            else:
                raise ConfigurationError("Unknown device type")

        return await self.generic_step("user", schema, user_input, next_step)

    async def async_step_device_central(
        self, user_input: dict | None = None
    ) -> FlowResult:
        """Handle the flow steps for central device"""
        _LOGGER.debug(
            "Into ConfigFlow.async_step_device_central user_input=%s", user_input
        )

        if user_input is not None:
            # Check if the entity_ids are valid
            user_input[CONF_NAME] = "Configuration"
            user_input[CONF_DEVICE_TYPE] = CONF_DEVICE_CENTRAL
            # await self.validate_input(user_input, "device_central")

        return await self.generic_step(
            "device_central",
            central_config_schema,
            user_input,
            self.async_step_finalize,
        )

    async def async_step_device(self, user_input: dict | None = None) -> FlowResult:
        """Handle the flow steps for device"""
        _LOGGER.debug("Into ConfigFlow.async_step_device user_input=%s", user_input)

        service_options = await self._get_service_options()
        data_schema = _service_fields_schema(
            managed_device_schema,
            {
                CONF_ACTIVATION_SERVICE: service_options,
                CONF_DEACTIVATION_SERVICE: service_options,
            },
            self._infos,
        )
        return await self.generic_step(
            "device", data_schema, user_input, self.async_step_finalize
        )

    async def async_step_powered_device(
        self, user_input: dict | None = None
    ) -> FlowResult:
        """Handle the flow steps for powered device"""
        _LOGGER.debug(
            "Into ConfigFlow.async_step_powered_device user_input=%s", user_input
        )

        service_options = await self._get_service_options()
        data_schema = _service_fields_schema(
            power_managed_device_schema,
            {
                CONF_ACTIVATION_SERVICE: service_options,
                CONF_DEACTIVATION_SERVICE: service_options,
                CONF_CHANGE_POWER_SERVICE: service_options,
            },
            self._infos,
        )
        return await self.generic_step(
            "powered_device",
            data_schema,
            user_input,
            self.async_step_finalize,
        )

    def is_matching(self, entry: ConfigEntry) -> bool:
        """Check if the entry matches the current flow."""
        return entry.data.get("domain") == SOLAR_OPTIMIZER_DOMAIN

    async def async_step_finalize(self, user_input: dict | None = None) -> FlowResult:
        """Handle the flow steps for finalization"""
        _LOGGER.debug("Into ConfigFlow.async_step_finalize user_input=%s", user_input)

        if user_input is not None:
            # Check if the entity_ids are valid
            await self.validate_input(user_input, "finalize")

    @staticmethod
    @callback
    def async_get_options_flow(config_entry: ConfigEntry):
        """Get options flow for this handler"""
        return SolarOptimizerOptionsFlow(config_entry)

class SolarOptimizerConfigFlow(
    SolarOptimizerBaseConfigFlow, ConfigFlow, domain=SOLAR_OPTIMIZER_DOMAIN
):
    """The real config flow for Solar Optimizer"""

    def __init__(self) -> None:
        # self._info = dict()
        super().__init__(dict())
        _LOGGER.debug("CTOR ConfigFlow")

    async def async_step_finalize(self, user_input: dict | None = None) -> FlowResult:
        """Finalization of the ConfigEntry creation"""
        _LOGGER.debug("ConfigFlow.async_finalize")
        await super().async_step_finalize(user_input)

        return self.async_create_entry(title=self._infos[CONF_NAME], data=self._infos)


class SolarOptimizerOptionsFlow(SolarOptimizerBaseConfigFlow, OptionsFlow):
    """The class which enable to modified the configuration"""

    def __init__(self, config_entry: ConfigEntry) -> None:
        """Initialisation de l'option flow. On a le ConfigEntry existant en entrée"""
        super().__init__(config_entry.data.copy())
        _LOGGER.debug(
            "CTOR SolarOptimizerOptionsFlow info: %s, entry_id: %s",
            self._infos,
            config_entry.entry_id,
        )

    async def async_step_init(self, user_input=None):
        """Manage options."""
        _LOGGER.debug(
            "Into OptionsFlowHandler.async_step_init user_input =%s",
            user_input,
        )

        if self._infos.get(CONF_DEVICE_TYPE) == CONF_DEVICE_CENTRAL:
            return await self.async_step_device_central(user_input)
        elif self._infos.get(CONF_DEVICE_TYPE) == CONF_DEVICE:
            return await self.async_step_device(user_input)
        elif self._infos.get(CONF_DEVICE_TYPE) == CONF_POWERED_DEVICE:
            return await self.async_step_powered_device(user_input)

    async def async_step_finalize(self, user_input: dict | None = None) -> FlowResult:
        _LOGGER.info(
            "Recreating entry %s due to configuration change. New config is now: %s",
            self.config_entry.entry_id,
            self._infos,
        )
        await super().async_step_finalize(user_input)

        self.hass.config_entries.async_update_entry(self.config_entry, data=self._infos)
        return self.async_create_entry(title=None, data=None)

    # async def async_step_init(self, user_input: dict | None = None) -> FlowResult:
    #     """Gestion de l'étape 'user'. Point d'entrée de notre
    #     configFlow. Cette méthode est appelée 2 fois :
    #     1. une première fois sans user_input -> on affiche le formulaire de configuration
    #     2. une deuxième fois avec les données saisies par l'utilisateur dans user_input -> on sauvegarde les données saisies
    #     """
    #     user_form = vol.Schema(central_config_schema)


#
#     if user_input is None:
#         _LOGGER.debug(
#             "config_flow step user (1). 1er appel : pas de user_input -> on affiche le form user_form"
#         )
#         return self.async_show_form(
#             step_id="init",
#             data_schema=add_suggested_values_to_schema(
#                 data_schema=user_form,
#                 suggested_values=self._user_inputs,
#             ),
#         )
#
#     # 2ème appel : il y a des user_input -> on stocke le résultat
#     self._user_inputs.update(user_input)
#     _LOGGER.debug(
#         "config_flow step_user (2). L'ensemble de la configuration est: %s",
#         self._user_inputs,
#     )
#
#     # On appelle le step de fin pour enregistrer les modifications
#     return await self.async_end()

# async def async_end(self):
#     """Finalization of the ConfigEntry creation"""
#     _LOGGER.info(
#         "Recreation de l'entry %s. La nouvelle config est maintenant : %s",
#         self.config_entry.entry_id,
#         self._user_inputs,
#     )
#
#     # Modification des data de la configEntry
#     # (et non pas ajout d'un objet options dans la configEntry)
#     self.hass.config_entries.async_update_entry(
#         self.config_entry, data=self._user_inputs
#     )
#     # Suppression de l'objet options dans la configEntry
#     return self.async_create_entry(title=None, data=None)
