import re
from urllib.parse import parse_qs, urlsplit

import pytest
from playwright.sync_api import expect
from site_data import CONTENT, GUIDES, SECTIONS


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
    expect(page.get_by_role("heading", name="Related guides")).to_have_count(0)


def _tags(guide):
    front = (CONTENT / guide.section / f"{guide.slug}.md").read_text().split("---\n")[1]
    found = re.search(r"^tags: *\[(.+)\]$", front, re.M)
    return set(re.split(r", *", found[1])) if found else set()


def _related(page, guide):
    page.goto(guide.url)
    urls = page.locator("h2:text-is('Related guides') + ul a").evaluate_all("els => els.map(e => e.getAttribute('href'))")
    expect(page.get_by_role("heading", name="Related guides", level=2)).to_have_count(1 if urls else 0)
    return [next(g for g in GUIDES if g.url == url) for url in urls]


@pytest.mark.parametrize("guide", GUIDES, ids=lambda g: g.url)
def test_related_guides_share_console_and_tag(page, guide):
    matches = [g for g in GUIDES if g.section == guide.section and g != guide and _tags(g) & _tags(guide)]
    related = _related(page, guide)
    assert len(related) == len(set(related)) == min(3, len(matches))
    assert set(related) <= set(matches)


def test_related_guides_favor_the_first_tag(page):
    talkback = next(g for g in GUIDES if g.url == "/m32/setting-up-talkback/")
    assert all("monitors" in _tags(g) for g in _related(page, talkback))
