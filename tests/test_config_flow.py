""" Testing the ConfigFlow """

# pylint: disable=unused-argument, wildcard-import, unused-wildcard-import

import itertools
import pytest
from datetime import time

from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResultType, InvalidData

from custom_components.solar_optimizer import config_flow
from custom_components.solar_optimizer.config_schema import (
    managed_device_schema,
    power_managed_device_schema,
)

from custom_components.solar_optimizer.const import *
from custom_components.solar_optimizer.coordinator import SolarOptimizerCoordinator


@pytest.fixture
def register_config_flow_services(hass: HomeAssistant):
    """Register the services used by the config-flow test inputs."""
    for domain, service in [
        ("input_boolean", "turn_on"),
        ("input_boolean", "turn_off"),
        ("input_number", "set_value"),
    ]:
        if not hass.services.has_service(domain, service):
            hass.services.async_register(domain, service, lambda call: None)


async def test_empty_config(hass: HomeAssistant, reset_coordinator):
    """Test an empty config. This should not work"""
    _result = await hass.config_entries.flow.async_init(
        config_flow.DOMAIN, context={"source": "user"}
    )

    assert _result["step_id"] == "device_central"
    assert _result["type"] == FlowResultType.FORM
    assert _result["errors"] == {}

    with pytest.raises(InvalidData) as err:
        await hass.config_entries.flow.async_configure(
            _result["flow_id"], user_input={}
        )

    assert err.typename == "InvalidData"
    assert err.value.error_message == "required key not provided"


@pytest.mark.parametrize(
    "power_consumption,power_production,sell_cost,buy_cost,raz_time,battery_soc",
    [
        (
            "sensor.power_consumption",
            "sensor.power_production",
            "input_number.sell_cost",
            "input_number.buy_cost",
            "00:00",
            None,
        ),
        (
            "input_number.power_consumption",
            "input_number.power_production",
            "input_number.sell_cost",
            "input_number.buy_cost",
            "04:00",
            None,
        ),
        (
            "sensor.power_consumption",
            "sensor.power_production",
            "input_number.sell_cost",
            "input_number.buy_cost",
            "00:00",
            "sensor.battery_soc",
        ),
        (
            "input_number.power_consumption",
            "input_number.power_production",
            "input_number.sell_cost",
            "input_number.buy_cost",
            "04:00",
            "input_number.battery_soc",
        ),
    ],
)
async def test_central_config_inputs(
    hass: HomeAssistant,
    skip_hass_states_get,
    reset_coordinator,
    power_consumption,
    power_production,
    sell_cost,
    buy_cost,
    raz_time,
    battery_soc,
):
    """Test a combinaison of config_flow without battery configuration"""

    _result = await hass.config_entries.flow.async_init(
        config_flow.DOMAIN, context={"source": "user"}
    )

    assert _result["step_id"] == "device_central"
    assert _result["type"] == FlowResultType.FORM
    assert _result["errors"] == {}

    user_input = {
        "refresh_period_sec": 300,
        "power_consumption_entity_id": power_consumption,
        "power_production_entity_id": power_production,
        "sell_cost_entity_id": sell_cost,
        "buy_cost_entity_id": buy_cost,
        "sell_tax_percent_entity_id": "input_number.tax_percent",
        "raz_time": raz_time,
    }

    if battery_soc:
        user_input["battery_soc_entity_id"] = battery_soc

    result = await hass.config_entries.flow.async_configure(
        _result["flow_id"],
        user_input
    )
    await hass.async_block_till_done()

    assert result["type"] == FlowResultType.CREATE_ENTRY
    data = result.get("data")
    assert data is not None

    for key, value in user_input.items():
        assert data.get(key) == value

    if battery_soc:
        assert data["battery_soc_entity_id"] == battery_soc

    assert data["smooth_production"]

    assert result["title"] == "Configuration"


