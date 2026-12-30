# Slat opening of venetian blinds per situation

- Issue: #135
- Status: **built** (2026-12-30)
- Date: 2026-12-30
- Builds on [venetian blinds](2026-12-29-venetian-blinds.md)

## 1. Purpose

Today a blind has one slat opening, used only after heat or glare protection. Each situation gets its own, so
that for example the slats are a little open on a dark morning: daylight gets in, but nobody can look straight
into a lit room.

## 2. What the user sees

One value per situation: sun protection on the settings page of a blind, the others on a further page that
follows it (so their unit matches the chosen *Slat control*; each way of control keeps its own values). The unit follows *Slat control*: seconds (*Short move
up*, 0–10) or percent (*Tilt position*, 0–100). 0 means closed: no slat step.

| Situation | When | Default (short / tilt) |
|---|---|---|
| Sun protection (existing setting) | heat or glare protection, and *Close above* | 2.5 s / 50 % |
| Dark morning | the morning opening is waiting for the light level | 0 |
| Open | the day phase | 0 |
| Dusk | the dusk phase | 0 |
| Night | the night phase, night closing in winter, *Close below* | 0 |

*Dark morning* uses the **daylight gate** (#121): it applies from the morning time until the outdoor light
level reaches *Morning light level* (or the latest opening time). The blind stays down and only the slats open;
when the gate releases, the blind opens as usual. Without the gate or a light sensor the setting does nothing,
and the form says so. No new threshold or sensor.

Manual operation, lock, storm, frost and contact limits never give a slat step.

## 3. Behaviour

- The situation follows from the decision's reason and, for the schedule, the phase and the gate state.
- A step is due when the blind has arrived and the wanted opening differs from the one it has.
- **Tilt position:** the tilt is set, after a move up or down.
- **Short move up:**
  - after a move down: open for the set seconds, as now;
  - after a move up the slats are already open from the movement: no step;
  - same position, other opening (night to dark morning): if the new opening is larger, move up for the
    difference; if smaller, send the position again (which closes the slats) and then do the step.
- With all new values at 0 the behaviour is that of today.

## 4. Structure

- `core/slats.py`: `SlatSettings` holds an opening per `SlatSituation`; a pure `situation(reason, phase,
  waiting)` and a `step(...)` that returns what to do. `SlatState` remembers the opening it set.
- `GatedSchedule` tells whether the morning transition is waiting.
- `ShutterController` orders the step from these; the adapter does not change.
- `subentry_flow`: a `slat_openings` page with four fields for blinds; translations in all languages of the integration.

- After a manual pause that ends because the blind stands where it is wanted, there is no step until a
  situation wants another opening.

## 5. Tests

core: situation per reason and phase; step for larger, smaller and equal openings, up and down, both modes.
Controller: dark morning opens the slats and the release opens the blind; no manual pause; defaults unchanged.

## 6. Documentation

Configuration (table and a worked example of a dark morning), how it works, FAQ, architecture diagrams, a new
screenshot of the blind's settings page.

## 7. Out of scope

Slat angle following the sun; steps after manual operation; roller shutters.
