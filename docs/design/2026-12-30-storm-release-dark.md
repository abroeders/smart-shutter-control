# Storm release in the dark

- Issue: #137
- Status: **approved** (2026-12-30)
- Date: 2026-12-30

## 1. Purpose

After a storm the covers return to their wanted position, at night that means they close again. By day a short
calm time is fine; at night the noise of a blind going down and up again is worse than waiting longer (#131).

## 2. What the user sees

Three optional settings on the *Storm and frost* page of the base controller, empty by default:

| Setting | Meaning |
|---|---|
| In the dark: storm ends after | calm time while the sun is below the horizon; empty: as *Storm ends after* |
| In the dark: calm below (wind) | wind speed that must not be reached while waiting in the dark; empty: the storm limit |
| In the dark: calm below (gusts) | the same for gusts |

The dark limits never start a storm; they only keep a running one from ending. A dark limit above the storm
limit has no effect.

## 3. Rules

`StormDetector.update(wind, gust, now, dark)`:

1. A value at or above a storm limit starts or continues the storm (`last_exceed`), as before.
2. While a storm runs, a value at or above a dark limit is remembered (`last_unrest`), by day too, so that
   nightfall during the calm time needs no special case.
3. By day the storm ends `release` after `last_exceed`. In the dark it ends `dark_release` after the later of
   `last_exceed` and `last_unrest`.

Dark is a sun elevation below 0°. It needs no sensor and is the same for all shutters. The attribute `until` of
the storm sensor follows the rule that applies at that moment.

## 4. Also in this change

- The subentry label covers venetian blinds in all languages (it said roller shutter).
- The cover of a venetian blind is named after its type (translation key `blind`; unique id and entity id stay).
  The card accepts both keys.
- A blind card in the README and on the documentation home page.
- A storm notification example in the FAQ (built-in notifications stay out of scope).

## 5. The texts of a blind

Home Assistant translates a flow by step, abort reason and progress action. The mixin `BlindSteps` adds the suffix
`_blind` to those ids for a venetian blind, and `async_step_<step>_blind` runs `async_step_<step>`. The blind's
texts live in the translation files; a test checks that every language has them. The first page of adding, the
subentry label and the buttons are shared by both types and name both. Entity names of the base controller stay,
so new installations get the same entity ids.
