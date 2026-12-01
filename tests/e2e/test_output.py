"""Checks on every built file, including parts a browser visit never loads or notices."""

import re
from html.parser import HTMLParser

import pytest
from site_data import GUIDES, ROOT

PUBLIC = ROOT / "public"


class _Tags(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.scripts, self.images = [], []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        if tag == "script":
            self.scripts.append(dict(attrs))
        elif tag == "img":
            self.images.append(dict(attrs).get("src"))


@pytest.fixture(scope="module")
def html_pages():
    pages = {str(p.relative_to(PUBLIC)): p.read_text() for p in PUBLIC.rglob("*.html")}
    assert pages, "public/ is missing: run ./e2e.sh"
    return pages


def _is_redirect(html):
    return re.search(r'http-equiv="?refresh', html) is not None


def test_theme_script_is_the_only_javascript(html_pages):
    bad = {
        name: s
        for name, html in html_pages.items()
        if (s := _Tags(html).scripts) != ([] if _is_redirect(html) else [{"id": "theme"}])
    }
    assert bad == {}


def test_no_unconverted_markdown_syntax(html_pages):
    leftover = re.compile(r"frontmatter|\[!|:::")
    assert [name for name, html in html_pages.items() if leftover.search(html)] == []


def test_every_image_exists(html_pages):
    images = {(name, src) for name, html in html_pages.items() for src in _Tags(html).images}
    assert images
    assert [(n, src) for n, src in images if not (src or "").startswith("/") or not (PUBLIC / src[1:]).is_file()] == []


# The M32 pages used to live under /x32/, and X32 owners still look there.
@pytest.mark.parametrize("path", ["/m32/", *(g.url for g in GUIDES if g.section == "m32")])
def test_x32_address_redirects_to_m32(html_pages, path):
    old = path.replace("/m32/", "/x32/").strip("/")
    page = html_pages.get(f"{old}/index.html", "")
    assert _is_redirect(page), f"add aliases to the front matter: /{old}/"
    assert f'url=https://audiohelp.me{path}"' in page
    new_markdown = PUBLIC / f"{path.strip('/')}.md"
    assert (PUBLIC / f"{old}.md").read_text() == new_markdown.read_text()