async def test_default_values_central_config(
    hass: HomeAssistant, skip_hass_states_get, reset_coordinator
):
    """Test a combinaison of config_flow with battery configuration"""
    _result = await hass.config_entries.flow.async_init(
        config_flow.DOMAIN, context={"source": "user"}
    )

    assert _result["step_id"] == "device_central"
    assert _result["type"] == FlowResultType.FORM
    assert _result["errors"] == {}

    user_input = {
        # "refresh_period_sec": 300,
        # "raz_time": "04:00",
        # "smooth_production": True,
        # battery_soc_entity_id: None,
        "power_consumption_entity_id": "input_number.power_consumption",
        "power_production_entity_id": "input_number.power_production",
        "sell_cost_entity_id": "input_number.sell_cost",
        "buy_cost_entity_id": "input_number.buy_cost",
        "sell_tax_percent_entity_id": "input_number.tax_percent",
    }

    result = await hass.config_entries.flow.async_configure(
        _result["flow_id"], user_input
    )
    await hass.async_block_till_done()

    assert result["type"] == FlowResultType.CREATE_ENTRY
    data = result.get("data")
    assert data is not None

    for key, value in user_input.items():
        assert data.get(key) == value

    assert data.get("refresh_period_sec") == 300
    assert data.get("raz_time") == DEFAULT_RAZ_TIME

    assert data["smooth_production"]
    assert data.get("battery_soc_entity_id") is None

    assert result["title"] == "Configuration"


async def test_wrong_raz_time(
    hass: HomeAssistant, skip_hass_states_get, reset_coordinator
):
    """Test an empty config. This should not work"""
    _result = await hass.config_entries.flow.async_init(
        config_flow.DOMAIN, context={"source": "user"}
    )

    assert _result["step_id"] == "device_central"
    assert _result["type"] == FlowResultType.FORM
    assert _result["errors"] == {}

    user_input = {
        # "refresh_period_sec": 300,
        "raz_time": "04h00",  # Not valid !
        # "smooth_production": True,
        # battery_soc_entity_id: None,
        "power_consumption_entity_id": "input_number.power_consumption",
        "power_production_entity_id": "input_number.power_production",
        "sell_cost_entity_id": "input_number.sell_cost",
        "buy_cost_entity_id": "input_number.buy_cost",
        "sell_tax_percent_entity_id": "input_number.tax_percent",
    }

    _result = await hass.config_entries.flow.async_configure(
        _result["flow_id"], user_input=user_input
    )

    assert _result["step_id"] == "device_central"
    assert _result["type"] == FlowResultType.FORM
    assert _result["errors"] == {"raz_time": "format_time_invalid"}


async def test_simple_device_config(
    hass: HomeAssistant,
    skip_hass_states_get,
    init_solar_optimizer_central_config,
    register_config_flow_services,
):
    """Test a simple device configuration"""
    result = await hass.config_entries.flow.async_init(
        config_flow.DOMAIN, context={"source": "user"}
    )

    assert result["step_id"] == "user"
    assert result["type"] == FlowResultType.FORM
    assert result["errors"] == {}

    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], user_input={CONF_DEVICE_TYPE: CONF_DEVICE}
    )

    assert result["step_id"] == "device"
    assert result["type"] == FlowResultType.FORM
    assert result["errors"] == {}

    user_input = {
        CONF_NAME: "Equipement A",
        CONF_ENTITY_ID: "input_boolean.fake_device_a",
        CONF_POWER_MAX: "{{ 1000 }}",
        CONF_CHECK_USABLE_TEMPLATE: "{{ True }}",
        CONF_CHECK_ACTIVE_TEMPLATE: "{{ False }}",
        CONF_DURATION_MIN: 0.3,
        CONF_DURATION_STOP_MIN: 0.1,
        CONF_ACTION_MODE: CONF_ACTION_MODE_ACTION,
        CONF_ACTIVATION_SERVICE: "input_boolean/turn_on",
        CONF_DEACTIVATION_SERVICE: "input_boolean/turn_off",
        CONF_BATTERY_SOC_THRESHOLD: "{{ 50 }}",
        CONF_MAX_ON_TIME_PER_DAY_MIN: "{{ 10 }}",
        CONF_MIN_ON_TIME_PER_DAY_MIN: "{{ 1 }}",
        CONF_OFFPEAK_TIME: "22:00",
    }

    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], user_input
    )
    await hass.async_block_till_done()

    assert result["type"] == FlowResultType.CREATE_ENTRY
    data = result.get("data")
    assert data is not None

    assert data.get(CONF_NAME) == "Equipement A"
    assert data.get(CONF_POWER_MAX) == "{{ 1000 }}"
    assert data.get(CONF_POWER_MIN) is None
    assert data.get(CONF_POWER_STEP) is None
    assert data.get(CONF_CHECK_USABLE_TEMPLATE) == "{{ True }}"
    assert data.get(CONF_CHECK_ACTIVE_TEMPLATE) == "{{ False }}"
    assert data.get(CONF_DURATION_MIN) == 0.3
    assert data.get(CONF_DURATION_STOP_MIN) == 0.1
    assert data.get(CONF_DURATION_POWER_MIN) is None
    assert data.get(CONF_ACTION_MODE) == CONF_ACTION_MODE_ACTION
    assert data.get(CONF_ACTIVATION_SERVICE) == "input_boolean/turn_on"
    assert data.get(CONF_DEACTIVATION_SERVICE) == "input_boolean/turn_off"
    assert data.get(CONF_CONVERT_POWER_DIVIDE_FACTOR) is None
    assert data.get(CONF_CHANGE_POWER_SERVICE) is None
    assert data.get(CONF_POWER_ENTITY_ID) is None
    assert data.get(CONF_BATTERY_SOC_THRESHOLD) == "{{ 50 }}"
    assert data.get(CONF_MAX_ON_TIME_PER_DAY_MIN) == "{{ 10 }}"
    assert data.get(CONF_MIN_ON_TIME_PER_DAY_MIN) == "{{ 1 }}"
    assert data.get(CONF_OFFPEAK_TIME) == "22:00"


