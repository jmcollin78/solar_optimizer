""" Testing the ConfigFlow """

# pylint: disable=unused-argument, wildcard-import, unused-wildcard-import

import itertools
import pytest
from datetime import time
from unittest.mock import patch

from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResultType, InvalidData
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.solar_optimizer import config_flow
from custom_components.solar_optimizer.config_schema import (
    managed_device_schema,
    power_managed_device_schema,
)

from custom_components.solar_optimizer.const import *
from custom_components.solar_optimizer.coordinator import SolarOptimizerCoordinator


@pytest.fixture
async def unload_test_central_entry_after_use(hass: HomeAssistant, init_solar_optimizer_central_config):
    """Unload the central entry after tests that reload its platforms."""
    yield
    central_entry = next(entry for entry in hass.config_entries.async_entries(config_flow.DOMAIN) if entry.data.get(CONF_DEVICE_TYPE) == CONF_DEVICE_CENTRAL)
    assert await hass.config_entries.async_unload(central_entry.entry_id)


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
        CONF_OFFPEAK_ENTITY_ID: "binary_sensor.shared_offpeak",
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


async def test_central_options_update_global_offpeak_listener(
    hass: HomeAssistant,
    skip_hass_states_get,
    init_solar_optimizer_central_config,
    unload_test_central_entry_after_use,
):
    """Central options updates replace and remove the shared entity listener."""
    coordinator = SolarOptimizerCoordinator.get_coordinator()

    class DeviceUsingGlobalOffpeak:
        @property
        def unique_id(self):
            return "test_device_using_global_offpeak"

        @property
        def offpeak_entity_id(self):
            return coordinator.offpeak_entity_id

    test_device = DeviceUsingGlobalOffpeak()
    coordinator._devices.append(test_device)
    central_entry = next(entry for entry in hass.config_entries.async_entries(config_flow.DOMAIN) if entry.data.get(CONF_DEVICE_TYPE) == CONF_DEVICE_CENTRAL)
    registered_entities = []

    def record_listener(_hass, entity_ids, _listener):
        registered_entities.append(set(entity_ids))
        return lambda: None

    try:
        with patch(
            "custom_components.solar_optimizer.coordinator.async_track_state_change_event",
            side_effect=record_listener,
        ):
            new_entity_input = {key: value for key, value in central_entry.data.items() if key not in {CONF_NAME, CONF_DEVICE_TYPE}}
            new_entity_input[CONF_OFFPEAK_ENTITY_ID] = "binary_sensor.shared_tariff"
            result = await hass.config_entries.options.async_init(central_entry.entry_id)
            result = await hass.config_entries.options.async_configure(result["flow_id"], new_entity_input)
            await hass.async_block_till_done()

            assert result["type"] == FlowResultType.CREATE_ENTRY
            assert coordinator.offpeak_entity_id == "binary_sensor.shared_tariff"
            assert registered_entities[-1] == {"binary_sensor.shared_tariff"}

            cleared_entity_input = {key: value for key, value in central_entry.data.items() if key not in {CONF_NAME, CONF_DEVICE_TYPE, CONF_OFFPEAK_ENTITY_ID}}
            result = await hass.config_entries.options.async_init(central_entry.entry_id)
            result = await hass.config_entries.options.async_configure(result["flow_id"], cleared_entity_input)
            await hass.async_block_till_done()

            assert result["type"] == FlowResultType.CREATE_ENTRY
            assert coordinator.offpeak_entity_id is None
            assert coordinator._unsub_events is None
    finally:
        coordinator.remove_device(test_device.unique_id)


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
    hass: HomeAssistant, skip_hass_states_get, init_solar_optimizer_central_config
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
        CONF_OFFPEAK_USE_ENTITY: True,
    }

    hass.states.async_set("binary_sensor.shared_offpeak", "on")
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
    assert data.get(CONF_OFFPEAK_USE_ENTITY) is True
    assert CONF_OFFPEAK_ENTITY_ID not in data
    assert data.get(CONF_OFFPEAK_TIME) is None


