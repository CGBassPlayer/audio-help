"""Expected site structure, read from content/ so new guides are covered automatically."""

import re
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"


@dataclass(frozen=True)
class Section:
    slug: str
    menu_title: str


@dataclass(frozen=True)
class Guide:
    section: str
    slug: str
    title: str

    @property
    def url(self) -> str:
        return f"/{self.section}/{self.slug}/"


def _front_matter(path: Path) -> dict[str, str]:
    block = path.read_text().split("---")[1]
    return {k: v.strip().strip("\"'") for k, v in re.findall(r"^(\w+):(.*)$", block, re.M)}


SECTIONS = [
    Section(index.parent.name, meta.get("menuTitle") or meta["title"])
    for index in sorted(CONTENT.glob("*/_index.md"))
    for meta in [_front_matter(index)]
]

# Sections that are not a console have no photo or manuals.
CONSOLES = [s for s in SECTIONS if s.slug != "basics"]

_ALL = [
    (Guide(path.parent.name, path.stem, meta["title"]), meta.get("draft") == "true")
    for path in sorted(CONTENT.glob("*/*.md"))
    if path.name not in {"_index.md", "controls.md"}
    for meta in [_front_matter(path)]
]
GUIDES = [guide for guide, draft in _ALL if not draft]
DRAFTS = [guide for guide, draft in _ALL if draft]
CONTROLS = [f"/{path.parent.name}/controls/" for path in sorted(CONTENT.glob("*/controls.md"))]

PAGES = [
    "/",
    *(f"/{p.stem}/" for p in sorted(CONTENT.glob("*.md")) if p.name != "_index.md"),
    *(f"/{s.slug}/" for s in SECTIONS),
    *(g.url for g in GUIDES),
    *CONTROLS,
]

# Page background per theme, as the browser reports it.
LIGHT, DARK = "rgb(244, 242, 236)", "rgb(20, 23, 27)"