def test_managed_device_schema_defaults_battery_threshold_to_zero():
    """The on/off device schema defaults an omitted battery threshold to zero."""
    data = managed_device_schema(
        {
            CONF_NAME: "Device without a battery",
            CONF_ENTITY_ID: "switch.test_device",
            CONF_POWER_MAX: "1000",
            CONF_ACTIVATION_SERVICE: "switch/turn_on",
        }
    )

    assert data[CONF_BATTERY_SOC_THRESHOLD] == "0"


def test_power_managed_device_schema_defaults_battery_threshold_to_zero():
    """The powered device schema defaults an omitted battery threshold to zero."""
    data = power_managed_device_schema(
        {
            CONF_NAME: "Device without a battery",
            CONF_ENTITY_ID: "switch.test_device",
            CONF_POWER_MAX: "1000",
            CONF_ACTIVATION_SERVICE: "switch/turn_on",
            CONF_DEACTIVATION_SERVICE: "switch/turn_off",
        }
    )

    assert data[CONF_BATTERY_SOC_THRESHOLD] == "0"


def test_service_selector_keeps_entity_and_manual_entry():
    """The single device form includes its entity and accepts custom values."""
    data_schema = config_flow._service_fields_schema(
        managed_device_schema,
        {CONF_ACTIVATION_SERVICE: ["input_boolean/turn_on"]},
        {},
    )
    action_key = next(
        key
        for key in data_schema.schema
        if config_flow._schema_key_name(key) == CONF_ACTIVATION_SERVICE
    )
    action_selector = data_schema.schema[action_key]

    assert CONF_ENTITY_ID in {
        config_flow._schema_key_name(key) for key in data_schema.schema
    }
    assert action_selector.config["options"] == ["input_boolean/turn_on"]
    assert action_selector.config["custom_value"]


def test_service_selector_keeps_one_fallback_action():
    """An empty service registry does not leave the selector unusable."""
    data_schema = config_flow._service_fields_schema(
        managed_device_schema, {CONF_ACTIVATION_SERVICE: []}, {}
    )
    action_key = next(
        key
        for key in data_schema.schema
        if config_flow._schema_key_name(key) == CONF_ACTIVATION_SERVICE
    )

    assert data_schema.schema[action_key].config["options"] == ["switch/turn_on"]
    assert data_schema.schema[action_key].config["custom_value"]


