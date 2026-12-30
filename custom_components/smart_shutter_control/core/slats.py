"""Venetian blinds (#131, #135): the slat step of each situation. No Home Assistant imports.

A step is carried out when the blind has arrived and the situation wants another opening than the slats
have: with the tilt position, or with a short move up. A short move leaves the blind a few per cent above its
target. That difference is remembered, so the controller does not take it for a position that still has to be
corrected (which would close the slats).
"""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from enum import StrEnum
from typing import Any

from .model import Reason
from .schedule import Phase

TOLERANCE = 2  # % module position


class SlatMode(StrEnum):
    TILT = "tilt"  # the cover has a tilt position
    SHORT = "short"  # a short move up


class SlatSituation(StrEnum):
    PROTECTION = "protection"  # heat or glare protection, "Close above"
    DARK_MORNING = "dark"  # the morning opening waits for the light level (#121)
    OPEN = "open"  # the day phase
    DUSK = "dusk"
    NIGHT = "night"  # the night phase, night closing in winter, "Close below"


_BY_PHASE = {Phase.DAY: SlatSituation.OPEN, Phase.DUSK: SlatSituation.DUSK, Phase.NIGHT: SlatSituation.NIGHT}


def situation(reason: str, phase: Phase, waiting: bool) -> SlatSituation | None:
    """The situation of a decision; None: no slat step (manual, lock, storm, frost, contacts, …)."""
    if reason in (Reason.SUN, Reason.GLARE, Reason.HEAT_LIMIT):
        return SlatSituation.PROTECTION
    if reason == Reason.COLD_LIMIT:
        return SlatSituation.NIGHT
    if reason not in (Reason.SCHEDULE, Reason.WINTER):
        return None
    if waiting:
        return SlatSituation.DARK_MORNING
    if reason == Reason.WINTER and phase is Phase.DAY:  # closed all day in the cold
        return None
    return _BY_PHASE.get(phase)


class SlatStatus(StrEnum):
    NONE = "none"
    PENDING = "pending"  # waiting for the cover to reach the target
    DONE = "done"


@dataclass(frozen=True)
class SlatSettings:
    mode: SlatMode | None = None  # None: no slat step
    # per situation: % tilt position (tilt) or seconds moving up (short); 0 = closed
    openings: Mapping[SlatSituation, float] = field(default_factory=dict)

    def opening(self, what: SlatSituation) -> float:
        return self.openings.get(what, 0)


class SlatState:
    def __init__(self) -> None:
        self.status = SlatStatus.NONE
        self.target: tuple[str, int] | None = None  # the controller's target the step belongs to
        self.base: int | None = None  # module position the blind arrived at
        self.rise = 0  # % module position the steps left the blind above `base`
        self.until = 0.0  # reports until then belong to the step
        # the opening the slats have (0: closed); None: open from a move up, nothing to do
        self.has: float | None = 0
        self.wanted: float = 0  # the opening of a pending step
        self.on_change: Callable[[], None] | None = None

    def order(self, target: tuple[str, int], wanted: float) -> None:
        """The opening the situation wants at this target; carried out once the blind stands there."""
        if self.has is None or wanted == self.has:
            self.cancel()
            return
        if (self.status, self.target, self.wanted) != (SlatStatus.PENDING, target, wanted):
            self.status, self.target, self.wanted = SlatStatus.PENDING, target, wanted
            self._changed()

    def cancel(self) -> None:
        """No step after all; where an earlier one left the blind stays remembered."""
        if self.status is SlatStatus.PENDING:
            self.status = SlatStatus.NONE if self.base is None else SlatStatus.DONE
            self._changed()

    def done(self, module: int, until: float) -> None:
        if self.base is None:
            self.base, self.rise = module, 0
        self.has, self.until = self.wanted, until
        self.status = SlatStatus.DONE
        self._changed()

    def observe(self, module: int | None, now: float) -> None:
        if self.base is None or module is None or now > self.until:
            return
        if module - self.base > self.rise:
            self.rise = module - self.base
            self._changed()

    def holds(self, target: tuple[str, int], module: int | None) -> bool:
        """Whether the blind still stands where the steps for this target left it."""
        if self.base is None or module is None or target != self.target:
            return False
        return self.base - TOLERANCE <= module <= self.base + self.rise + TOLERANCE

    def moved(self, opens: bool = False) -> None:
        """A move starts: a finished step is history, a pending one stays (the arrival check may retry).

        `opens`: the movement itself leaves the slats open (a short-move blind going up).
        """
        before = self._snapshot()
        self.has = None if opens else 0
        self.base, self.rise, self.until = None, 0, 0.0
        if self.status is SlatStatus.DONE:
            self.status, self.target = SlatStatus.NONE, None
        if self._snapshot() != before:
            self._changed()

    def drop(self) -> None:
        self.assume(0)

    def assume(self, opening: float) -> None:
        """Forget any step; the slats have this opening (moved by hand to where they are wanted)."""
        before = self._snapshot()
        self.status, self.target, self.has = SlatStatus.NONE, None, opening
        self.base, self.rise, self.until = None, 0, 0.0
        if self._snapshot() != before:
            self._changed()

    def _snapshot(self) -> tuple:
        return (self.status, self.target, self.has, self.base)

    def _changed(self) -> None:
        if self.on_change:
            self.on_change()

    def to_dict(self) -> dict[str, Any]:
        """What the slats have and where a finished step left the blind; a pending step is not kept."""
        if self.base is None:
            return {} if self.has == 0 else {"has": self.has}
        return {"target": list(self.target or ()), "base": self.base, "rise": self.rise, "has": self.has}

    @classmethod
    def from_dict(cls, data: dict[str, Any] | None) -> SlatState:
        state = cls()
        if not data:
            return state
        state.has = data.get("has")  # a step stored before #135 has none: leave it as it is
        if data.get("target") and data.get("base") is not None:
            kind, value = data["target"]
            state.status, state.target = SlatStatus.DONE, (str(kind), int(value))
            state.base, state.rise = int(data["base"]), int(data.get("rise", 0))
        return state