async def test_offpeak_entity_is_required_on_the_device_form_when_enabled(hass: HomeAssistant, init_solar_optimizer_central_config):
    """Entity mode cannot be selected if no shared entity is configured."""
    coordinator = SolarOptimizerCoordinator.get_coordinator()
    coordinator._offpeak_entity_id = None
    result = await hass.config_entries.flow.async_init(config_flow.DOMAIN, context={"source": "user"})
    result = await hass.config_entries.flow.async_configure(result["flow_id"], user_input={CONF_DEVICE_TYPE: CONF_DEVICE})

    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        {
            CONF_NAME: "Device",
            CONF_ENTITY_ID: "input_boolean.device",
            CONF_POWER_MAX: "1000",
            CONF_ACTIVATION_SERVICE: "input_boolean/turn_on",
            CONF_OFFPEAK_USE_ENTITY: True,
        },
    )

    assert result["step_id"] == "device"
    assert result["type"] == FlowResultType.FORM
    assert result["errors"] == {CONF_OFFPEAK_USE_ENTITY: "invalid_value"}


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
    assert CONF_OFFPEAK_ENTITY_ID not in result["data"]
    return result["data"]


async def test_simple_device_flow_defaults_battery_threshold_to_zero(
    hass: HomeAssistant, skip_hass_states_get, init_solar_optimizer_central_config
):
    """An on/off device flow accepts an omitted battery threshold."""
    data = await _configure_device_without_battery_threshold(hass, CONF_DEVICE)

    assert data[CONF_BATTERY_SOC_THRESHOLD] == "0"


async def test_powered_device_flow_defaults_battery_threshold_to_zero(
    hass: HomeAssistant, skip_hass_states_get, init_solar_optimizer_central_config
):
    """A powered device flow accepts an omitted battery threshold."""
    data = await _configure_device_without_battery_threshold(
        hass, CONF_POWERED_DEVICE
    )

    assert data[CONF_BATTERY_SOC_THRESHOLD] == "0"


async def test_powered_device_uses_global_entity_mode(hass: HomeAssistant, init_solar_optimizer_central_config):
    """A powered device can select the globally configured entity mode."""
    result = await hass.config_entries.flow.async_init(config_flow.DOMAIN, context={"source": "user"})
    result = await hass.config_entries.flow.async_configure(result["flow_id"], user_input={CONF_DEVICE_TYPE: CONF_POWERED_DEVICE})

    hass.states.async_set("binary_sensor.shared_offpeak", "on")
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        {
            CONF_NAME: "Powered device",
            CONF_ENTITY_ID: "input_boolean.powered_device",
            CONF_POWER_MAX: "1000",
            CONF_ACTIVATION_SERVICE: "input_boolean/turn_on",
            CONF_DEACTIVATION_SERVICE: "input_boolean/turn_off",
            CONF_OFFPEAK_USE_ENTITY: True,
        },
    )
    await hass.async_block_till_done()

    assert result["type"] == FlowResultType.CREATE_ENTRY
    assert result["data"][CONF_OFFPEAK_USE_ENTITY] is True
    assert CONF_OFFPEAK_ENTITY_ID not in result["data"]


