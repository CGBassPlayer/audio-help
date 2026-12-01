import pytest
from playwright.sync_api import expect
from site_data import DARK, LIGHT


@pytest.mark.parametrize("scheme,bg", [("light", LIGHT), ("dark", DARK)])
def test_follows_phone_setting(page, scheme, bg):
    page.emulate_media(color_scheme=scheme)
    page.goto("/")
    expect(page.locator("body")).to_have_css("background-color", bg)


def test_follows_live_change(page):
    page.emulate_media(color_scheme="light")
    page.goto("/")
    page.emulate_media(color_scheme="dark")
    expect(page.locator("body")).to_have_css("background-color", DARK)


def test_barlow_loads(page):
    page.goto("/")
    for weight in (400, 600, 700):
        loaded = page.evaluate("w => document.fonts.load(`${w} 17px Barlow`).then(f => f.map(x => x.status))", weight)
        assert loaded and set(loaded) == {"loaded"}, weight