async def test_device_flow_uses_fallback_when_service_registry_is_empty(
    hass: HomeAssistant,
    skip_hass_states_get,
    init_solar_optimizer_central_config,
    monkeypatch,
):
    """An empty registry still presents the documented fallback service."""
    if not hass.services.has_service("switch", "turn_on"):
        hass.services.async_register("switch", "turn_on", lambda call: None)
    monkeypatch.setattr(hass.services, "async_services", lambda: {})

    result = await hass.config_entries.flow.async_init(
        config_flow.DOMAIN, context={"source": "user"}
    )
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], user_input={CONF_DEVICE_TYPE: CONF_DEVICE}
    )
    action_key = next(
        key
        for key in result["data_schema"].schema
        if config_flow._schema_key_name(key) == CONF_ACTIVATION_SERVICE
    )
    assert result["data_schema"].schema[action_key].config["options"] == [
        "switch/turn_on"
    ]

    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        user_input={
            CONF_NAME: "Device",
            CONF_ENTITY_ID: "switch.fake_device",
            CONF_POWER_MAX: "1000",
            CONF_ACTIVATION_SERVICE: "switch/turn_on",
        },
    )

    assert result["type"] == FlowResultType.CREATE_ENTRY


async def test_device_flow_rejects_unregistered_action(
    hass: HomeAssistant,
    skip_hass_states_get,
    init_solar_optimizer_central_config,
):
    """An action that is not registered in HA is rejected."""
    hass.services.async_register(
        "input_boolean", "solar_optimizer_test", lambda call: None
    )
    result = await hass.config_entries.flow.async_init(
        config_flow.DOMAIN, context={"source": "user"}
    )
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], user_input={CONF_DEVICE_TYPE: CONF_DEVICE}
    )
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        user_input={
            CONF_NAME: "Device",
            CONF_ENTITY_ID: "input_boolean.fake_device",
            CONF_POWER_MAX: "1000",
            CONF_ACTIVATION_SERVICE: "input_boolean/not_registered",
        },
    )

    assert result["type"] == FlowResultType.FORM
    assert result["step_id"] == "device"
    assert result["errors"] == {CONF_ACTIVATION_SERVICE: "invalid_value"}


async def test_device_flow_rejects_malformed_action_parameter(
    hass: HomeAssistant,
    skip_hass_states_get,
    init_solar_optimizer_central_config,
    register_config_flow_services,
):
    """An action parameter must use the documented key:value format."""
    result = await hass.config_entries.flow.async_init(
        config_flow.DOMAIN, context={"source": "user"}
    )
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], user_input={CONF_DEVICE_TYPE: CONF_DEVICE}
    )
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        user_input={
            CONF_NAME: "Device",
            CONF_ENTITY_ID: "input_boolean.fake_device",
            CONF_POWER_MAX: "1000",
            CONF_ACTIVATION_SERVICE: "input_boolean/turn_on/malformed",
        },
    )

    assert result["type"] == FlowResultType.FORM
    assert result["step_id"] == "device"
    assert result["errors"] == {CONF_ACTIVATION_SERVICE: "invalid_value"}


async def test_device_flow_allows_registered_generic_manual_action(
    hass: HomeAssistant,
    skip_hass_states_get,
    init_solar_optimizer_central_config,
):
    """Registered generic services are offered and can be entered manually."""
    hass.services.async_register(
        "custom_domain", "custom_action", lambda call: None
    )
    result = await hass.config_entries.flow.async_init(
        config_flow.DOMAIN, context={"source": "user"}
    )
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], user_input={CONF_DEVICE_TYPE: CONF_DEVICE}
    )
    assert result["step_id"] == "device"
    action_key = next(
        key
        for key in result["data_schema"].schema
        if config_flow._schema_key_name(key) == CONF_ACTIVATION_SERVICE
    )
    assert "custom_domain/custom_action" in result["data_schema"].schema[
        action_key
    ].config["options"]

    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        user_input={
            CONF_NAME: "Device",
            CONF_ENTITY_ID: "input_boolean.fake_device",
            CONF_POWER_MAX: "1000",
            CONF_ACTIVATION_SERVICE: "custom_domain/custom_action",
        },
    )

    assert result["type"] == FlowResultType.CREATE_ENTRY
    assert result["data"][CONF_ACTIVATION_SERVICE] == "custom_domain/custom_action"


