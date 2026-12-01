import pytest
from playwright.sync_api import expect


@pytest.mark.parametrize("rel,url", [("icon", "/favicon.svg"), ("apple-touch-icon", "/apple-touch-icon.png")])
def test_icon_is_linked_and_loads(page, rel, url):
    page.goto("/")
    expect(page.locator(f'link[rel="{rel}"]')).to_have_attribute("href", url)
    assert page.request.get(url).status == 200
    # A broken SVG or PNG still returns 200.
    assert page.evaluate("u => new Promise(done => { const i = new Image(); i.onload = () => done(true); i.onerror = () => done(false); i.src = u })", url)


def test_home_header_shows_the_mark(page):
    page.goto("/")
    expect(page.locator("header svg[data-logo]")).to_be_visible()
