"""Venetian blinds (#131): the slat step after a sun protection move down. No Home Assistant imports.

The step is ordered with the move, carried out when the cover reports the target, and leaves the blind a few
per cent above that target when it is done with a short move up. That difference is remembered, so the
controller does not take it for a position that still has to be corrected (which would close the slats).
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from enum import StrEnum
from typing import Any

from .model import Reason

PROTECTION = (Reason.SUN, Reason.GLARE)
TOLERANCE = 2  # % module position


class SlatMode(StrEnum):
    TILT = "tilt"  # the cover has a tilt position
    SHORT = "short"  # a short move up


class SlatStatus(StrEnum):
    NONE = "none"
    PENDING = "pending"  # waiting for the cover to reach the target
    DONE = "done"


@dataclass(frozen=True)
class SlatSettings:
    mode: SlatMode | None = None  # None: no slat step
    opening: int = 50  # % tilt position (tilt)
    seconds: float = 2.5  # how long the blind moves up (short)


def step_wanted(reason: str, position: int | None, target: int) -> bool:
    """Only after a sun protection rule orders a move down."""
    return reason in PROTECTION and position is not None and position > target


class SlatState:
    def __init__(self) -> None:
        self.status = SlatStatus.NONE
        self.target: tuple[str, int] | None = None  # the controller's target the step belongs to
        self.base: int | None = None  # module position the blind arrived at
        self.rise = 0  # % module position the step left the blind above `base`
        self.until = 0.0  # reports until then belong to the step
        self.on_change: Callable[[], None] | None = None

    def order(self, target: tuple[str, int]) -> None:
        self._set(SlatStatus.PENDING, target)

    def done(self, base: int, until: float) -> None:
        self.base, self.rise, self.until = base, 0, until
        self._set(SlatStatus.DONE, self.target)

    def observe(self, module: int | None, now: float) -> None:
        if self.base is None or module is None or now > self.until:
            return
        if module - self.base > self.rise:
            self.rise = module - self.base
            self._changed()

    def holds(self, target: tuple[str, int], module: int | None) -> bool:
        """Whether the blind still stands where the step for this target left it."""
        if self.status is not SlatStatus.DONE or target != self.target:
            return False
        if self.base is None or module is None:
            return False
        return self.base - TOLERANCE <= module <= self.base + self.rise + TOLERANCE

    def moved(self) -> None:
        """A move starts: a finished step is history, a pending one stays (the arrival check may retry)."""
        if self.status is SlatStatus.DONE:
            self.drop()

    def drop(self) -> None:
        if self.status is SlatStatus.NONE:
            return
        self.base, self.rise, self.until = None, 0, 0.0
        self._set(SlatStatus.NONE, None)

    def _set(self, status: SlatStatus, target: tuple[str, int] | None) -> None:
        self.status, self.target = status, target
        self._changed()

    def _changed(self) -> None:
        if self.on_change:
            self.on_change()

    def to_dict(self) -> dict[str, Any]:
        """Only a finished step is worth keeping over a restart."""
        if self.status is not SlatStatus.DONE:
            return {}
        return {"target": list(self.target or ()), "base": self.base, "rise": self.rise}

    @classmethod
    def from_dict(cls, data: dict[str, Any] | None) -> SlatState:
        state = cls()
        if data and data.get("target") and data.get("base") is not None:
            kind, value = data["target"]
            state.status, state.target = SlatStatus.DONE, (str(kind), int(value))
            state.base, state.rise = int(data["base"]), int(data.get("rise", 0))
        return state
