import pytest
from playwright.sync_api import expect
from test_mobile_a11y import LOW_CONTRAST


@pytest.mark.parametrize("scheme", ["light", "dark"])
@pytest.mark.parametrize(
    "guide, model, control",
    [("/m32/add-another-output/", "M32R:", "#routing"), ("/wing/locking-the-console/", "WING:", "#home")],
)
def test_tapping_a_control_shows_its_locations(page, scheme, guide, model, control):
    page.emulate_media(color_scheme=scheme)
    page.goto(guide)
    keys = page.locator(".control-key")
    popups = page.locator(".control-pop")
    expect(popups.first).to_be_hidden()
    # The same control twice on one page must open its own popover each time.
    for index in range(2):
        keys.nth(index).tap()
        expect(popups.nth(index)).to_be_visible()
        expect(popups.nth(index)).to_contain_text(model)
        assert page.evaluate(LOW_CONTRAST) == []
        popups.nth(index).get_by_role("button", name="Close").tap()
        expect(popups.nth(index)).to_be_hidden()
    keys.first.tap()
    popups.first.get_by_role("link", name="All controls").click()
    expect(page.locator(control)).to_be_in_viewport()
