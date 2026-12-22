import pytest
from playwright.sync_api import expect
from site_data import GUIDES, PAGES, SECTIONS

NO_SCROLL = "() => document.documentElement.scrollWidth <= document.documentElement.clientWidth"

# Worst-case alert the content can use, in the render hook's markup.
ALERTS = """() => {
  const target = document.querySelector('.prose');
  for (const type of ['note', 'tip', 'important', 'warning', 'caution'])
    target.insertAdjacentHTML('beforeend',
      `<aside class="alert alert-${type}"><p class="alert-title">${type}</p><p>Text with <a href="/">a link</a> and <code>HOME</code></p></aside>`);
}"""

# WCAG ratio of every element with its own text against its nearest painted background.
LOW_CONTRAST = """() => {
  const ctx = Object.assign(document.createElement('canvas'), {width: 1, height: 1}).getContext('2d', {willReadFrequently: true});
  const rgba = color => { ctx.clearRect(0, 0, 1, 1); ctx.fillStyle = color; ctx.fillRect(0, 0, 1, 1); return ctx.getImageData(0, 0, 1, 1).data; };
  const lum = ([r, g, b]) => [r, g, b].map(v => v / 255).map(v => v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4)
    .reduce((sum, v, i) => sum + v * [0.2126, 0.7152, 0.0722][i], 0);
  const background = el => {
    for (; el; el = el.parentElement) { const c = rgba(getComputedStyle(el).backgroundColor); if (c[3] === 255) return c; }
    return rgba('white');
  };
  const bad = [];
  for (const el of document.body.querySelectorAll('*')) {
    if (!el.checkVisibility() || el.closest('script, svg')) continue;
    if (![...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) continue;
    const [a, b] = [lum(rgba(getComputedStyle(el).color)), lum(background(el))].sort((x, y) => y - x);
    const ratio = (a + 0.05) / (b + 0.05);
    if (ratio < 4.5) bad.push(`${el.tagName} "${el.textContent.trim().slice(0, 30)}" ${ratio.toFixed(2)}`);
  }
  return bad;
}"""


def open_all(page):
    for summary in page.locator("summary").all():
        summary.click()


@pytest.mark.parametrize("width", [320, 375, 1280])
@pytest.mark.parametrize("path", PAGES)
def test_no_sideways_scroll(page, path, width):
    page.set_viewport_size({"width": width, "height": 800})
    page.goto(path)
    open_all(page)
    assert page.evaluate(NO_SCROLL)


def test_long_key_cap_wraps(page):
    page.set_viewport_size({"width": 320, "height": 800})
    page.goto(GUIDES[0].url)
    page.evaluate("document.querySelector('.prose').insertAdjacentHTML('beforeend','<p>Press <code>' + 'LONGBUTTONNAME'.repeat(5) + '</code></p>')")
    assert page.evaluate(NO_SCROLL)


@pytest.mark.parametrize("path", PAGES)
def test_large_text_stays_usable(page, path):
    page.set_viewport_size({"width": 320, "height": 800})
    page.goto(path)
    page.add_style_tag(content="html{font-size:200%!important}")
    assert page.evaluate(NO_SCROLL)
    expect(page.locator("#theme-toggle")).to_be_in_viewport()


@pytest.mark.parametrize("path", PAGES)
def test_tap_targets(page, path):
    page.goto(path)
    open_all(page)
    for el in page.locator("header a, header button, footer a, summary, main > ul a, main > p a, [data-guides] a, details li a").all():
        if el.is_visible():
            assert el.bounding_box()["height"] >= 44, el.inner_text()


@pytest.mark.parametrize("path", ["/", *(f"/{s.slug}/" for s in SECTIONS)])
def test_tap_target_spacing(page, path):
    page.goto(path)
    open_all(page)
    for selector in ("main > ul a", "[data-guides] a", "details li a"):
        boxes = [el.bounding_box() for el in page.locator(selector).all()]
        for above, below in zip(boxes, boxes[1:]):
            assert below["y"] - (above["y"] + above["height"]) >= 7.9, selector


def test_body_text_at_least_17px(page):
    page.goto("/m32/locking-the-console/")
    assert page.locator(".prose p").first.evaluate("e => parseFloat(getComputedStyle(e).fontSize)") >= 17


def test_inline_code_is_a_key_cap(page):
    page.goto("/m32/locking-the-console/")
    code = page.locator(".prose code").first
    assert code.evaluate("e => getComputedStyle(e, '::before').content") in ("none", '""', "normal")
    expect(code).to_have_css("background-color", "rgb(42, 47, 54)" if page.evaluate("!matchMedia('(prefers-color-scheme: dark)').matches") else "rgb(58, 66, 76)")


def test_keyboard_focus_visible(page, browser_name):
    page.goto("/m32/")
    link = page.locator("[data-guides] a").first
    # WebKit skips links on plain Tab, as Safari does by default.
    tab = "Alt+Tab" if browser_name == "webkit" else "Tab"
    for _ in range(5):
        page.keyboard.press(tab)
        if link.evaluate("e => e === document.activeElement"):
            break
    expect(link).to_be_focused()
    expect(link).to_have_css("outline-style", "solid")
    expect(link).to_have_css("outline-width", "3px")


def test_keyboard_reaches_theme_button(page, browser_name):
    page.goto("/")
    page.keyboard.press("Alt+Tab" if browser_name == "webkit" else "Tab")
    button = page.locator("#theme-toggle")
    expect(button).to_be_focused()
    expect(button).to_have_css("outline-width", "3px")


@pytest.mark.parametrize("scheme", ["light", "dark"])
@pytest.mark.parametrize("path", PAGES)
def test_contrast(page, path, scheme):
    page.emulate_media(color_scheme=scheme)
    page.goto(path)
    open_all(page)
    assert page.evaluate(LOW_CONTRAST) == []


@pytest.mark.parametrize("scheme", ["light", "dark"])
def test_alert_contrast_and_labels(page, scheme):
    page.emulate_media(color_scheme=scheme)
    page.goto(GUIDES[0].url)
    page.evaluate(ALERTS)
    assert page.evaluate(LOW_CONTRAST) == []
    for alert in page.locator(".alert").all():
        assert alert.evaluate("e => parseFloat(getComputedStyle(e).borderLeftWidth)") >= 4


def test_reduced_motion(page):
    page.emulate_media(reduced_motion="reduce")
    page.goto("/m32/")
    moving = page.evaluate("""() => [...document.querySelectorAll('*')].filter(e => {
      const s = getComputedStyle(e);
      return [...s.transitionDuration.split(','), ...s.animationDuration.split(',')].some(d => parseFloat(d) > 0.01);
    }).map(e => e.tagName)""")
    assert moving == []
