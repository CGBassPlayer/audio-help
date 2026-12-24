import re

import pytest
from playwright.sync_api import expect
from site_data import CONSOLES, CONTROLS, DRAFTS, GUIDES, SECTIONS


@pytest.mark.parametrize("guide", GUIDES, ids=lambda g: g.url)
def test_two_taps_to_guide_and_back(page, guide):
    section = next(s for s in SECTIONS if s.slug == guide.section)
    page.goto("/")
    page.get_by_role("main").get_by_role("link", name=section.menu_title, exact=True).click()
    page.locator("[data-guides]").get_by_role("link", name=guide.title, exact=True).click()
    expect(page).to_have_url(re.compile(re.escape(guide.url) + "$"))
    expect(page.get_by_role("heading", level=1)).to_have_text(guide.title)
    page.get_by_role("navigation", name="Back").get_by_role("link").click()
    expect(page).to_have_url(re.compile(f"/{section.slug}/$"))
    page.go_back()
    expect(page).to_have_url(re.compile(re.escape(guide.url) + "$"))


@pytest.mark.parametrize("section", SECTIONS, ids=lambda s: s.slug)
def test_section_lists_only_its_published_guides(page, section):
    page.goto(f"/{section.slug}/")
    expected = sorted((g for g in GUIDES if g.section == section.slug), key=lambda g: g.title.lower())
    links = page.locator("[data-guides] a")
    assert links.evaluate_all("els => els.map(e => e.getAttribute('href'))") == [g.url for g in expected]
    expect(page.locator("[data-guides] [data-title]")).to_have_text([g.title for g in expected])


@pytest.mark.parametrize("url", CONTROLS)
def test_controls_are_linked_below_the_guides(page, url):
    page.goto(url.removesuffix("controls/"))
    link = page.get_by_role("main").get_by_role("link", name="Find a Control", exact=True)
    expect(link).to_have_count(1)
    assert link.bounding_box()["y"] > page.locator("[data-guides] li").last.bounding_box()["y"]
    link.click()
    expect(page).to_have_url(re.compile(re.escape(url) + "$"))


@pytest.mark.parametrize("section", CONSOLES, ids=lambda s: s.slug)
def test_home_shows_a_photo_beside_each_console(page, section):
    page.goto("/")
    link = page.get_by_role("main").get_by_role("link", name=section.menu_title, exact=True)
    photo = link.locator("img")
    expect(photo).to_have_js_property("complete", True)
    assert photo.evaluate("e => e.naturalWidth") > 0
    card, left, name = link.bounding_box(), photo.bounding_box(), link.locator("span").bounding_box()
    assert left["x"] + left["width"] <= name["x"]
    space_right = card["x"] + card["width"] - name["x"] - name["width"]
    assert left["x"] - card["x"] == pytest.approx(space_right, abs=1)


def test_basics_is_a_plain_link_below_the_consoles(page):
    page.goto("/")
    main = page.get_by_role("main")
    expect(main.locator("ul a")).to_have_count(len(CONSOLES))
    link = main.get_by_role("link", name="Audio Basics", exact=True)
    expect(link.locator("img")).to_have_count(0)
    last = main.locator("ul a").last.bounding_box()
    assert link.bounding_box()["y"] >= last["y"] + last["height"]
    link.click()
    expect(page).to_have_url(re.compile("/basics/$"))
    expect(page.locator("[data-guides] a").first).to_be_visible()
    expect(page.locator("details, main img")).to_have_count(0)


@pytest.mark.parametrize("draft", DRAFTS, ids=lambda g: g.url)
def test_drafts_are_not_published(page, draft):
    assert page.goto(draft.url).status == 404


@pytest.mark.parametrize("section", CONSOLES, ids=lambda s: s.slug)
def test_manual_photos_load_and_fit(page, section):
    page.goto(f"/{section.slug}/")
    images = page.locator("details img")
    expect(images.first).to_be_hidden()
    page.get_by_text("Manuals & console photos").click()
    assert images.count() > 0
    for img in images.all():
        expect(img).to_have_attribute("loading", "lazy")
        img.scroll_into_view_if_needed()
        expect(img).to_have_js_property("complete", True)
        assert img.evaluate("e => e.naturalWidth > 0 && e.getBoundingClientRect().right <= innerWidth")


@pytest.mark.parametrize("scheme", ["light", "dark"])
def test_manuals_dropdown_matches_the_controls_link(page, scheme):
    page.emulate_media(color_scheme=scheme)
    page.goto("/m32/")
    summary = page.locator("summary")
    color = page.get_by_role("link", name="Find a Control").evaluate("e => getComputedStyle(e).color")
    expect(summary).to_have_css("color", color)
    arrow = summary.locator("svg")
    expect(arrow).to_be_visible()
    expect(arrow).to_have_css("rotate", "90deg")
    summary.click()
    expect(arrow).to_have_css("rotate", "-90deg")


def test_footer_and_about(page):
    page.goto("/")
    footer = page.locator("footer")
    expect(footer.get_by_role("link", name="GitHub")).to_have_attribute("href", "https://github.com/CGBassPlayer/audio-help")
    footer.get_by_role("link", name="About").click()
    expect(page).to_have_url(re.compile("/about/$"))
    expect(page.get_by_role("navigation", name="Back").get_by_role("link")).to_have_attribute("href", "/")
