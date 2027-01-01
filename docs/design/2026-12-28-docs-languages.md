# Documentation site in all languages

- Issue: #128
- Status: **approved** (2026-12-28)
- Date: 2026-12-28

## 1. Purpose

The integration speaks eleven languages, the documentation only English. The site gets the same languages,
picks one for the reader, and the documentation links of the configuration pages open the matching page.

## 2. What the user sees

- A language switcher in the top bar; it keeps the current page.
- On a first visit the site follows the browser language.
- The README, and so the Marketplace page, names the published languages with a link to each. The page in the
  Marketplace shows it from the next release on.
- A documentation link in a configuration page opens the language of that page.

## 3. Behaviour

### Sources

- `mkdocs-static-i18n` (pinned in `requirements-docs.txt`), `docs_structure: suffix`, `fallback_to_default: true`:
  `configuration.md` is English, `configuration.nl.md` Dutch. A page without a translation shows the English text.
- Navigation titles are translated per language (`nav_translations`).
- Site codes are those of the integration, except `zh-Hans`, which is `zh` on the site (the theme has no
  `zh-Hans`).
- Only published languages are listed in `mkdocs.yml`: first `en` and `nl`, then `de`, `fr` and `es`, then `pt`, `it`, `zh`, `ko`, `ja` and `th`: all eleven. A language is published when all its pages
  are translated.
- Translated: the home page and the user pages. `architecture.md`, the designs and the changelog stay English.
- Screenshots stay English.

### Anchors

- English headings stay as they are; their generated anchor is the fixed id.
- Translated headings carry the English anchor: `### Daglichtgrens {#daylight-gate}`.
- Limitation: GitHub shows `{#…}` as text in the translated files. The English files are unaffected.

### Browser language

`docs/javascripts/language.js` (`extra_javascript`), only on pages without a language prefix:

1. `?lang=<code>` in the URL wins and is kept for the browser tab (`sessionStorage`), so following pages do not
   redirect.
2. Else the language last chosen in the switcher (`localStorage`).
3. Else the first match in `navigator.languages`: the full tag, then the primary language (`nl-BE` → `nl`,
   `zh-CN`, `zh-SG`, `zh-Hans` → `zh`; `zh-TW`, `zh-HK`, `zh-Hant` → no match).
4. No match: English.

A redirect uses `location.replace` (the back button keeps working) and keeps page, query and anchor. A URL with a
language prefix is never redirected. Only published languages are candidates.

### Links from Home Assistant

A flow only knows the server's language (`hass.config.language`), not the language of the user's profile, while
Home Assistant picks the translation file by the profile. So the translation file decides:

- The descriptions use `{docs_site}`, `{docs_page}` and `{docs_anchor}` instead of `{docs_url}`.
- `en.json`: `({docs_site}{docs_page}?lang=en#{docs_anchor})`.
- A published language: `({docs_site}nl/{docs_page}#{docs_anchor})`.
- A language without a site yet: `({docs_site}{docs_page}#{docs_anchor})`, so the browser decides.

This replaces "from the Home Assistant language" in the issue. To verify while building: hassfest accepts links
built from placeholders in translations.

### Keeping translations up to date

- Every translated page starts with `<!-- source: <hash> -->`, the hash of the English page it was made from
  (invisible on the site and on GitHub).
- `scripts/docs_translations.py` lists the pages whose hash differs, and updates the hash after a translation.
  CI runs it and warns; it does not fail.
- A change to the English documentation updates `nl` in the same change.

## 4. Structure

```mermaid
flowchart LR
    en["docs/page.md"] --> i18n[mkdocs-static-i18n]
    tr["docs/page.nl.md"] --> i18n
    i18n --> site["/page/ and /nl/page/"]
    js[language.js] --> site
    flow["translation file + placeholders"] --> site
```

## 5. Tests

- `mkdocs build --strict` with all published languages.
- `tests/test_docs_links.py`: every page and anchor in every published language; every translation file links
  to its own language.
- `language.js`: the choice of language is a pure function, tested for the order and the tag mapping.
- Per new language: search and the Mermaid diagrams checked by hand (for `zh`, `ja`, `th` search is the risk).

## 6. Documentation

`README.md` (published languages), `docs/architecture.md` (site build and language choice), changelog.

## 7. Out of scope

- Translating the changelog, the designs and `architecture.md`.
- Translated screenshots.
- Versioned documentation.

## 8. Risk

- The move to Zensical (#79) has to support this setup; that has not been checked.

## 9. Trial (2026-12-28)

`mkdocs-static-i18n` 1.3.1 on a copy of `docs/` with all eleven languages and one short Dutch page: the strict
build passes, untranslated pages show English, the switcher keeps the page, anchors with `{#…}` work.
`zh-Hans` as site code fails on the theme. Not tried: the script, search quality, translated navigation.
