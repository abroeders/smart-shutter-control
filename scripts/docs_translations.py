"""Which translated documentation pages are behind their English source (#128).

A translation `docs/page.<locale>.md` starts with `<!-- source: <hash> -->`, the hash of the English page it
was made from. Without arguments: warn about pages that are behind or missing (exit 0). After translating:
`--update page.nl.md ...` records the current English hash.
"""

from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
ENGLISH_ONLY = {"architecture"}
_MARK = re.compile(r"\A<!-- source: (\w+) -->\n")


def digest(page: Path) -> str:
    return hashlib.sha256(page.read_bytes()).hexdigest()[:12]


def locales() -> list[str]:
    found = re.findall(r"- locale: ([\w-]+)", (ROOT / "mkdocs.yml").read_text())
    return [code for code in found if code != "en"]


def behind() -> list[str]:
    pages = sorted(p for p in DOCS.glob("*.md") if "." not in p.stem and p.stem not in ENGLISH_ONLY)
    problems = []
    for locale in locales():
        for page in pages:
            translation = page.with_name(f"{page.stem}.{locale}.md")
            if not translation.exists():
                problems.append(f"{translation.name}: missing")
                continue
            mark = _MARK.match(translation.read_text())
            if not mark or mark.group(1) != digest(page):
                problems.append(f"{translation.name}: behind {page.name}")
    return problems


def update(name: str) -> None:
    translation = DOCS / Path(name).name
    source = DOCS / f"{translation.name.split('.')[0]}.md"
    text = _MARK.sub("", translation.read_text())
    translation.write_text(f"<!-- source: {digest(source)} -->\n{text}")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--update"]:
        for argument in sys.argv[2:]:
            update(argument)
    else:
        for problem in behind():
            print(f"::warning::{problem}")
