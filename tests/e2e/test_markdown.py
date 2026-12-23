import re

import pytest
from playwright.sync_api import expect
from site_data import CONSOLES, CONTENT, CONTROLS, DRAFTS, GUIDES, PAGES, SECTIONS


def md_url(path):
    return "/index.md" if path == "/" else path.rstrip("/") + ".md"


def fetch(page, url):
    response = page.request.get(url)
    assert response.status == 200, url
    return response.text()


@pytest.mark.parametrize("path", PAGES)
def test_every_page_has_markdown_it_advertises(page, path):
    page.goto(path)
    href = page.locator('link[rel="alternate"][type="text/markdown"]').get_attribute("href")
    assert href.endswith(md_url(path))
    expect(page.locator("footer").get_by_role("link", name="Markdown")).to_have_attribute("href", href)
    text = fetch(page, md_url(path))
    assert text.startswith("# ")
    assert "<" not in text.splitlines()[0]


@pytest.mark.parametrize("guide", GUIDES, ids=lambda g: g.url)
def test_guide_markdown_is_the_source_under_its_title(page, guide):
    source = (CONTENT / guide.section / f"{guide.slug}.md").read_text().split("---", 2)[2].strip()
    assert fetch(page, md_url(guide.url)).strip() == f"# {guide.title}\n\n{source}"


@pytest.mark.parametrize("section", SECTIONS, ids=lambda s: s.slug)
def test_section_markdown_links_its_guides(page, section):
    text = fetch(page, f"/{section.slug}.md")
    links = re.findall(rf"\]\((/{section.slug}/[^)]+\.md)\)", text)
    assert sorted(links) == sorted(md_url(url) for url in [*(g.url for g in GUIDES), *CONTROLS] if url.startswith(f"/{section.slug}/"))
    assert ("## Manuals" in text) == (section in CONSOLES)


def test_home_markdown_links_each_section(page):
    text = fetch(page, "/index.md")
    for section in SECTIONS:
        assert f"[{section.menu_title}](/{section.slug}.md)" in text


@pytest.mark.parametrize("draft", DRAFTS, ids=lambda g: g.url)
def test_drafts_have_no_markdown(page, draft):
    assert page.request.get(md_url(draft.url)).status == 404


def test_controls_markdown_lists_the_locations(page):
    assert "### Talk buttons\n\n- X32: " in fetch(page, "/m32/controls.md")
