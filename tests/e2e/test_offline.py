"""The offline copy, tested against a server that can fail, hang or deploy a new version."""

import re
import shutil
import threading
from functools import partial
from http.server import ThreadingHTTPServer
from pathlib import Path

import pytest
from conftest import PUBLIC, PagesHandler
from playwright.sync_api import expect
from site_data import ROOT

GUIDE = "/m32/locking-the-console/"
BUILD = re.search(r'id="?offline"? data-build="?(\d+)', (PUBLIC / "index.html").read_text())[1]


class Site:
    def __init__(self, root):
        self.root = root
        self.mode = "up"
        self.broken = set()
        self.closing = threading.Event()

    def edit(self, path, old, new):
        file = self.root / path.strip("/") / "index.html"
        text = file.read_text()
        assert old in text
        file.write_text(text.replace(old, new))

    def deploy(self, build, skip=()):
        for file in [self.root / "sw.js", *self.root.rglob("*.html")]:
            if file not in [self.root / path.strip("/") / "index.html" for path in skip]:
                file.write_text(file.read_text().replace(BUILD, build))


class _Handler(PagesHandler):
    site: Site

    def do_GET(self):
        mode = "error" if self.site.mode == "up" and self.path in self.site.broken else self.site.mode
        if mode == "down":
            self.connection.close()
        elif mode == "hang":
            self.site.closing.wait()
        elif mode == "half":
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.send_header("Content-Length", "100000")
            self.end_headers()
            self.wfile.write(b"<!doctype html><h1>Half a page")
            self.site.closing.wait()
        elif mode == "error":
            self.send_response(503)
            self.end_headers()
        else:
            super().do_GET()

    def end_headers(self):
        # What GitHub Pages sends.
        self.send_header("Cache-Control", "max-age=600")
        super().end_headers()


@pytest.fixture
def site(tmp_path):
    root = tmp_path / "public"
    shutil.copytree(PUBLIC, root)
    site = Site(root)
    handler = type("Handler", (_Handler,), {"site": site})
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(handler, directory=str(root)))
    server.handle_error = lambda *args: None
    threading.Thread(target=server.serve_forever, daemon=True).start()
    site.url = f"http://127.0.0.1:{server.server_address[1]}"
    yield site
    site.closing.set()
    server.shutdown()


@pytest.fixture
def browser_context_args(browser_context_args, site):
    return {**browser_context_args, "base_url": site.url, "service_workers": "allow"}


def visit(page, path="/"):
    page.goto(path)
    page.evaluate("navigator.serviceWorker.ready.then(() => null)")


def saved(page):
    return page.evaluate("""async () => {
      const found = {};
      for (const name of await caches.keys())
        found[name] = (await (await caches.open(name)).keys()).map(r => new URL(r.url).pathname).sort();
      return found;
    }""")


# Not wait_for_function: it takes the promise from an async check as a yes.
def eventually(page, check):
    for _ in range(300):
        if check():
            return
        page.wait_for_timeout(100)
    pytest.fail(f"never happened, saved: { {name: len(paths) for name, paths in saved(page).items()} }")


def wait_for_build(page, build):
    eventually(page, lambda: list(saved(page)) == [f"offline-{build}"])


def heading(page):
    return page.get_by_role("heading", level=1)


def test_one_visit_saves_every_page_and_what_it_needs(page):
    needed = set()
    for file in PUBLIC.rglob("*.html"):
        html = file.read_text()
        if file.name == "404.html" or "http-equiv=refresh" in html:
            continue
        needed.add("/" + str(file.relative_to(PUBLIC)).removesuffix("index.html"))
        # Everything but the full-size console photos, which are saved when viewed.
        needed.update(re.findall(r'(?:href|src)="?(/(?!img/.+\.png)[^" >]+\.(?:css|js|svg|png|webp))(?=[" >])', html))
    for file in PUBLIC.glob("css/*.css"):
        needed.update(re.findall(r"url\(\"?(/[^)\"]+)", file.read_text()))
    visit(page)
    assert saved(page) == {f"offline-{BUILD}": sorted(needed)}


def test_unvisited_guide_opens_offline(page, site):
    visit(page)
    site.mode = "down"
    page.goto("/m32/add-another-output/")
    expect(heading(page)).to_have_text("Adding Another Output Controlled by Main LR")
    expect(page.locator("header")).to_have_css("display", "flex")
    assert page.evaluate("document.fonts.load('700 17px Barlow').then(f => f.map(x => x.status))") == ["loaded"]
    page.locator(".control-key").first.tap()
    popup = page.locator(".control-pop").first
    expect(popup).to_contain_text("M32R:")
    popup.get_by_role("link", name="All controls").click()
    expect(page.locator("#routing")).to_be_in_viewport()


def test_search_works_offline(page, site):
    visit(page)
    site.mode = "down"
    page.goto("/sq/")
    page.get_by_role("searchbox").fill("mnoitor")
    expect(page.locator("[data-guides] li:visible [data-title]").first).to_have_text("Sending a Channel to a Monitor Mix")


@pytest.mark.parametrize("path", ["/x32-rack/", "/x32-rack", "/m32", "/m32/?from=qr"])
def test_other_console_addresses_work_offline(page, site, path):
    visit(page)
    site.mode = "down"
    page.goto(path)
    expect(page.locator("[data-guides] li").first).to_be_visible()


