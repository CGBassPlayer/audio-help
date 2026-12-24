import pytest
from playwright.sync_api import expect
from site_data import SECTIONS
from test_mobile_a11y import LOW_CONTRAST


def search(page, path, query):
    page.goto(path)
    page.get_by_role("searchbox").fill(query)
    return page.locator("[data-guides] li:visible")


@pytest.mark.parametrize(
    ("path", "query", "title"),
    [
        ("/m32/", "mnoitor", "Sending a Channel to a Monitor Mix"),
        ("/sq/", "mnoitor", "Sending a Channel to a Monitor Mix"),
        ("/m32/", "lokc", "Locking the Console"),
        ("/m32/", "wedge", "Setting Up a Cue Wedge"),
        ("/m32/", "can't hear myself", "Sending a Channel to a Monitor Mix"),
        ("/sq/", "slpit", "Digital Input Splits"),
        ("/basics/", "squealing", "Ringing Out Monitors"),
        ("/basics/", "delay tower", "Delay Speaker Chart"),
        ("/basics/", "difference", "DCA, Subgroup, Mute Group, Aux or Matrix?"),
    ],
)
def test_best_match_is_first(page, path, query, title):
    expect(search(page, path, query).first.locator("[data-title]")).to_have_text(title)


# Fuse counts two swapped letters as two errors, which is too many for a short word.
def test_swapped_letters_in_a_short_word(page):
    expect(search(page, "/m32/", "lien").first).to_contain_text("Add")


def test_only_this_consoles_guides(page):
    hrefs = search(page, "/sq/", "monitor").locator("a").evaluate_all("as => as.map(a => a.getAttribute('href'))")
    assert hrefs and all(h.startswith("/sq/") for h in hrefs)


@pytest.mark.parametrize("scheme", ["light", "dark"])
def test_no_match_says_so(page, scheme):
    page.emulate_media(color_scheme=scheme)
    expect(search(page, "/m32/", "xqzwvj")).to_have_count(0)
    expect(page.get_by_text("No guides match")).to_be_visible()
    assert page.evaluate(LOW_CONTRAST) == []


def test_clearing_restores_the_original_list(page):
    page.goto("/m32/")
    items = page.locator("[data-guides] li:visible [data-title]")
    original = items.all_inner_texts()
    box = page.get_by_role("searchbox")
    box.fill("lock")
    box.fill("")
    expect(items).to_have_text(original)
    expect(page.get_by_text("No guides match")).to_be_hidden()


def test_enter_stays_on_the_page(page):
    search(page, "/m32/", "lock")
    page.get_by_role("searchbox").press("Enter")
    expect(page.get_by_role("searchbox")).to_have_value("lock")


def test_home_has_no_search(page):
    page.goto("/")
    expect(page.get_by_role("searchbox")).to_have_count(0)


@pytest.mark.parametrize("section", SECTIONS, ids=lambda s: s.slug)
def test_hidden_without_javascript(browser, base_url, section):
    context = browser.new_context(java_script_enabled=False, base_url=base_url)
    page = context.new_page()
    page.goto(f"/{section.slug}/")
    expect(page.get_by_role("searchbox", include_hidden=True)).to_be_hidden()
    expect(page.locator("[data-guides] li").first).to_be_visible()
    context.close()


@pytest.mark.parametrize("scheme", ["light", "dark"])
@pytest.mark.parametrize(
    ("path", "scope"),
    [("/m32/", "li:has(a[href='/m32/locking-the-console/'])"), ("/m32/locking-the-console/", "main")],
    ids=["list", "guide"],
)
def test_badges_show_complexity_and_tags(page, scheme, path, scope):
    page.emulate_media(color_scheme=scheme)
    page.goto(path)
    expect(page.locator(f"{scope} [data-badges] > span")).to_have_text(["beginner", "setup"])
    assert page.evaluate(LOW_CONTRAST) == []
