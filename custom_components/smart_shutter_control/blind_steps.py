"""The texts of a venetian blind in the shutter flow (#137).

Home Assistant translates by step, abort reason and progress action, so a blind gets its own ids with the
suffix `_blind`. A blind's step runs the same method as the shutter's.
"""

from __future__ import annotations

from typing import Any

from .shutter_settings import is_blind

SUFFIX = "_blind"
STEPS = frozenset(
    {
        "add_point",
        "cal_assistant",
        "cal_measure",
        "cal_table",
        "calibrate",
        "contacts",
        "daylight",
        "details",
        "reconfigure",
        "settings",
    }
)
ABORTS = frozenset({"reconfigure_successful", "storm"})
PROGRESS = frozenset({"moving", "timing"})


class BlindSteps:
    """Mixin for the shutter's subentry flow; comes before the other bases."""

    _identity: dict[str, Any]

    def _for_blind(self) -> bool:
        """By the type chosen in this flow, else the stored one; unknown while adding (the first page)."""
        if identity := getattr(self, "_identity", None):
            return is_blind(identity)
        flow: Any = self
        if flow.source == "reconfigure":
            return is_blind(flow._get_reconfigure_subentry().data)
        return False

    def _named(self, kwargs: dict[str, Any], key: str, names: frozenset[str]) -> dict[str, Any]:
        if kwargs.get(key) in names and self._for_blind():
            return {**kwargs, key: kwargs[key] + SUFFIX}
        return kwargs

    def async_show_form(self, **kwargs: Any) -> Any:
        return super().async_show_form(**self._named(kwargs, "step_id", STEPS))  # type: ignore[misc]

    def async_show_menu(self, **kwargs: Any) -> Any:
        return super().async_show_menu(**self._named(kwargs, "step_id", STEPS))  # type: ignore[misc]

    def async_show_progress(self, **kwargs: Any) -> Any:
        kwargs = self._named(kwargs, "progress_action", PROGRESS)
        return super().async_show_progress(**kwargs)  # type: ignore[misc]

    def async_abort(self, **kwargs: Any) -> Any:
        return super().async_abort(**self._named(kwargs, "reason", ABORTS))  # type: ignore[misc]

    def __getattr__(self, name: str) -> Any:
        """`async_step_<step>_blind` is `async_step_<step>`."""
        if name.startswith("async_step_") and name.endswith(SUFFIX):
            return getattr(self, name.removesuffix(SUFFIX))
        raise AttributeError(name)