@pytest.mark.parametrize("path", ["/nope/", "/m32/locking-the-console.md"])
def test_unsaved_address_offline_explains_itself(page, site, path):
    visit(page)
    site.mode = "down"
    page.goto(path)
    expect(heading(page)).to_have_text("This page is not saved on your phone")
    page.get_by_role("link", name="Pick your console").click()
    expect(heading(page)).to_have_text("Which console?")


def test_online_addresses_behave_as_before(page, site):
    visit(page)
    before = saved(page)
    assert page.goto("/nope/").status == 404
    expect(heading(page)).to_have_text("Page not found")
    page.goto("/m32")
    expect(page).to_have_url(site.url + "/m32/")
    assert saved(page) == before


def test_online_shows_the_current_guide(page, site):
    visit(page, GUIDE)
    site.edit(GUIDE, "Locking the Console</h1>", "Corrected</h1>")
    page.goto("/m32/")
    page.goto(GUIDE)
    expect(heading(page)).to_have_text("Corrected")


@pytest.mark.parametrize("mode", ["hang", "half", "error"])
def test_bad_network_falls_back_to_the_saved_copy(page, site, mode):
    visit(page)
    site.mode = mode
    page.goto(GUIDE)
    expect(heading(page)).to_have_text("Locking the Console")


def test_new_deploy_replaces_the_old_copy(page, site):
    visit(page)
    site.edit(GUIDE, "Locking the Console</h1>", "Corrected</h1>")
    site.deploy("2000000000000")
    page.goto("/about/")
    wait_for_build(page, "2000000000000")
    site.mode = "down"
    page.goto(GUIDE)
    expect(heading(page)).to_have_text("Corrected")


def test_incomplete_deploy_keeps_the_old_copy_until_it_is_whole(page, site):
    visit(page)
    old = saved(page)[f"offline-{BUILD}"]
    site.edit("/m32/", "</h1>", " new</h1>")
    # The CDN still has the last deploy's copy of one page.
    site.deploy("2000000000000", skip=[GUIDE])
    page.goto("/about/")
    # The install has started once its cache exists, and failed once the registration has no worker in progress.
    eventually(page, lambda: "offline-2000000000000" in saved(page))
    eventually(page, lambda: page.evaluate("navigator.serviceWorker.getRegistration().then(r => !r.installing && !r.waiting)"))
    assert saved(page)[f"offline-{BUILD}"] == old
    site.mode = "down"
    page.goto("/m32/")
    expect(heading(page)).not_to_contain_text("new")
    site.mode = "up"
    site.edit(GUIDE, BUILD, "2000000000000")
    page.goto("/about/")
    wait_for_build(page, "2000000000000")


def test_one_failed_file_on_the_first_visit_is_fetched_later(page, site):
    site.broken = {GUIDE}
    visit(page)
    site.mode = "down"
    page.goto("/m32/")
    expect(page.locator("[data-guides] li").first).to_be_visible()
    page.goto(GUIDE)
    expect(heading(page)).to_have_text("This page is not saved on your phone")
    site.mode, site.broken = "up", set()
    page.goto("/about/")
    eventually(page, lambda: GUIDE in saved(page)[f"offline-{BUILD}"])
    site.mode = "down"
    page.goto(GUIDE)
    expect(heading(page)).to_have_text("Locking the Console")


def test_viewed_photos_are_saved_and_others_do_not_break_the_page(page, site):
    visit(page)
    page.goto("/m32/")
    page.get_by_text("Manuals & console photos").click()
    photo = page.locator("details img").first
    photo.scroll_into_view_if_needed()
    eventually(page, lambda: "/img/x32/x32-top.png" in saved(page)[f"offline-{BUILD}"])
    site.mode = "down"
    for path, loaded in [("/m32/", True), ("/sq/", False)]:
        page.goto(path)
        page.get_by_text("Manuals & console photos").click()
        photo.scroll_into_view_if_needed()
        expect(photo).to_have_js_property("complete", True)
        assert photo.evaluate("e => e.naturalWidth > 0") == loaded
        expect(page.locator("[data-guides] li").first).to_be_visible()


@pytest.mark.parametrize(
    "script",
    [
        "delete Navigator.prototype.serviceWorker",
        "ServiceWorkerContainer.prototype.register = () => Promise.reject(new Error('blocked'))",
    ],
    ids=["unsupported", "refused"],
)
def test_without_a_service_worker_nothing_changes(page, script):
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: m.type == "error" and errors.append(m.text))
    page.add_init_script(script)
    page.goto(GUIDE, wait_until="networkidle")
    expect(heading(page)).to_have_text("Locking the Console")
    assert errors == [] and saved(page) == {}


def test_readme_removal_worker_cleans_up(page, site):
    visit(page)
    removal = re.search(r"```js\n(.+?)```", (ROOT / "README.md").read_text(), re.S)[1]
    (site.root / "sw.js").write_text(removal)
    for file in site.root.rglob("*.html"):
        file.write_text(re.sub(r"<script id=\"?offline.+?</script>", "", file.read_text(), flags=re.S))
    page.goto("/about/")
    eventually(page, lambda: not saved(page) and not page.evaluate("navigator.serviceWorker.getRegistrations().then(r => r.length)"))
    page.goto(GUIDE)
    expect(heading(page)).to_have_text("Locking the Console")
