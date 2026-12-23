"""Checks on every built file, including parts a browser visit never loads or notices."""

import re
from html.parser import HTMLParser

import pytest
from site_data import ROOT, SECTIONS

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


def _scripts(html):
    return [re.sub(r"^/js/search\.\w+\.js$", "search", s.get("src") or s.get("id") or "inline") for s in _Tags(html).scripts]


def test_theme_offline_and_console_search_are_the_only_javascript(html_pages):
    consoles = {f"{s.slug}/index.html" for s in SECTIONS}

    def expected(name, html):
        if _is_redirect(html):
            return []
        return ["theme", "search", "offline"] if name in consoles else ["theme", "offline"]

    bad = {name: s for name, html in html_pages.items() if (s := _scripts(html)) != expected(name, html)}
    assert bad == {}
    assert sorted(str(p.relative_to(PUBLIC)) for p in PUBLIC.rglob("*.js") if p.parent.name != "js") == ["sw.js"]
    assert len(list(PUBLIC.glob("js/*"))) == 1


def test_no_unconverted_markdown_syntax(html_pages):
    leftover = re.compile(r"frontmatter|\[!|:::")
    assert [name for name, html in html_pages.items() if leftover.search(html)] == []


def test_every_image_exists(html_pages):
    images = {(name, src) for name, html in html_pages.items() for src in _Tags(html).images}
    assert images
    assert [(n, src) for n, src in images if not (src or "").startswith("/") or not (PUBLIC / src[1:]).is_file()] == []


ALIASES = [
    (alias.strip("/"), index.parent.name)
    for index in sorted((ROOT / "content").glob("*/_index.md"))
    for alias in re.findall(r'^  - "(/.+/)"$', index.read_text(), re.M)
]


# People look for the model they own, such as /x32-rack/.
@pytest.mark.parametrize(("alias", "console"), ALIASES)
def test_model_address_redirects_to_console(html_pages, alias, console):
    page = html_pages.get(f"{alias}/index.html", "")
    assert _is_redirect(page)
    assert f'url=https://audiohelp.me/{console}/"' in page
    assert (PUBLIC / f"{alias}.md").read_text() == (PUBLIC / f"{console}.md").read_text()