@pytest.mark.parametrize("device_type", [CONF_DEVICE, CONF_POWERED_DEVICE])
async def test_options_flow_switches_between_entity_and_schedule_modes(hass: HomeAssistant, init_solar_optimizer_central_config, device_type):
    """Both options forms can switch between the global entity and their schedule."""
    hass.states.async_set("binary_sensor.shared_offpeak", "on")
    step_id = "device" if device_type == CONF_DEVICE else "powered_device"
    device_data = {
        CONF_DEVICE_TYPE: device_type,
        CONF_NAME: "Device",
        CONF_ENTITY_ID: "switch.device",
        CONF_POWER_MAX: "1000",
        CONF_ACTIVATION_SERVICE: "switch/turn_on",
        CONF_OFFPEAK_USE_ENTITY: True,
    }
    if device_type == CONF_POWERED_DEVICE:
        device_data[CONF_DEACTIVATION_SERVICE] = "switch/turn_off"
    entry = MockConfigEntry(
        domain=config_flow.DOMAIN,
        title="Device",
        unique_id=f"{device_type}_with_offpeak_entity",
        data=device_data,
    )
    entry.add_to_hass(hass)

    result = await hass.config_entries.options.async_init(entry.entry_id)
    assert result["step_id"] == step_id
    assert result["type"] == FlowResultType.FORM

    keep_entity_input = {
        CONF_NAME: "Device",
        CONF_ENTITY_ID: "switch.device",
        CONF_POWER_MAX: "1000",
        CONF_ACTIVATION_SERVICE: "switch/turn_on",
        CONF_OFFPEAK_USE_ENTITY: True,
    }
    if device_type == CONF_POWERED_DEVICE:
        keep_entity_input[CONF_DEACTIVATION_SERVICE] = "switch/turn_off"
    result = await hass.config_entries.options.async_configure(result["flow_id"], keep_entity_input)
    assert result["type"] == FlowResultType.CREATE_ENTRY
    assert entry.data[CONF_OFFPEAK_USE_ENTITY] is True
    assert CONF_OFFPEAK_ENTITY_ID not in entry.data

    missing_entity_input = {
        CONF_NAME: "Device",
        CONF_ENTITY_ID: "switch.device",
        CONF_POWER_MAX: "1000",
        CONF_ACTIVATION_SERVICE: "switch/turn_on",
        CONF_OFFPEAK_USE_ENTITY: True,
    }
    if device_type == CONF_POWERED_DEVICE:
        missing_entity_input[CONF_DEACTIVATION_SERVICE] = "switch/turn_off"

    # Entity mode uses the shared selector from the central configuration.
    result = await hass.config_entries.options.async_init(entry.entry_id)
    result = await hass.config_entries.options.async_configure(result["flow_id"], missing_entity_input)
    assert result["type"] == FlowResultType.CREATE_ENTRY
    assert CONF_OFFPEAK_ENTITY_ID not in entry.data

    result = await hass.config_entries.options.async_init(entry.entry_id)
    assert result["step_id"] == step_id
    schedule_input = {
        CONF_NAME: "Device",
        CONF_ENTITY_ID: "switch.device",
        CONF_POWER_MAX: "1000",
        CONF_ACTIVATION_SERVICE: "switch/turn_on",
        CONF_OFFPEAK_USE_ENTITY: False,
    }
    if device_type == CONF_POWERED_DEVICE:
        schedule_input[CONF_DEACTIVATION_SERVICE] = "switch/turn_off"
    result = await hass.config_entries.options.async_configure(
        result["flow_id"],
        schedule_input,
    )
    assert result["type"] == FlowResultType.CREATE_ENTRY
    assert entry.data[CONF_OFFPEAK_USE_ENTITY] is False
    assert CONF_OFFPEAK_ENTITY_ID not in entry.data

    # Re-enable entity mode without resubmitting the unchanged selector value.
    result = await hass.config_entries.options.async_init(entry.entry_id)
    result = await hass.config_entries.options.async_configure(result["flow_id"], missing_entity_input)
    assert result["type"] == FlowResultType.CREATE_ENTRY
    assert entry.data[CONF_OFFPEAK_USE_ENTITY] is True
    assert CONF_OFFPEAK_ENTITY_ID not in entry.data


async def test_powered_device_config(
    hass: HomeAssistant, skip_hass_states_get, init_solar_optimizer_central_config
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


async def test_powered_device_rejects_invalid_offpeak_values(hass: HomeAssistant, skip_hass_states_get, init_solar_optimizer_central_config):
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
