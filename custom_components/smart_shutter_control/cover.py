"""The shutter with its calibrated position; commands go to the physical cover."""

from __future__ import annotations

from typing import Any

from homeassistant.components.cover import ATTR_POSITION, CoverDeviceClass, CoverEntity, CoverEntityFeature
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback

from .controller import ShutterController
from .coordinator import BaseCoordinator
from .entity import ShutterEntity, add_per_shutter

FEATURES = (
    CoverEntityFeature.OPEN
    | CoverEntityFeature.CLOSE
    | CoverEntityFeature.STOP
    | CoverEntityFeature.SET_POSITION
)


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddConfigEntryEntitiesCallback
) -> None:
    add_per_shutter(entry.runtime_data, async_add_entities, lambda c, s: [ShutterCover(c, s)])


class ShutterCover(ShutterEntity, CoverEntity):
    def __init__(self, coordinator: BaseCoordinator, controller: ShutterController) -> None:
        super().__init__(coordinator, controller, "shutter")
        if controller.settings.blind:  # named after its type (#137); the unique id stays
            self._attr_translation_key = "blind"
            if name := coordinator.entity_names.get("blind"):
                self._attr_name = name

    @property
    def device_class(self) -> CoverDeviceClass:
        return CoverDeviceClass.BLIND if self.controller.settings.blind else CoverDeviceClass.SHUTTER

    @property
    def current_cover_tilt_position(self) -> int | None:
        return self.controller.adapter.tilt_position() if self.controller.settings.blind else None

    @property
    def supported_features(self) -> CoverEntityFeature:
        physical = CoverEntityFeature(self.controller.adapter.supported_features())
        return FEATURES & (
            physical | CoverEntityFeature.OPEN | CoverEntityFeature.CLOSE | CoverEntityFeature.SET_POSITION
        )

    @property
    def available(self) -> bool:
        return self.controller.position() is not None

    @property
    def current_cover_position(self) -> int | None:
        return self.controller.position()

    @property
    def is_opening(self) -> bool:
        return self.controller.moving() == "opening"

    @property
    def is_closing(self) -> bool:
        return self.controller.moving() == "closing"

    @property
    def is_closed(self) -> bool | None:
        """Closed only when fully down; with open slat gaps (slit) the opening is 0 % but it is not closed."""
        module = self.controller.adapter.module_position()
        return None if module is None else module == 0

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        c = self.controller
        return {
            "physical_cover": c.config.cover,
            "module_position": c.adapter.module_position(),
            "direction": str(c.direction()),
            "calibrated": c.calibration.calibrated,
            "slit": c.calibration.slit(c.direction()),
        }

    async def async_set_cover_position(self, **kwargs: Any) -> None:
        await self.controller.async_manual(kwargs[ATTR_POSITION])

    async def async_open_cover(self, **kwargs: Any) -> None:
        await self.controller.async_manual(100)

    async def async_close_cover(self, **kwargs: Any) -> None:
        await self.controller.async_manual(0)

    async def async_stop_cover(self, **kwargs: Any) -> None:
        await self.controller.async_stop()
