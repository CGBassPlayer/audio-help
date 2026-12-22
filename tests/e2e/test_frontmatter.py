import re
from datetime import date

import pytest
from site_data import ROOT

COMPLEXITY = {"beginner", "intermediate", "advanced"}
TAGS = {"input", "output", "routing", "monitors", "groups", "recording", "customization", "setup"}
GUIDES = sorted(p for p in (ROOT / "content").glob("*/*.md") if p.name not in {"_index.md", "controls.md"})


def _field(front, name):
    found = re.search(rf"^{name}: *(.+)$", front, re.M)
    assert found, f"missing `{name}`"
    return found[1]


def _list(front, name):
    value = _field(front, name)
    assert value.startswith("[") and value.endswith("]"), f"`{name}` must be a one-line [list]"
    return [v.strip().strip('"') for v in value[1:-1].split(",") if v.strip()]


@pytest.mark.parametrize("path", GUIDES, ids=lambda p: f"{p.parent.name}/{p.stem}")
def test_guide_frontmatter(path):
    front = path.read_text().split("---\n")[1]
    assert _field(front, "complexity") in COMPLEXITY
    tags = _list(front, "tags")
    assert 1 <= len(tags) <= 4 and set(tags) <= TAGS, tags
    assert _list(front, "keywords")
    if re.search(r"^validat", front, re.M):
        # Unquoted, YAML would read 4.10 as 4.1.
        assert re.fullmatch(r'"\d+(\.\d+)+"', _field(front, "validated_against"))
        date.fromisoformat(_field(front, "validation_date"))
