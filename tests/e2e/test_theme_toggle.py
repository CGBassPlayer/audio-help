from playwright.sync_api import expect
from site_data import DARK, LIGHT


def body_is(page, color):
    expect(page.locator("body")).to_have_css("background-color", color)


def test_toggle_persists_and_beats_phone(page):
    page.emulate_media(color_scheme="light")
    page.goto("/")
    page.get_by_role("button", name="Switch to dark theme").click()
    body_is(page, DARK)
    page.reload()
    body_is(page, DARK)
    page.goto("/about/")
    body_is(page, DARK)
    page.get_by_role("button", name="Switch to light theme").click()
    page.emulate_media(color_scheme="dark")
    body_is(page, LIGHT)


def test_label_follows_live_phone_change(page):
    page.emulate_media(color_scheme="light")
    page.goto("/")
    page.emulate_media(color_scheme="dark")
    expect(page.get_by_role("button", name="Switch to light theme")).to_be_visible()


def test_back_shows_new_theme(page):
    page.emulate_media(color_scheme="light")
    page.goto("/")
    page.locator("main a").first.click()
    page.get_by_role("button", name="Switch to dark theme").click()
    page.go_back()
    body_is(page, DARK)


def test_invalid_stored_value_follows_phone(page):
    page.add_init_script("localStorage.setItem('theme','blue')")
    page.emulate_media(color_scheme="dark")
    page.goto("/")
    body_is(page, DARK)
    expect(page.get_by_role("button", name="Switch to light theme")).to_be_visible()


def test_stored_choice_applied_before_body(page):
    page.add_init_script("""localStorage.setItem('theme','dark');
      new MutationObserver((_, o) => { if (document.body) { window.atBody = document.documentElement.dataset.theme; o.disconnect() } })
        .observe(document, {childList: true, subtree: true});""")
    page.goto("/")
    assert page.evaluate("window.atBody") == "dark"


def test_blocked_storage_still_toggles(page):
    page.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw new Error('blocked')}})")
    errors = []
    page.on("pageerror", lambda e: errors.append(e))
    page.emulate_media(color_scheme="light")
    page.goto("/")
    page.get_by_role("button", name="Switch to dark theme").click()
    body_is(page, DARK)
    page.get_by_role("button", name="Switch to light theme").click()
    body_is(page, LIGHT)
    assert errors == []


def test_without_javascript(new_context, base_url):
    page = new_context(java_script_enabled=False, color_scheme="dark").new_page()
    page.goto(base_url + "/")
    body_is(page, DARK)
    expect(page.locator("#theme-toggle")).to_have_count(1)
    expect(page.locator("#theme-toggle")).to_be_hidden()


def test_restored_page_rereads_choice(page):
    # Automated browsers reload on Back, so simulate the back/forward cache restore real phones do.
    page.emulate_media(color_scheme="light")
    page.goto("/")
    page.evaluate("localStorage.setItem('theme','dark'); dispatchEvent(new PageTransitionEvent('pageshow', {persisted: true}))")
    body_is(page, DARK)
    expect(page.get_by_role("button", name="Switch to light theme")).to_be_visible()
