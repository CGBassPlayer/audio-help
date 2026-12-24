import pytest
from playwright.sync_api import expect
from test_mobile_a11y import ALERTS, LOW_CONTRAST

GUIDE = "/sq/digital-input-split/"

COLORED = """() => [...document.querySelectorAll('body, body *')].filter(e => e.checkVisibility()).flatMap(e => {
  const s = getComputedStyle(e);
  const ok = s.color === 'rgb(0, 0, 0)' && ['rgb(255, 255, 255)', 'rgba(0, 0, 0, 0)'].includes(s.backgroundColor);
  return ok ? [] : [`${e.tagName} ${s.color} on ${s.backgroundColor}`];
})"""


@pytest.fixture
def printed(page):
    page.add_init_script("localStorage.setItem('theme', 'dark')")
    page.goto(GUIDE)
    expect(page.locator("[data-address]")).to_be_hidden()
    page.locator(".control-key").first.click()
    page.evaluate(ALERTS)
    page.emulate_media(media="print", color_scheme="dark")
    return page


def test_print_is_black_on_white(printed):
    assert printed.evaluate(COLORED) == []
    assert printed.evaluate(LOW_CONTRAST) == []


def test_print_keeps_only_the_guide(printed):
    for selector in ("body > header", "#theme-toggle", "body > footer", ".control-pop", "h2:text-is('Related guides')", "main > ul", "a[href*='issues/new']"):
        assert printed.locator(selector).count() > 0, selector
        for el in printed.locator(selector).all():
            expect(el).to_be_hidden()
    expect(printed.locator("main > p").first).to_have_text("SQ5/SQ6/SQ7")
    expect(printed.locator("main > p").first).to_be_visible()
    expect(printed.locator("h1")).to_be_visible()
    expect(printed.locator("[data-address]")).to_be_visible()
    expect(printed.locator("[data-address]")).to_have_text(f"https://audiohelp.me{GUIDE}")


def test_print_is_readable_and_keeps_steps_whole(printed):
    for step in printed.locator(".prose ol > li").all():
        expect(step).to_have_css("break-inside", "avoid")
        assert step.evaluate("e => parseFloat(getComputedStyle(e).fontSize)") >= 16
    # Control names print as plain words, still separated from the text after them.
    assert "its gain knob adjusts the trim" in printed.locator(".prose").inner_text()


def test_printed_callouts_differ_without_color(printed):
    for kind, width in (("note", 1), ("warning", 3), ("caution", 3)):
        alert = printed.locator(f".alert-{kind}").last
        expect(alert).to_have_css("border-top-width", f"{width}px")
        expect(alert).to_have_css("break-inside", "avoid")
        expect(alert.locator(".alert-title")).to_be_visible()