async def test_power_service_is_not_validated_without_power_entity(
    hass: HomeAssistant,
    skip_hass_states_get,
    init_solar_optimizer_central_config,
    register_config_flow_services,
):
    """A power service is ignored if no power entity is configured."""
    result = await hass.config_entries.flow.async_init(
        config_flow.DOMAIN, context={"source": "user"}
    )
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], user_input={CONF_DEVICE_TYPE: CONF_POWERED_DEVICE}
    )
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        user_input={
            CONF_NAME: "Device",
            CONF_ENTITY_ID: "input_boolean.fake_device",
            CONF_POWER_MAX: "1000",
            CONF_ACTIVATION_SERVICE: "input_boolean/turn_on",
            CONF_DEACTIVATION_SERVICE: "input_boolean/turn_off",
            CONF_CHANGE_POWER_SERVICE: "unknown_domain/not_registered",
        },
    )

    assert result["type"] == FlowResultType.CREATE_ENTRY
    assert result["data"][CONF_CHANGE_POWER_SERVICE] == "unknown_domain/not_registered"


@pytest.mark.parametrize(
    ("target_domain", "expected_type"),
    [
        ("number", FlowResultType.FORM),
        ("input_number", FlowResultType.CREATE_ENTRY),
    ],
)
async def test_power_service_checks_power_entity_domain(
    hass: HomeAssistant,
    skip_hass_states_get,
    init_solar_optimizer_central_config,
    register_config_flow_services,
    monkeypatch,
    target_domain,
    expected_type,
):
    """A power action is checked against its configured power entity domain."""
    hass.services.async_register(
        "custom_domain", "power_action", lambda call: None
    )

    async def service_descriptions(_hass):
        return {
            "custom_domain": {
                "power_action": {
                    "target": {"entity": {"domain": target_domain}}
                }
            }
        }

    monkeypatch.setattr(
        config_flow, "async_get_all_descriptions", service_descriptions
    )
    result = await hass.config_entries.flow.async_init(
        config_flow.DOMAIN, context={"source": "user"}
    )
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], user_input={CONF_DEVICE_TYPE: CONF_POWERED_DEVICE}
    )
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        user_input={
            CONF_NAME: "Device",
            CONF_ENTITY_ID: "input_boolean.fake_device",
            CONF_POWER_ENTITY_ID: "input_number.fake_power",
            CONF_POWER_MAX: "1000",
            CONF_ACTIVATION_SERVICE: "input_boolean/turn_on",
            CONF_DEACTIVATION_SERVICE: "input_boolean/turn_off",
            CONF_CHANGE_POWER_SERVICE: "custom_domain/power_action",
        },
    )

    assert result["type"] == expected_type
    if expected_type == FlowResultType.FORM:
        assert result["step_id"] == "powered_device"
        assert result["errors"] == {CONF_CHANGE_POWER_SERVICE: "invalid_value"}
    else:
        assert result["data"][CONF_CHANGE_POWER_SERVICE] == "custom_domain/power_action"


@pytest.mark.parametrize(
    ("target_domain", "expected_type"),
    [
        ("switch", FlowResultType.FORM),
        ("input_boolean", FlowResultType.CREATE_ENTRY),
    ],
)
async def test_device_flow_checks_declared_target_domain(
    hass: HomeAssistant,
    skip_hass_states_get,
    init_solar_optimizer_central_config,
    monkeypatch,
    target_domain,
    expected_type,
):
    """Services are checked against any declared entity target domain."""
    hass.services.async_register(
        "custom_domain", "switch_action", lambda call: None
    )

    async def service_descriptions(_hass):
        return {
            "custom_domain": {
                "switch_action": {
                    "target": {"entity": {"domain": target_domain}}
                }
            }
        }

    monkeypatch.setattr(
        config_flow, "async_get_all_descriptions", service_descriptions
    )
    result = await hass.config_entries.flow.async_init(
        config_flow.DOMAIN, context={"source": "user"}
    )
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], user_input={CONF_DEVICE_TYPE: CONF_DEVICE}
    )
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        user_input={
            CONF_NAME: "Device",
            CONF_ENTITY_ID: "input_boolean.fake_device",
            CONF_POWER_MAX: "1000",
            CONF_ACTIVATION_SERVICE: "custom_domain/switch_action",
        },
    )

    assert result["type"] == expected_type
    if expected_type == FlowResultType.FORM:
        assert result["step_id"] == "device"
        assert result["errors"] == {CONF_ACTIVATION_SERVICE: "invalid_value"}
    else:
        assert result["data"][CONF_ACTIVATION_SERVICE] == "custom_domain/switch_action"


