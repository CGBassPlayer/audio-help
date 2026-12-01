import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

import pytest
from site_data import ROOT

PUBLIC = ROOT / "public"


class _PagesHandler(SimpleHTTPRequestHandler):
    def send_error(self, code, message=None, explain=None):
        if code != 404:
            return super().send_error(code, message, explain)
        # GitHub Pages serves 404.html for unknown URLs.
        body = (PUBLIC / "404.html").read_bytes()
        self.send_response(404)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def log_message(self, format, *args):
        pass


@pytest.fixture(scope="session")
def base_url():
    if not (PUBLIC / "index.html").is_file():
        pytest.exit("public/ is missing: run ./e2e.sh", returncode=1)
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(_PagesHandler, directory=str(PUBLIC)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_address[1]}"
    server.shutdown()
