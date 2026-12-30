"""A motor power reading that is stuck above the threshold stops counting (#134)."""

from datetime import timedelta

from homeassistant.core import HomeAssistant

from .conftest import LIVING, add_shutter, setup_base

POWER = "sensor.living_room_motor_power"


def power(hass: HomeAssistant, watts: str) -> None:
    hass.states.async_set(POWER, watts, {"device_class": "power", "unit_of_measurement": "W"})


async def shutter(hass: HomeAssistant):
    power(hass, "0")
    entry = await setup_base(hass)
    await add_shutter(hass, entry, LIVING, motor_power=POWER)
    await hass.async_block_till_done()
    coordinator = entry.runtime_data
    return coordinator, next(iter(coordinator.shutters.values()))


async def test_stuck_reading_stops_counting(hass: HomeAssistant, covers, freezer) -> None:
    coordinator, controller = await shutter(hass)
    power(hass, "80")  # the only report of this run; the report of 0 W gets lost
    await hass.async_block_till_done()
    freezer.tick(timedelta(seconds=179))  # travel time unknown: a move takes at most 180 s
    await coordinator.async_tick()
    assert controller.moving() is not None
    assert controller.detector.motor

    freezer.tick(timedelta(seconds=2))
    assert controller.moving() is None
    await coordinator.async_tick()
    assert not controller.detector.motor  # the next start by hand is seen again

    controller.resume()
    controller.detector.command = None  # at night the schedule's own move would explain the motor start
    power(hass, "0")
    power(hass, "80")
    await hass.async_block_till_done()
    assert controller.pause.on


async def test_repeated_reading_and_moving_cover_stay_running(hass: HomeAssistant, covers, freezer) -> None:
    _coordinator, controller = await shutter(hass)
    power(hass, "80")
    freezer.tick(timedelta(seconds=120))
    power(hass, "80")  # the same value again keeps it fresh
    freezer.tick(timedelta(seconds=120))
    assert controller.moving() is not None

    hass.states.async_set(LIVING, "closing", {"current_position": 40, "supported_features": 15})
    freezer.tick(timedelta(seconds=600))
    assert controller.adapter.motor_running(controller.arrival.deadline)
