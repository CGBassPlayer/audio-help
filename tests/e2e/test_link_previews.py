from pathlib import Path
from urllib.parse import urlsplit

import pytest
from site_data import CONTENT, GUIDES, PAGES, SECTIONS, _front_matter

SITE = "https://audiohelp.me"


def _meta(page):
    return page.evaluate("Object.fromEntries([...document.querySelectorAll('meta[content]')].map(m => [m.getAttribute('property') || m.name, m.content]))")


@pytest.mark.parametrize("path", PAGES)
def test_page_has_a_link_preview(page, path):
    page.goto(path)
    meta = _meta(page)
    assert meta["og:url"] == SITE + path
    assert meta["og:title"] and meta["og:title"] in page.title()
    assert meta["og:description"] == meta["description"] != ""
    assert meta["og:type"] == "website" and meta["twitter:card"] == "summary_large_image"

    assert meta["og:image"].startswith(SITE + "/")
    image = urlsplit(meta["og:image"]).path
    section = path.split("/")[1]
    photo = _front_matter(CONTENT / section / "_index.md").get("photo") if section in {s.slug for s in SECTIONS} else None
    assert Path(image).name.startswith(Path(photo or "apple-touch-icon.png").stem)
    assert page.request.get(image).headers["content-type"] == "image/jpeg"
    width, height = page.evaluate("async src => { const i = new Image(); i.src = src; await i.decode(); return [i.naturalWidth, i.naturalHeight]; }", image)
    assert (width, height) == (pytest.approx(1200, abs=1), pytest.approx(630, abs=1))


@pytest.mark.parametrize("guide", GUIDES, ids=lambda g: g.url)
def test_guide_description_names_the_guide_and_console(page, guide):
    page.goto(guide.url)
    description = _meta(page)["description"]
    assert guide.title in description
    assert _front_matter(CONTENT / guide.section / "_index.md")["title"] in description
