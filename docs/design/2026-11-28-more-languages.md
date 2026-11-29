# More languages

- Issue: #119
- Status: **approved** (2026-11-28)
- Date: 2026-11-28

## 1. Purpose

The integration and the card speak English and Dutch. Users of other languages see English entity names,
settings screens and card texts. This change adds nine languages: German (`de`), French (`fr`), Spanish
(`es`), Portuguese (`pt`), Italian (`it`), Simplified Chinese (`zh-Hans`), Korean (`ko`), Japanese (`ja`) and
Thai (`th`).

## 2. What the user sees

- Settings screens, entity names, state values and repairs in the user's profile language when it is one of
  the eleven languages (Home Assistant picks `translations/<lang>.json` itself).
- *Configure → Language* offers *System language* plus eleven languages, each shown in its own name
  (`Deutsch`, `Français`, `Español`, `Português`, `Italiano`, `简体中文`, `한국어`, `日本語`, `ไทย`).
- The card's editor offers the same languages; the card follows the card setting, then the integration
  setting, then the profile language.
- Region variants map to the language set that exists: `pt-BR` → `pt`, `zh`, `zh-Hant`, `zh-CN`, `zh-TW` →
  `zh-Hans`, `de-CH` → `de`, and so on. Anything else falls back to English.

## 3. Design

### Integration (`custom_components/smart_shutter_control/`)

| Where | Change |
|---|---|
| `translations/<lang>.json` | one file per new language, the same keys and placeholders as `en.json` |
| `const.py` `LANGUAGES` | `system`, `en`, `nl` and the nine new codes, lowercase (hassfest allows only `[a-z0-9-_]` in option keys: `zh-hans`); the coordinator maps the setting to its text set with `language_key` (`zh-hans` → `zh-Hans`) |
| `strings.json`, `translations/*.json` | `selector.language.options` gets the new codes, each in its own name in every file |
| `flow_common.py` `BASE_WORDS` | summary words per language |
| `calibration_flow.py` `TABLE_LABELS` | table labels per language |

`BASE_WORDS` and `TABLE_LABELS` are looked up with a shared helper `language_key(language)` that applies the
same region mapping as the card (`zh*` → `zh-Hans`, otherwise the first two letters), instead of today's
`[:2]`, which would turn `zh-Hans` into `zh`.

`coordinator.entity_names()` already loads `translations/<language>.json`; with the integration setting set
to one of the new codes it works unchanged.

### Card (`frontend/src/`)

- `localize.ts` keeps the lookup (`localizer`, `LANGUAGES`, `languageKey`); the dictionaries move to
  `frontend/src/i18n/<lang>.ts`, one exported `Record<string, string>` per language. English stays the
  reference: missing keys fall back to `EN`, then to the key.
- `languageKey(language)` maps a profile or setting language to one of the eleven keys (section 2).
- `LANGUAGE_NAMES` (code → own name) feeds the editor's select instead of the `nl ? "Nederlands" : "English"`
  expression.
- `formatTime` already passes the language to `Intl.DateTimeFormat`; the mapped key is a valid BCP 47 tag.
- The bundle grows from about 60 kB to about 100 kB minified (30 kB gzipped); the size budget in
  `frontend/build.mjs` goes from 80 kB to 128 kB.

### Tests

- `tests/test_translations.py`: every `translations/*.json` has exactly the keys of `en.json`, the same
  `{placeholders}` per string, and `strings.json` equals `en.json`.
- `frontend/test/localize.test.ts`: every dictionary has the keys and `{placeholders}` of `EN`;
  `languageKey` maps the region variants of section 2.
- `BASE_WORDS` and `TABLE_LABELS` have an entry for every code in `LANGUAGES` except `system`.

### Translation quality

Each language uses one consistent term per concept (roller shutter, slit position, heat protection, storm,
base controller). The README invites native speakers to send corrections.

## 4. Out of scope

- Separate `pt-BR` and `zh-Hant` sets.
- Translating the documentation site.

## 5. Documentation

- README: language list.
- `docs/configuration.md` (Language) and `docs/card.md` (Language): the eleven languages and the region
  mapping.
- `docs/architecture.md`: `i18n/` module and `languageKey` in the card class diagram.
- Screenshot `docs/images/ha-config-language.png` renewed.
