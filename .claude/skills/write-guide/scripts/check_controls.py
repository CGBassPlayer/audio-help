"""Report broken and missing control tooltip links in guides. Report only; never edits files.

Usage: python3 -I check_controls.py [guide.md ...]   (default: every guide under content/)
       python3 -I check_controls.py --list m32       (print every id and name for a console)
Exit 1 if any link points at an unknown control id. Unlinked candidates (backticked names and "encoder N") are advisory: read the step and decide,
because a name can mean a physical control or an on-screen tab. Unbackticked prose is not scanned, so also use --list.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
LINK = re.compile(r"\[([^\]]*)\]\(/(\w+)/controls/#([\w-]+)\)")
ANY_LINK = re.compile(r"\[[^\]]*\]\([^)]*\)")
ORDINALS = {"first": 1, "second": 2, "third": 3, "fourth": 4, "fifth": 5, "sixth": 6}
SUFFIX = re.compile(r"\s+(screen key|screen button|button|key|knob)s?$")


def load_controls(console):
    path = ROOT / "data" / console / "controls.yaml"
    if not path.exists():
        return None
    controls = {}
    for cid, name in re.findall(r"^\s+- id: (\S+)\n\s+name: (.+)$", path.read_text(), re.M):
        controls[cid] = name.strip("'\"")
    return controls


def norm(text):
    return SUFFIX.sub("", text.strip().lower())


def check(text, controls):
    """Return (bad_ids, candidates); candidates are (line_no, text, [control ids])."""
    lines = text.splitlines()
    body_from = 0
    if lines and lines[0] == "---":
        body_from = lines.index("---", 1) + 1
    bad = [(n, m[3]) for n, line in enumerate(lines, 1) for m in LINK.finditer(line) if m[3] not in controls]
    by_name = {}
    for cid, name in controls.items():
        by_name.setdefault(norm(name), []).append(cid)
        by_name.setdefault(cid.replace("-", " "), []).append(cid)
    found = []
    for n, line in enumerate(lines[body_from:], body_from + 1):
        if line.startswith("#"):
            continue
        plain = ANY_LINK.sub(lambda m: " " * len(m[0]), line)
        for m in re.finditer(r"`([^`]+)`", plain):
            ids = by_name.get(norm(m[1]))
            if ids:
                found.append((n, m[0], sorted(set(ids))))
        for m in re.finditer(r"\bencoders? (\d)\b|\b(first|second|third|fourth|fifth|sixth) encoder\b", plain, re.I):
            num = m[1] or ORDINALS[m[2].lower()]
            if f"encoder-{num}" in controls:
                found.append((n, m[0], [f"encoder-{num}"]))
    return bad, found


def main(argv):
    if argv[:1] == ["--list"]:
        for cid, name in (load_controls(argv[1]) or {}).items():
            print(f"{cid}\t{name}")
        return 0
    paths = [Path(a) for a in argv] or sorted(
        p for p in (ROOT / "content").glob("*/*.md") if p.name not in {"_index.md", "controls.md"}
    )
    failed = False
    for path in paths:
        console = path.resolve().parent.name
        controls = load_controls(console)
        if controls is None:
            print(f"{path}: no data/{console}/controls.yaml, nothing to link to (skipped)")
            continue
        bad, found = check(path.read_text(), controls)
        for n, cid in bad:
            failed = True
            print(f"{path}:{n}: BAD control id #{cid}")
        for n, text, ids in found:
            links = " or ".join(f"/{console}/controls/#{i} ({controls[i]})" for i in ids)
            print(f"{path}:{n}: unlinked {text} -> {links}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
