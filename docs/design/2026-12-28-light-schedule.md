# Open and close on daylight (light sensor in the schedule)

- Issue: #121
- Status: **approved** (2026-12-28)
- Date: 2026-12-28

## 1. Purpose

The daily schedule is purely clock- and sun-based: fixed weekday/weekend times, optionally *not before sunrise*,
and a closing time relative to sunset kept between *Close not before* and *Close not after*. Light sensors only
feed the sun factor (heat and glare protection).

On a dark winter morning or a gloomy evening the clock and the sun do not follow how light it really is. The
request: open in the morning only when there is enough light (and not before a given time), and close in the
evening when it gets dark (and not before a given time).

## 2. What the user sees

- Base controller (Schedule step): an optional **daylight gate** that uses the light sensors already configured,
  a **morning lux** (open from this level), an optional **dusk lux** (go to the dusk position at or below this
  level), an **evening lux** (close at or below this level) and a **lux hold time** (minutes the level must
  last, default 10).
- Per shutter profile: the gate can be switched on/off (inherit from the base), the sensor can be replaced by
  another one (as for glare protection, the facade light sensor), each of the three lux values can be
  overridden, and there is one new time, **Open not after**.
- Morning: the shutter opens when the lux level has held for the hold time, **not before** the configured
  open time (weekday/weekend, as now) and **no later than** *Open not after*.
- Evening: the shutter closes when the lux level has dropped to the evening level for the hold time, **not
  before** *Close not before* and **no later than** *Close not after* (both exist already).
- Without a working sensor (unavailable, unknown) the schedule behaves as today; the latest times are the
  fallback. Nothing changes when the gate is off.
- The schedule sensor shows `light_gate` (`off`, `waiting`, `passed`, `fallback`), the current lux and the time
  the gate was passed; the decision reason says *Waiting for daylight* / *Dusk: light level reached*.

Example (morning lux 400, open time 07:00, not after 09:30): at 07:00 it is 150 lx → stays closed; 07:48 the
level has held 10 minutes at 400 lx → opens. On a very dark day it opens at 09:30 anyway.

## 3. Behaviour

`DaySchedule.transitions(day)` stays a pure function of the clock and the sun (it also feeds `next_change`
and the next-changes list). The gate is a separate layer that **delays** a transition; it never advances one.

### Morning

- Gated transition: the first morning transition of the day (the slit when the slit phase is on, otherwise the
  day phase). The later morning transition keeps its own time but never comes before the gated one.