async def _configure_device_without_battery_threshold(hass, device_type):
    """Add a device while omitting its battery threshold from the submitted form."""
    result = await hass.config_entries.flow.async_init(
        config_flow.DOMAIN, context={"source": "user"}
    )
    assert result["step_id"] == "user"

    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], user_input={CONF_DEVICE_TYPE: device_type}
    )
    expected_step = "device" if device_type == CONF_DEVICE else "powered_device"
    assert result["step_id"] == expected_step

    user_input = {
        CONF_NAME: "Device without a battery",
        CONF_ENTITY_ID: "input_boolean.fake_device_without_battery",
        CONF_POWER_MAX: "1000",
        CONF_ACTIVATION_SERVICE: "input_boolean/turn_on",
        CONF_DEACTIVATION_SERVICE: "input_boolean/turn_off",
    }
    assert CONF_BATTERY_SOC_THRESHOLD not in user_input

    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], user_input
    )
    await hass.async_block_till_done()
    assert result["type"] == FlowResultType.CREATE_ENTRY
    return result["data"]


async def test_simple_device_flow_defaults_battery_threshold_to_zero(
    hass: HomeAssistant,
    skip_hass_states_get,
    init_solar_optimizer_central_config,
    register_config_flow_services,
):
    """An on/off device flow accepts an omitted battery threshold."""
    data = await _configure_device_without_battery_threshold(hass, CONF_DEVICE)

    assert data[CONF_BATTERY_SOC_THRESHOLD] == "0"


async def test_powered_device_flow_defaults_battery_threshold_to_zero(
    hass: HomeAssistant,
    skip_hass_states_get,
    init_solar_optimizer_central_config,
    register_config_flow_services,
):
    """A powered device flow accepts an omitted battery threshold."""
    data = await _configure_device_without_battery_threshold(
        hass, CONF_POWERED_DEVICE
    )

    assert data[CONF_BATTERY_SOC_THRESHOLD] == "0"


