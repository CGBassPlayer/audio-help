"""Versions pinned in two files that must change together."""

import re

from site_data import ROOT


def _versions(file, pattern):
    found = set(re.findall(pattern, (ROOT / file).read_text()))
    assert found, f"no version found in {file}"
    return found


def test_hugo_versions_match():
    compose = _versions("compose.yaml", r"gohugoio/hugo:v([\d.]+)")
    assert compose == _versions(".github/workflows/deploy.yml", r"HUGO_VERSION: *([\d.]+)")


def test_playwright_versions_match():
    compose = _versions("compose.yaml", r"playwright/python:v([\d.]+)")
    assert compose == _versions("pyproject.toml", r'"playwright==([\d.]+)"')
