import pytest
from playwright.sync_api import expect
from site_data import PAGES


@pytest.mark.parametrize("path", PAGES)
def test_page_is_healthy(page, base_url, path):
    errors, bad = [], []
    page.on("console", lambda m: m.type == "error" and errors.append(m.text))
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("requestfailed", lambda r: bad.append(r.url))
    page.on("response", lambda r: r.status >= 400 and bad.append(r.url))
    page.on("request", lambda r: r.url.startswith((base_url, "data:")) or bad.append(r.url))
    response = page.goto(path, wait_until="networkidle")
    assert response.status == 200
    expect(page.locator("h1")).to_have_count(1)
    assert errors == [] and bad == []


def test_unknown_url_shows_404(page):
    assert page.goto("/nope/").status == 404
    expect(page.get_by_role("heading", level=1)).to_have_text("Page not found")
