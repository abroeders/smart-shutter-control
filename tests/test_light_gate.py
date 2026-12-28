"""Daylight gate (#121): morning and evening wait for the light level."""

from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from core.light_gate import GatedSchedule, GateSettings, GateState
from core.schedule import DaySchedule, HolidayCalendar, Phase, SunTimes, merged

TZ = ZoneInfo("Europe/Amsterdam")
DAY = (2026, 12, 15)  # a Tuesday; sunrise about 08:40, sunset about 16:25


def at(hh, mm=0, day=DAY):
    return datetime(*day, hh, mm, tzinfo=TZ)


class Lux:
    def __init__(self, value=None, sensor=True):
        self.value, self.sensor = value, sensor


def make(lux: Lux, **values):
    base = {
        "slit_phase": False,
        "weekday_open": "07:00",
        "dusk_phase": False,
        "close_offset": 0,
        "light_gate": True,
        "light_hold": 10,
        **values,
    }
    v = merged(base, None)
    schedule = DaySchedule(v, SunTimes(52.0, 5.0), HolidayCalendar(), TZ)
    return GatedSchedule(schedule, GateSettings.from_values(v), lambda: lux.value, lambda: lux.sensor)


def walk(gate: GatedSchedule, lux: Lux, start, end, levels, step=5):
    """Evaluate every `step` minutes; `levels(t)` is the lux at that moment. Returns the phase at the end."""
    t = start
    while t <= end:
        lux.value = levels(t)
        phase = gate.phase_at(t)
        t += timedelta(minutes=step)
    return phase


def test_gate_off_is_the_schedule():
    lux = Lux(0)
    gate = make(lux, light_gate=False)
    assert gate.phase_at(at(7, 30)) is Phase.DAY
    assert gate.state(at(7, 30)) is GateState.OFF


def test_no_sensor_is_the_schedule():
    lux = Lux(0, sensor=False)
    gate = make(lux)
    assert gate.phase_at(at(7, 30)) is Phase.DAY


def test_morning_waits_for_light_and_the_hold_time():
    lux = Lux()
    gate = make(lux, morning_lux=400)
    assert walk(gate, lux, at(6, 0), at(7, 55), lambda t: 100) is Phase.NIGHT  # dark: stays closed
    assert gate.state(at(7, 55)) is GateState.WAITING
    levels = lambda t: 500 if t >= at(8, 0) else 100  # noqa: E731
    assert walk(gate, lux, at(8, 0), at(8, 5), levels) is Phase.NIGHT  # level reached, hold not yet
    assert walk(gate, lux, at(8, 10), at(8, 10), levels) is Phase.DAY
    assert gate.released["morning"] == at(8, 10)


def test_morning_is_never_before_the_scheduled_time():
    lux = Lux()
    gate = make(lux)
    assert walk(gate, lux, at(5, 0), at(6, 55), lambda t: 5000) is Phase.NIGHT
    assert walk(gate, lux, at(7, 0), at(7, 10), lambda t: 5000) is Phase.DAY


def test_morning_opens_at_open_latest_when_it_stays_dark():
    lux = Lux()
    gate = make(lux, open_latest="09:30")
    assert walk(gate, lux, at(6, 0), at(9, 25), lambda t: 50) is Phase.NIGHT
    assert walk(gate, lux, at(9, 30), at(9, 30), lambda t: 50) is Phase.DAY
    assert gate.state(at(9, 30)) is GateState.PASSED or gate.state(at(9, 30)) is GateState.WAITING
    assert "morning" in gate.fallback


def test_a_dip_resets_the_hold_time():
    lux = Lux()
    gate = make(lux, morning_lux=400)
    levels = lambda t: 100 if t == at(8, 5) else 500  # noqa: E731
    assert walk(gate, lux, at(8, 0), at(8, 15), levels) is Phase.NIGHT  # the dip restarted the hold time
    assert walk(gate, lux, at(8, 20), at(8, 20), levels) is Phase.DAY


def test_latch_no_reclose_at_noon_and_next_day_resets():
    lux = Lux()
    gate = make(lux)
    walk(gate, lux, at(7, 0), at(7, 15), lambda t: 900)
    assert gate.phase_at(at(7, 15)) is Phase.DAY
    lux.value = 10  # a dark storm cloud at noon
    assert gate.phase_at(at(12, 0)) is Phase.DAY
    next_day = (2026, 12, 16)
    assert gate.phase_at(at(5, 0, next_day)) is Phase.NIGHT
    assert gate.released == {}


def test_evening_closes_when_it_gets_dark_but_not_before_the_earliest_time():
    lux = Lux()
    gate = make(lux, close_earliest="17:30", close_latest="22:00", evening_lux=200)
    walk(gate, lux, at(7, 0), at(7, 15), lambda t: 900)
    assert walk(gate, lux, at(16, 0), at(17, 25), lambda t: 20) is Phase.DAY  # dark but before 17:30
    assert walk(gate, lux, at(17, 30), at(17, 35), lambda t: 20) is Phase.DAY  # hold time
    assert walk(gate, lux, at(17, 40), at(17, 40), lambda t: 20) is Phase.NIGHT


def test_evening_waits_for_darkness_until_the_latest_time():
    lux = Lux()
    gate = make(lux, close_latest="21:00")
    walk(gate, lux, at(7, 0), at(7, 15), lambda t: 900)
    assert walk(gate, lux, at(16, 0), at(20, 55), lambda t: 5000) is Phase.DAY  # bright all evening
    assert walk(gate, lux, at(21, 0), at(21, 0), lambda t: 5000) is Phase.NIGHT
    assert "night" in gate.fallback


def test_dusk_phase_with_its_own_level():
    lux = Lux()
    gate = make(lux, dusk_phase=True, close_offset=60, dusk_lux=300, evening_lux=50, close_latest="22:00")
    walk(gate, lux, at(7, 0), at(7, 15), lambda t: 900)
    assert walk(gate, lux, at(16, 0), at(16, 50), lambda t: 1000) is Phase.DAY  # sunset passed, still light
    assert walk(gate, lux, at(16, 55), at(17, 10), lambda t: 250) is Phase.DUSK
    assert walk(gate, lux, at(17, 15), at(17, 40), lambda t: 20) is Phase.NIGHT


def test_gate_is_restored_after_a_restart():
    lux = Lux()
    gate = make(lux)
    walk(gate, lux, at(7, 0), at(7, 15), lambda t: 900)
    stored = gate.to_dict()
    again = make(Lux(5))
    restored = GatedSchedule(again.schedule, again.settings, lambda: 5, lambda: True, stored)
    assert restored.phase_at(at(12, 0)) is Phase.DAY