- Release time `r`: the first moment at or after the scheduled time `t` where `lux ≥ morning_lux` has held for
  `hold` minutes; `r` is capped at `open_latest`. Holiday shift (#51) is applied after the cap, as today.
- Without `open_latest` the cap is `t + 3 h`.

### Evening

- Gated transition: night (closing). Scheduled time `c` is the existing result of sunset + offset kept between
  earliest and latest.
- Release time: the first moment at or after `close_earliest` where `lux ≤ evening_lux` has held for `hold`
  minutes, capped at `close_latest`. Without a gate the close stays at `c`.
- Dusk phase (the partly closed position between sunset and closing, `dusk_position`): with a **dusk lux** set
  it is gated like the closing: the first moment at or after its scheduled time where `lux ≤ dusk_lux` has held
  for `hold` minutes, never after the closing release. Without a dusk lux it stays sunset-based as today. It is
  only used when it comes before the closing.
- Without `close_latest` the cap is `c + 2 h`.

### Latch

A gate passes **once per day and direction**. After release, the phase no longer depends on the lux: clouds at
noon do not re-close the shutter, and a restart does not repeat the wait. The released time is stored per day
(Repository `Store`, key `light_gate`) and dropped the next day.

### Interplay

- Rule priority is unchanged: the schedule rule (60) just proposes the previous phase until the gate passes.
  Sleep-in, manual override, storm, frost and winter rules work as before.
- A manual move during the wait is handled by the existing manual-override handling; the gate keeps waiting
  for the next phase change.
- Polar day/night: sunset `None` keeps the existing fallback (latest close time, or 21:00).

## 4. Design

- `core/light_gate.py` (new, pure Python):
  - `LightGate` protocol: `release(phase_time, now, lux) -> GateState`.
  - `DaylightGate` (Strategy): holds `threshold`, `rising`, `hold`, `latest`; keeps the time the condition was
    first met (`since`) and the latch for the day. `NoGate` (Null object) is the default.
  - `GateState` (`waiting`, `passed`, `fallback`) with the release time.
- `core/schedule.py`: add `open_latest` to `DEFAULT_SCHEDULE`; no other change to `DaySchedule`.
- `core/daily.py`: `ScheduleRule` gets a morning and an evening gate; `phase()` returns the previous phase while
  a gate waits. `SleepInRule` uses the same `ScheduleRule.phase()` so both stay consistent.
- `coordinator.py`: build the gates from the options, feed lux from the base sensors (`max` of the light sensors
  through the existing helper), persist the latch. A shutter with its own sensor reads that one
  (`controller.facade_lux`-style lookup) instead.
- Options: base `OPT_LIGHT_GATE`, `OPT_MORNING_LUX`, `OPT_DUSK_LUX`, `OPT_EVENING_LUX`, `OPT_LIGHT_HOLD`; schedule
  overrides `open_latest`, `light_gate` (inherit/on/off), `light_sensor`, `morning_lux`, `dusk_lux`,
  `evening_lux` in `flow_common.py` with en + nl translations.
- Architecture doc: class diagram (`LightGate`, `DaylightGate`, `NoGate`), sequence diagram of the evening
  close, state diagram of the gate (waiting → passed / fallback); pattern list: Strategy, Null object.
- Docs: configuration (new settings), how-it-works (daylight gate), entities (attributes), FAQ, screenshots.

### Intuitive setup and help links

- Every new field gets a short `data_description` (what it does, unit, example value) and sensible defaults
  (morning 400 lx, dusk and evening 200 lx, hold 10 min). The gate is off until switched on.
- **No light sensor, no lux settings.** Home Assistant forms cannot grey out a field, so the fields are left
  out instead: the lux fields (base and per shutter) only appear when a light sensor is available (base sensor,
  or the shutter's own) *and* the gate is on. Without a sensor the step shows a note instead (*Add a light
  sensor in the base settings to use daylight*) with a link to the documentation. At runtime the gate is
  forced off for a shutter without a usable sensor, whatever is stored: defaults are never applied, and the
  schedule behaves as today. Removing the last sensor therefore switches the gate off without losing the
  stored values.
- Help links: Home Assistant forms cannot place an icon next to a single field, so each step gets an
  **ⓘ Documentation** link in its description (and in the `data_description` of the tricky fields), pointing at
  the matching heading on the documentation site. The links are Markdown, so Home Assistant opens them in a
  new browser tab. The link goes to the **published GitHub Pages site**, at the exact heading:
  `https://abroeders.github.io/smart-shutter-control/<page>/#<anchor>` (mkdocs directory URLs, so
  `configuration.md` becomes `configuration/`; anchors are the toc slugs of the headings, e.g.
  `#daylight-gate`). The URL is built from `site_url` (read from `mkdocs.yml`, not hard-coded twice) and a
  per-step map `step -> (page, anchor)` in one place
  (`docs_links.py`, Adapter); the page and anchor are checked by a test against the pages and (slugified) the headings in `docs/*.md`, so a renamed
  heading breaks CI instead of the link. **All existing steps get their link in this feature** (base setup, sources, options pages,
  shutter subentry steps, calibration), not only the new ones.
- Documentation site: new section *Daylight gate* in `configuration.md` and `how-it-works.md`, entity
  attributes in `entities.md`, an FAQ entry, and screenshots of the new fields.

## 5. Tests (`tests/test_light_gate.py`, `tests_ha/test_light_gate.py`)

- Morning waits for lux, releases after the hold time, caps at *Open not after*, never before the open time.
- Evening closes at the lux drop, never before *Close not before*, caps at *Close not after*.
- Latch: no re-close after the release; restore after restart; reset next day.
- No sensor configured → gate forced off, lux fields hidden, stored values kept; sensor unavailable → fallback times; gate off → identical to today (existing schedule tests unchanged).
- Holiday shift after the cap; slit phase on and off; polar day.
- HA: options flow, sensor attributes, translations en/nl; every flow step has a documentation link and every anchor exists (`tests/test_docs_links.py`).

## 6. Decisions

1. One base light sensor; a shutter may pick its own sensor.
2. The dusk phase can optionally be gated by its own dusk lux.
3. One lux set for all shutters; per shutter an override of each value and on/off.

## 7. Out of scope

- Learning the lux levels or a lux curve per season.
- Using lux to open earlier than the scheduled time.
- Re-closing or re-opening during the day on lux (heat and glare protection already cover that).
