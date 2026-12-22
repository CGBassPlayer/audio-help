"""The write-guide skill's control checker, and every guide's tooltip links."""

import importlib.util

from site_data import ROOT

SCRIPT = ROOT / ".claude/skills/write-guide/scripts/check_controls.py"
spec = importlib.util.spec_from_file_location("check_controls", SCRIPT)
check_controls = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check_controls)

CONTROLS = {"routing": "ROUTING", "encoder-3": "Encoder 3", "pafl": "PAFL key"}


def test_flags_unknown_ids_and_unlinked_names():
    text = (
        "---\ntitle: T\n---\n"
        "1. Press [`ROUTING`](/m32/controls/#routing).\n"
        "2. Press [`PAFL`](/m32/controls/#nope).\n"
        "3. Press `PAFL` and turn the third encoder.\n"
    )
    bad, found = check_controls.check(text, CONTROLS)
    assert bad == [(5, "nope")]
    assert [(n, ids) for n, _, ids in found] == [(6, ["pafl"]), (6, ["encoder-3"])]


def test_every_guide_links_only_known_controls():
    for path in sorted((ROOT / "content").glob("*/*.md")):
        controls = check_controls.load_controls(path.parent.name)
        if controls is not None:
            assert check_controls.check(path.read_text(), controls)[0] == [], path