async def test_powered_device_config(
    hass: HomeAssistant,
    skip_hass_states_get,
    init_solar_optimizer_central_config,
    register_config_flow_services,
):
    """Test a simple device configuration"""
    result = await hass.config_entries.flow.async_init(
        config_flow.DOMAIN, context={"source": "user"}
    )

    assert result["step_id"] == "user"
    assert result["type"] == FlowResultType.FORM
    assert result["errors"] == {}

    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], user_input={CONF_DEVICE_TYPE: CONF_POWERED_DEVICE}
    )

    assert result["step_id"] == "powered_device"
    assert result["type"] == FlowResultType.FORM
    assert result["errors"] == {}

    user_input = {
        CONF_NAME: "Equipement A",
        CONF_ENTITY_ID: "input_boolean.fake_device_a",
        CONF_POWER_MAX: "1000",
        CONF_POWER_MIN: 100,
        CONF_POWER_STEP: 150,
        CONF_CHECK_USABLE_TEMPLATE: "{{ True }}",
        CONF_CHECK_ACTIVE_TEMPLATE: "{{ False }}",
        CONF_DURATION_MIN: 0.3,
        CONF_DURATION_STOP_MIN: 0.1,
        CONF_DURATION_POWER_MIN: 3,
        CONF_ACTION_MODE: CONF_ACTION_MODE_ACTION,
        CONF_ACTIVATION_SERVICE: "input_boolean/turn_on",
        CONF_DEACTIVATION_SERVICE: "input_boolean/turn_off",
        CONF_CONVERT_POWER_DIVIDE_FACTOR: 6,
        CONF_CHANGE_POWER_SERVICE: "input_number/set_value",
        CONF_POWER_ENTITY_ID: "input_number.tesla_amps",
        CONF_BATTERY_SOC_THRESHOLD: "50",
        CONF_MAX_ON_TIME_PER_DAY_MIN: "10",
        CONF_MIN_ON_TIME_PER_DAY_MIN: "1",
        CONF_MAX_ON_TIME_OFFPEAK_MIN: "5",
        CONF_OFFPEAK_POWER: "550",
        CONF_OFFPEAK_TIME: "22:00",
    }

    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], user_input
    )
    await hass.async_block_till_done()

    assert result["type"] == FlowResultType.CREATE_ENTRY
    data = result.get("data")
    assert data is not None

    assert data.get(CONF_NAME) == "Equipement A"
    assert data.get(CONF_POWER_MAX) == "1000"
    assert data.get(CONF_POWER_MIN) == 100
    assert data.get(CONF_POWER_STEP) == 150
    assert data.get(CONF_CHECK_USABLE_TEMPLATE) == "{{ True }}"
    assert data.get(CONF_CHECK_ACTIVE_TEMPLATE) == "{{ False }}"
    assert data.get(CONF_DURATION_MIN) == 0.3
    assert data.get(CONF_DURATION_STOP_MIN) == 0.1
    assert data.get(CONF_DURATION_POWER_MIN) == 3
    assert data.get(CONF_ACTION_MODE) == CONF_ACTION_MODE_ACTION
    assert data.get(CONF_ACTIVATION_SERVICE) == "input_boolean/turn_on"
    assert data.get(CONF_DEACTIVATION_SERVICE) == "input_boolean/turn_off"
    assert data.get(CONF_CONVERT_POWER_DIVIDE_FACTOR) == 6
    assert data.get(CONF_CHANGE_POWER_SERVICE) == "input_number/set_value"
    assert data.get(CONF_POWER_ENTITY_ID) == "input_number.tesla_amps"
    assert data.get(CONF_BATTERY_SOC_THRESHOLD) == "50"
    assert data.get(CONF_MAX_ON_TIME_PER_DAY_MIN) == "10"
    assert data.get(CONF_MIN_ON_TIME_PER_DAY_MIN) == "1"
    assert data.get(CONF_MAX_ON_TIME_OFFPEAK_MIN) == "5"
    assert data.get(CONF_OFFPEAK_POWER) == "550"
    assert data.get(CONF_OFFPEAK_TIME) == "22:00"


async def test_powered_device_rejects_invalid_offpeak_values(
    hass: HomeAssistant,
    skip_hass_states_get,
    init_solar_optimizer_central_config,
    register_config_flow_services,
):
    """The flow rejects static values outside the off-peak constraints."""
    result = await hass.config_entries.flow.async_init(config_flow.DOMAIN, context={"source": "user"})
    result = await hass.config_entries.flow.async_configure(result["flow_id"], user_input={CONF_DEVICE_TYPE: CONF_POWERED_DEVICE})
    user_input = {
        CONF_NAME: "Equipement A",
        CONF_ENTITY_ID: "input_boolean.fake_device_a",
        CONF_POWER_MAX: "1000",
        CONF_POWER_MIN: 100,
        CONF_POWER_STEP: 100,
        CONF_DURATION_MIN: 0,
        CONF_ACTION_MODE: CONF_ACTION_MODE_ACTION,
        CONF_ACTIVATION_SERVICE: "input_boolean/turn_on",
        CONF_DEACTIVATION_SERVICE: "input_boolean/turn_off",
        CONF_BATTERY_SOC_THRESHOLD: "0",
        CONF_MAX_ON_TIME_PER_DAY_MIN: "10",
        CONF_MIN_ON_TIME_PER_DAY_MIN: "5",
        CONF_MAX_ON_TIME_OFFPEAK_MIN: "4",
        CONF_OFFPEAK_POWER: "50",
        CONF_OFFPEAK_TIME: "22:00",
    }

    result = await hass.config_entries.flow.async_configure(result["flow_id"], user_input)
    assert result["type"] == FlowResultType.FORM
    assert result["errors"] == {CONF_OFFPEAK_POWER: "invalid_value"}


