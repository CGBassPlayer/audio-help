"""Turns pytest's JUnit XML files into Markdown for the GitHub job summary.

Usage: python3 junit_summary.py test-results/chromium.xml test-results/webkit.xml
"""

import html
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path


def summarize(paths: list[Path]) -> str:
    totals = ["## End-to-end test report", "", "| Browser | Passed | Failed | Skipped | Time |", "|---|---|---|---|---|"]
    files, failures = [], []
    for path in paths:
        browser = path.stem
        if not path.is_file():
            totals.append(f"| ❌ {browser} | no results | | | |")
            continue
        root = ET.parse(path).getroot()
        counts, by_file, seconds = Counter(), {}, 0.0
        for suite in root.iter("testsuite"):
            seconds += float(suite.get("time", 0))
        for case in root.iter("testcase"):
            module = case.get("classname", "").rsplit(".", 1)[-1]
            problem = case.find("failure") if case.find("failure") is not None else case.find("error")
            outcome = "failed" if problem is not None else "skipped" if case.find("skipped") is not None else "passed"
            counts[outcome] += 1
            by_file.setdefault(module, Counter())[outcome] += 1
            if problem is not None:
                message = html.escape(problem.get("message", "")[:1500])
                failures += ["<details>", f"<summary>{browser}: {html.escape(f'{module}::{case.get('name')}')}</summary>", "", f"<pre>{message}</pre>", "</details>", ""]
        mark = "❌" if counts["failed"] or not counts else "✅"
        totals.append(f"| {mark} {browser} | {counts['passed']} | {counts['failed']} | {counts['skipped']} | {seconds:.1f}s |")
        files += ["<details>", f"<summary>{browser}: results by test file</summary>", "", "| File | Passed | Failed | Skipped |", "|---|---|---|---|"]
        files += [f"| {name} | {c['passed']} | {c['failed']} | {c['skipped']} |" for name, c in sorted(by_file.items())]
        files += ["", "</details>", ""]
    if failures:
        failures = ["### Failures", "", *failures]
    return "\n".join([*totals, "", *failures, *files])


if __name__ == "__main__":
    print(summarize([Path(arg) for arg in sys.argv[1:]]))
