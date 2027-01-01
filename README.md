# Smart Shutter Control

[![Marketplace: default](https://img.shields.io/badge/Marketplace-default-41BDF5.svg)](docs/installation.md)
[![Release](https://img.shields.io/github/v/release/abroeders/smart-shutter-control)](https://github.com/abroeders/smart-shutter-control/releases)
[![Buy me a coffee](https://img.shields.io/badge/Buy%20me%20a%20coffee-ffdd00?logo=buymeacoffee&logoColor=black)](https://www.buymeacoffee.com/abroeders)

A Home Assistant integration (HACS) that controls roller shutters: on a schedule per shutter, against the
heat when the sun really shines on a window, safely in a storm, and without fighting you when you move a
shutter by hand.

![One shutter in the card](https://raw.githubusercontent.com/abroeders/smart-shutter-control/main/docs/images/card-light.png)

## Features

- **Venetian blinds (experimental):** choose the type per shutter; the slats open again after heat or glare
  protection, in a storm a blind goes fully up, and the card shows its slats open or closed. Support is new and not
  yet tried on many blinds; it will be integrated further, and
  [feedback](https://github.com/abroeders/smart-shutter-control/issues) is welcome.

  | Slats open | Slats closed |
  |---|---|
  | ![Card of a venetian blind with the slats open](https://raw.githubusercontent.com/abroeders/smart-shutter-control/main/docs/images/card-blind-open.png) | ![Card of a venetian blind with the slats closed](https://raw.githubusercontent.com/abroeders/smart-shutter-control/main/docs/images/card-blind-closed.png) |

- **Base controller with one device per shutter:** shared settings (sun source: PV power or light sensors, wind, holidays,
  the base schedule) and per shutter its window direction, maximum position and any overrides.
- **Schedules:** slit, open, dusk and night per shutter, with weekend and holiday times (from a calendar,
  with holidays you can switch off), sunset-relative evenings and sleep-in.
- **Heat protection:** the sun's position against the window direction, with PV power or light sensors
  (lux) as a measure of clouds (learned clear-sky reference), and delays so passing clouds do not move the
  shutters.
- **Glare protection:** bright sun on the window lowers the shutter to its own position, whatever the
  temperature, also in winter.
- **Calibrated positions:** an assistant measures each shutter, or you edit the measured points in a table,
  so 50 % is half way down the window from either direction; fully open and closed use the module's own
  ends.
- **Manual operation is respected:** a manual move pauses automatic control until the next phase (or for a
  while); it resumes with a button, or when you move the shutter to where automatic control wants it.
- **Safety:** in a storm only fully open or fully closed; no moves during frost; optional temperature limits.
- **Winter mode:** closed all day in severe cold, and a closed shutter stays closed in the evening.
- **Lovelace card:** drag the grip to a position, up/stop/down, the reason and the next actions; or all
  shutters at a glance.
- **Documentation in eleven languages:** the languages of the integration, on the
  [documentation site](https://abroeders.github.io/smart-shutter-control/), in your browser's language.
- **Eleven languages:** English, Nederlands, Deutsch, Français, Español, Português, Italiano, 简体中文 (Simplified Chinese), 한국어 (Korean), 日本語 (Japanese) and ไทย (Thai). Corrections by native speakers are welcome: open an issue or a pull request.

| Dragging to a position | Dark theme |
|---|---|
| ![Dragging](https://raw.githubusercontent.com/abroeders/smart-shutter-control/main/docs/images/card-drag.png) | ![Dark](https://raw.githubusercontent.com/abroeders/smart-shutter-control/main/docs/images/card-dark.png) |

All shutters of a base controller:

![All shutters](https://raw.githubusercontent.com/abroeders/smart-shutter-control/main/docs/images/card-overview.png)

## Installation

*Settings → Marketplace* → search for **Smart Shutter Control** → **Install** → restart (Home Assistant
2026.11 and later; before that: HACS → search → *Download*). Then
*Settings → Devices & services → Add integration → Smart Shutter Control*, and *Add shutter or blind* for each
shutter. Details: [Installation](docs/installation.md).

## Documentation

Read it on the documentation site: **<https://abroeders.github.io/smart-shutter-control/>**, or in
[`docs/`](docs/).

The documentation is available in [English](https://abroeders.github.io/smart-shutter-control/?lang=en), [Nederlands](https://abroeders.github.io/smart-shutter-control/nl/), [Deutsch](https://abroeders.github.io/smart-shutter-control/de/), [Français](https://abroeders.github.io/smart-shutter-control/fr/),
[Español](https://abroeders.github.io/smart-shutter-control/es/), [Português](https://abroeders.github.io/smart-shutter-control/pt/), [Italiano](https://abroeders.github.io/smart-shutter-control/it/),
[简体中文](https://abroeders.github.io/smart-shutter-control/zh/), [한국어](https://abroeders.github.io/smart-shutter-control/ko/), [日本語](https://abroeders.github.io/smart-shutter-control/ja/) and [ไทย](https://abroeders.github.io/smart-shutter-control/th/);
the site follows your browser's language.

| | |
|---|---|
| [Installation](docs/installation.md) | requirements, HACS, adding shutters |
| [Configuration](docs/configuration.md) | every setting with its default and effect |
| [Calibration](docs/calibration.md) | making 50 % mean half way |
| [Entities](docs/entities.md) | what each entity shows or does |
| [How it works](docs/how-it-works.md) | rules and priorities, sun, clouds, manual operation, storm, frost, winter |
| [The card](docs/card.md) | the Lovelace card |
| [FAQ and troubleshooting](docs/faq.md) | common questions and problems |
| [Architecture](docs/architecture.md) | code structure with UML, for developers |

## Development

- Logic in `custom_components/smart_shutter_control/core/` (no Home Assistant imports): `pytest tests`.
- All tests, the Home Assistant ones included, with `pytest-homeassistant-custom-component` installed:
  `pytest`; with coverage (minimum in `pyproject.toml`): `pytest --cov`.
- Code style: `ruff check .` and `ruff format .`.
- Types: `mypy` (configured in `pyproject.toml`; CI runs it against the minimum Home Assistant version).
- Designs: [`docs/design/`](docs/design/), architecture and UML: [`docs/architecture.md`](docs/architecture.md).
- Icons: edit `brand/*.svg`, then `python scripts/render_icons.py`.
- Card: in `frontend/`, `npm ci`, `npm test`, `npm run build` (the bundle in
  `custom_components/smart_shutter_control/frontend/` is committed); screenshots with
  `python scripts/screenshot_card.py`.
- Releases: push a version tag (`YEAR.MONTH.N`) on `main`. The *Release* workflow publishes the GitHub
  release only when that commit passes the HACS and hassfest validation and the versions in `manifest.json`,
  `frontend/package.json` and the changelog match the tag. Run it by hand to validate without releasing.

## Support

Smart Shutter Control is free and built in spare time. If it keeps your house cool in summer and warm in
winter, please consider buying me a coffee: your support lets me keep developing the integration, add new
features and keep up with every Home Assistant release. Thank you!

<a href="https://www.buymeacoffee.com/abroeders"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="Buy me a coffee" height="50"></a>

## License

[Apache-2.0](LICENSE)