@pytest.mark.parametrize("offpeak_max", ["4", "11"])
async def test_powered_device_rejects_incompatible_offpeak_duration(
    hass: HomeAssistant,
    skip_hass_states_get,
    init_solar_optimizer_central_config,
    register_config_flow_services,
    offpeak_max,
):
    """The flow rejects an off-peak maximum below the minimum or above daily max."""
    result = await hass.config_entries.flow.async_init(config_flow.DOMAIN, context={"source": "user"})
    result = await hass.config_entries.flow.async_configure(result["flow_id"], user_input={CONF_DEVICE_TYPE: CONF_POWERED_DEVICE})
    user_input = {
        CONF_NAME: "Equipement A",
        CONF_ENTITY_ID: "input_boolean.fake_device_a",
        CONF_POWER_MAX: "1000",
        CONF_POWER_MIN: 100,
        CONF_POWER_STEP: 100,
        CONF_DURATION_MIN: 0,
        CONF_ACTION_MODE: CONF_ACTION_MODE_ACTION,
        CONF_ACTIVATION_SERVICE: "input_boolean/turn_on",
        CONF_DEACTIVATION_SERVICE: "input_boolean/turn_off",
        CONF_BATTERY_SOC_THRESHOLD: "0",
        CONF_MAX_ON_TIME_PER_DAY_MIN: "10",
        CONF_MIN_ON_TIME_PER_DAY_MIN: "5",
        CONF_MAX_ON_TIME_OFFPEAK_MIN: offpeak_max,
        CONF_OFFPEAK_POWER: "600",
        CONF_OFFPEAK_TIME: "22:00",
    }

    result = await hass.config_entries.flow.async_configure(result["flow_id"], user_input)

    assert result["type"] == FlowResultType.FORM
    assert result["errors"] == {CONF_MAX_ON_TIME_OFFPEAK_MIN: "invalid_offpeak_duration"}


async def test_powered_device_rejects_incompatible_resolved_offpeak_duration(
    hass: HomeAssistant,
    skip_hass_states_get,
    init_solar_optimizer_central_config,
    register_config_flow_services,
):
    """The flow rejects a HC maximum incompatible with current template values."""
    hass.states.async_set("input_number.max_daily", 1440)
    hass.states.async_set("input_number.min_daily", 101)

    result = await hass.config_entries.flow.async_init(config_flow.DOMAIN, context={"source": "user"})
    result = await hass.config_entries.flow.async_configure(result["flow_id"], user_input={CONF_DEVICE_TYPE: CONF_POWERED_DEVICE})
    user_input = {
        CONF_NAME: "Tesla",
        CONF_ENTITY_ID: "input_boolean.fake_device_h",
        CONF_POWER_MAX: "1000",
        CONF_POWER_MIN: 0,
        CONF_POWER_STEP: 220,
        CONF_DURATION_MIN: 5,
        CONF_ACTION_MODE: CONF_ACTION_MODE_ACTION,
        CONF_ACTIVATION_SERVICE: "input_boolean/turn_on",
        CONF_DEACTIVATION_SERVICE: "input_boolean/turn_off",
        CONF_CHANGE_POWER_SERVICE: "input_number/set_value",
        CONF_BATTERY_SOC_THRESHOLD: "0",
        CONF_MAX_ON_TIME_PER_DAY_MIN: "{{ states('input_number.max_daily') }}",
        CONF_MIN_ON_TIME_PER_DAY_MIN: "{{ states('input_number.min_daily') }}",
        CONF_MAX_ON_TIME_OFFPEAK_MIN: "10",
        CONF_OFFPEAK_POWER: "440",
        CONF_OFFPEAK_TIME: "22:00",
    }

    result = await hass.config_entries.flow.async_configure(result["flow_id"], user_input)

    assert result["type"] == FlowResultType.FORM
    assert result["errors"] == {CONF_MAX_ON_TIME_OFFPEAK_MIN: "invalid_offpeak_duration"}
