import re
from urllib.parse import parse_qs, urlsplit

import pytest
from playwright.sync_api import expect
from site_data import GUIDES, SECTIONS


@pytest.mark.parametrize("guide", GUIDES, ids=lambda g: g.url)
def test_report_link_prefills_an_issue(page, guide):
    page.goto(guide.url)
    href = page.get_by_role("main").get_by_role("link", name="Something wrong with this guide?").get_attribute("href")
    url = urlsplit(href)
    assert f"{url.scheme}://{url.netloc}{url.path}" == "https://github.com/CGBassPlayer/audio-help/issues/new"
    assert re.fullmatch(r"[\w.%+&=~-]+", url.query)
    query = parse_qs(url.query, strict_parsing=True)
    console = next(s.menu_title for s in SECTIONS if s.slug == guide.section)
    assert query["title"] == [f"{console}: {guide.title}"]
    [body] = query["body"]
    assert guide.title in body and f"https://audiohelp.me{guide.url}\n" in body
    assert "What was wrong?" in body and "model and firmware" in body


@pytest.mark.parametrize("path", ["/", "/about/", "/m32/", "/m32/controls/"])
def test_only_guides_have_the_guide_footer(page, path):
    page.goto(path)
    expect(page.get_by_role("link", name="Something wrong with this guide?")).to_have_count(0)
