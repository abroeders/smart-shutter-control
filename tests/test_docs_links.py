"""Documentation links of the configuration pages (#121): every step points at an existing heading."""

import json
import re
import unicodedata
from pathlib import Path

import pytest
from docs_links import DOCS_SITE, LINKS, docs_placeholders

ROOT = Path(__file__).resolve().parents[1]
INTEGRATION = ROOT / "custom_components" / "smart_shutter_control"
FLOWS = {"config": ("config",), "options": ("options",), "shutter": ("config_subentries", "shutter")}


def slug(heading: str) -> str:
    """The anchor mkdocs (toc) makes of a heading."""
    text = re.sub(r"[*_`]", "", heading)
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[-\s]+", "-", re.sub(r"[^\w\s-]", "", text).strip().lower())


def anchors(page: str, language: str = "en") -> set[str]:
    in_code, found = False, set()
    suffix = "" if language == "en" else f".{language}"
    for line in (ROOT / "docs" / f"{page}{suffix}.md").read_text().splitlines():
        if line.startswith("```"):
            in_code = not in_code
        elif not in_code and (m := re.match(r"#{1,6}\s+(.*)", line)):
            explicit = re.search(r"\{#([\w-]+)\}\s*$", m.group(1))
            found.add(explicit.group(1) if explicit else slug(m.group(1)))
    return found


PUBLISHED = re.findall(r"- locale: ([\w-]+)", (ROOT / "mkdocs.yml").read_text())
TRANSLATIONS = sorted(p.stem for p in (INTEGRATION / "translations").glob("*.json"))


def test_site_matches_mkdocs():
    site = re.search(r"^site_url:\s*(\S+)", (ROOT / "mkdocs.yml").read_text(), re.M).group(1)
    assert site.rstrip("/") + "/" == DOCS_SITE


@pytest.mark.parametrize("language", PUBLISHED)
@pytest.mark.parametrize(("flow", "step"), sorted(LINKS))
def test_every_link_points_at_a_heading(flow, step, language):
    page, anchor = LINKS[(flow, step)]
    assert anchor in anchors(page, language), f"{page} ({language}) has no heading for #{anchor}"
    assert docs_placeholders(flow, step) == {
        "docs_site": DOCS_SITE,
        "docs_page": f"{page}/",
        "docs_anchor": anchor,
    }


def _steps(language: str) -> dict:
    data = json.loads((INTEGRATION / "translations" / f"{language}.json").read_text())
    return {flow: _walk(data, path) for flow, path in FLOWS.items()}


def _walk(data: dict, path: tuple[str, ...]) -> dict:
    for part in path:
        data = data[part]
    return data["step"]


SITE_CODES = {"zh-Hans": "zh"}  # where the site's code differs (the theme has no zh-Hans)


def link(language: str) -> str:
    """The link of a translation file: to its own language when published, else the browser decides."""
    if language == "en":
        return "({docs_site}{docs_page}?lang=en#{docs_anchor})"
    site = SITE_CODES.get(language, language)
    prefix = f"{site}/" if site in PUBLISHED else ""
    return f"({{docs_site}}{prefix}{{docs_page}}#{{docs_anchor}})"


@pytest.mark.parametrize("language", TRANSLATIONS)
def test_every_step_has_a_link_in_its_text_and_in_the_table(language):
    for flow, steps in _steps(language).items():
        for step, texts in steps.items():
            assert link(language) in texts.get("description", ""), f"{language} {flow}/{step}: wrong link"
            assert (flow, step.removesuffix("_blind")) in LINKS, f"{flow}/{step} is not in LINKS"


def test_unknown_step_falls_back_to_the_front_page():
    assert docs_placeholders("shutter", "nonexistent") == {
        "docs_site": DOCS_SITE,
        "docs_page": "",
        "docs_anchor": "",
    }
