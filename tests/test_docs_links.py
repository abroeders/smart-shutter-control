"""Documentation links of the configuration pages (#121): every step points at an existing heading."""

import json
import re
import unicodedata
from pathlib import Path

import pytest
from docs_links import DOCS_SITE, LINKS, docs_url

ROOT = Path(__file__).resolve().parents[1]
INTEGRATION = ROOT / "custom_components" / "smart_shutter_control"
FLOWS = {"config": ("config",), "options": ("options",), "shutter": ("config_subentries", "shutter")}


def slug(heading: str) -> str:
    """The anchor mkdocs (toc) makes of a heading."""
    text = re.sub(r"[*_`]", "", heading)
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[-\s]+", "-", re.sub(r"[^\w\s-]", "", text).strip().lower())


def anchors(page: str) -> set[str]:
    in_code, found = False, set()
    for line in (ROOT / "docs" / f"{page}.md").read_text().splitlines():
        if line.startswith("```"):
            in_code = not in_code
        elif not in_code and (m := re.match(r"#{1,6}\s+(.*)", line)):
            found.add(slug(m.group(1)))
    return found


def test_site_matches_mkdocs():
    site = re.search(r"^site_url:\s*(\S+)", (ROOT / "mkdocs.yml").read_text(), re.M).group(1)
    assert site.rstrip("/") + "/" == DOCS_SITE


@pytest.mark.parametrize(("flow", "step"), sorted(LINKS))
def test_every_link_points_at_a_heading(flow, step):
    page, anchor = LINKS[(flow, step)]
    assert anchor in anchors(page), f"{page}.md has no heading for #{anchor}"
    assert docs_url(flow, step) == f"{DOCS_SITE}{page}/#{anchor}"


def _steps(language: str) -> dict:
    data = json.loads((INTEGRATION / "translations" / f"{language}.json").read_text())
    return {flow: _walk(data, path) for flow, path in FLOWS.items()}


def _walk(data: dict, path: tuple[str, ...]) -> dict:
    for part in path:
        data = data[part]
    return data["step"]


@pytest.mark.parametrize("language", ["en", "nl"])
def test_every_step_has_a_link_in_its_text_and_in_the_table(language):
    for flow, steps in _steps(language).items():
        for step, texts in steps.items():
            assert "{docs_url}" in texts.get("description", ""), f"{language} {flow}/{step}: no link"
            assert (flow, step) in LINKS, f"{flow}/{step} is not in LINKS"


def test_unknown_step_falls_back_to_the_front_page():
    assert docs_url("shutter", "nonexistent") == DOCS_SITE
