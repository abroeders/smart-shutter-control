"""Daylight gate (#121): the morning and evening transitions of the schedule wait for a light level.

The gate only delays a transition, never advances it, and each transition is released once per day. Without a
usable light sensor, or with the gate off, the schedule is used as it is. No Home Assistant imports.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass
from datetime import date, datetime, timedelta, tzinfo
from enum import StrEnum
from typing import Any

from .schedule import DaySchedule, Phase, Transition, _on

DEFAULT_MORNING_LUX = 400.0
DEFAULT_DUSK_LUX = 200.0
DEFAULT_EVENING_LUX = 200.0
DEFAULT_HOLD = 10  # min
MORNING_GRACE = timedelta(hours=3)  # the longest wait without "Open not after"
EVENING_GRACE = timedelta(hours=2)  # the longest wait without "Close not after"

MORNING, DUSK, NIGHT = "morning", "dusk", "night"


class GateState(StrEnum):
    OFF = "off"  # gate off, or no usable light sensor
    WAITING = "waiting"  # a transition is waiting for the light level
    PASSED = "passed"  # every transition of today is released
    FALLBACK = "fallback"  # released at the latest time, the level was not reached (or no reading)


@dataclass(frozen=True)
class GateSettings:
    """What the user configured; `dusk_lux` None leaves the dusk phase sunset-based."""

    morning_lux: float
    dusk_lux: float | None
    evening_lux: float
    hold: timedelta
    open_latest: Any
    close_earliest: Any
    close_latest: Any

    @classmethod
    def from_values(cls, v: Mapping[str, Any]) -> GateSettings | None:
        """None when the gate is off in these schedule values."""
        if not _on(v.get("light_gate", False)):
            return None
        dusk = v.get("dusk_lux")
        return cls(
            float(v.get("morning_lux") or DEFAULT_MORNING_LUX),
            float(dusk) if dusk not in (None, "") else None,
            float(v.get("evening_lux") or DEFAULT_EVENING_LUX),
            timedelta(minutes=float(v.get("light_hold") or DEFAULT_HOLD)),
            v.get("open_latest"),
            v.get("close_earliest"),
            v.get("close_latest"),
        )


class _Gate:
    """One gated transition: its start, its latest time and the level that releases it."""

    def __init__(self, key: str, start: datetime, cap: datetime, level: float, rising: bool) -> None:
        self.key, self.start, self.cap, self.level, self.rising = key, start, max(cap, start), level, rising

    def met(self, lux: float) -> bool:
        return lux >= self.level if self.rising else lux <= self.level


class GatedSchedule:
    """A `DaySchedule` whose morning, dusk and closing wait for the light level. It answers the same
    questions as the schedule it wraps (everything else is delegated)."""

    def __init__(
        self,
        schedule: DaySchedule,
        settings: GateSettings | None,
        lux: Callable[[], float | None],
        has_sensor: Callable[[], bool],
        stored: Mapping[str, Any] | None = None,
    ) -> None:
        self.schedule = schedule
        self.settings = settings
        self.lux = lux
        self.has_sensor = has_sensor
        self.on_change: Callable[[], None] | None = None
        data = stored or {}
        self.day: date | None = date.fromisoformat(data["day"]) if data.get("day") else None
        self.released: dict[str, datetime] = {
            k: datetime.fromisoformat(v) for k, v in (data.get("released") or {}).items()
        }
        self.fallback: set[str] = set(data.get("fallback") or [])
        self._since: dict[str, datetime] = {}
        self.last_lux: float | None = None

    def __getattr__(self, name: str) -> Any:  # transitions, values …
        return getattr(self.schedule, name)

    @property
    def tz(self) -> tzinfo:
        return self.schedule.tz

    def shifts(self, day: date) -> tuple[int, int]:
        return self.schedule.shifts(day)

    def target(self, phase: Phase) -> int:
        return self.schedule.target(phase)

    def sleep_in_until(self, now: datetime) -> datetime:
        return self.schedule.sleep_in_until(now)

    # --- persistence -----------------------------------------------------------------------------
    def to_dict(self) -> dict[str, Any]:
        return {
            "day": self.day.isoformat() if self.day else None,
            "released": {k: v.isoformat() for k, v in self.released.items()},
            "fallback": sorted(self.fallback),
        }

    def _save(self) -> None:
        if self.on_change:
            self.on_change()

    # --- the gates of a day --------------------------------------------------------------------------
    @property
    def active(self) -> bool:
        return self.settings is not None and self.has_sensor()

    def _gates(self, day: date) -> dict[str, tuple[Transition, _Gate]]:
        s = self.settings
        assert s is not None
        sched = self.schedule
        transitions = sched.transitions(day)
        morning_shift, evening_shift = (timedelta(minutes=m) for m in sched.shifts(day))
        out: dict[str, tuple[Transition, _Gate]] = {}
        first = next((t for t in transitions if t.phase in (Phase.SLIT, Phase.DAY)), None)
        if first is not None:
            latest = sched._at(day, s.open_latest)
            cap = latest + morning_shift if latest else first.at + MORNING_GRACE
            out[MORNING] = (first, _Gate(MORNING, first.at, cap, s.morning_lux, rising=True))
        night = next((t for t in transitions if t.phase is Phase.NIGHT), None)
        if night is not None:
            earliest = sched._at(day, s.close_earliest)
            start = min(night.at, earliest + evening_shift) if earliest else night.at
            latest = sched._at(day, s.close_latest)
            cap = latest + evening_shift if latest else night.at + EVENING_GRACE
            cap = max(cap, night.at)
            out[NIGHT] = (night, _Gate(NIGHT, start, cap, s.evening_lux, rising=False))
            dusk = next((t for t in transitions if t.phase is Phase.DUSK), None)
            if dusk is not None and s.dusk_lux is not None:
                out[DUSK] = (dusk, _Gate(DUSK, dusk.at, cap, s.dusk_lux, rising=False))
        return out

    def _observe(self, gate: _Gate, now: datetime, lux: float | None) -> None:
        """Release the gate once the level has held, or at its latest time."""
        if gate.key in self.released or now < gate.start:
            return
        assert self.settings is not None
        if lux is not None and gate.met(lux):
            since = self._since.setdefault(gate.key, now)
            if now - since >= self.settings.hold:
                self._release(gate.key, now, fallback=False)
                return
        else:
            self._since.pop(gate.key, None)
        if now >= gate.cap:
            self._release(gate.key, gate.cap, fallback=True)

    def _release(self, key: str, at: datetime, fallback: bool) -> None:
        self.released[key] = at
        if fallback:
            self.fallback.add(key)
        self._save()

    def _new_day(self, day: date) -> None:
        if self.day != day:
            self.day, self.released, self.fallback, self._since = day, {}, set(), {}
            self._save()

    def _effective(self, now: datetime) -> list[Transition]:
        """Today's transitions as they happen with the gate: released ones at their release time, waiting
        ones (and everything behind them) not yet."""
        day = now.date()
        self._new_day(day)
        transitions = self.schedule.transitions(day)
        gates = self._gates(day)
        lux = self.lux()
        self.last_lux = lux
        for _, gate in gates.values():
            self._observe(gate, now, lux)
        night_at = self.released.get(NIGHT)
        out: list[Transition] = []
        floor: datetime | None = None  # a transition never comes before the gated one in front of it
        for t in transitions:
            at = t.at
            key = next((k for k, (g, _) in gates.items() if g == t), None)
            if key is not None:
                if key not in self.released:
                    if now >= gates[key][1].start or key == MORNING:
                        break  # waiting, or not started: the rest comes after it
                    out.append(t)
                    continue
                at = max(at, self.released[key])
                if key == DUSK and night_at is not None and at >= night_at:
                    continue  # dark enough for the closing first: the dusk phase is skipped
            if floor is not None:
                at = max(at, floor)
            floor = at
            out.append(Transition(at, t.phase))
        return out

    # --- the schedule's questions ----------------------------------------------------------------
    def phase_at(self, now: datetime) -> Phase:
        local = now.astimezone(self.schedule.tz)
        if not self.active:
            return self.schedule.phase_at(now)
        current = self._previous_phase(local)
        for t in self._effective(local):
            if t.at <= local:
                current = t.phase
        return current

    def _previous_phase(self, local: datetime) -> Phase:
        """The phase before today's first transition: the last one of the days before."""
        before = datetime.combine(local.date(), datetime.min.time(), self.schedule.tz) - timedelta(seconds=1)
        return self.schedule.phase_at(before)

    def morning_waiting(self, now: datetime) -> bool:
        """The morning time has come, the light level has not yet (#135)."""
        if not self.active:
            return False
        local = now.astimezone(self.schedule.tz)
        self._effective(local)
        morning = self._gates(local.date()).get(MORNING)
        return morning is not None and MORNING not in self.released and morning[1].start <= local

    def state(self, now: datetime) -> GateState:
        """For the schedule sensor."""
        if not self.active:
            return GateState.OFF
        local = now.astimezone(self.schedule.tz)
        self._effective(local)
        gates = self._gates(local.date())
        if any(k not in self.released for k in gates):
            return GateState.WAITING if any(g.start <= local for _, g in gates.values()) else GateState.PASSED
        return GateState.FALLBACK if self.fallback else GateState.PASSED
