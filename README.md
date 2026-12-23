# Audio Help

Static site containing basic walkthroughes on how to do specific things on various audio consoles. Currently covers
the Behringer X32/Midas M32, the Allen & Heath SQ and the Behringer WING, with more to come.

This project uses [Hugo](https://gohugo.io/) to generate a static site, styled with Tailwind v4. It uses its own
layouts, no third-party theme. The only JavaScript is:

- the small inline script for the light/dark button; the site follows the phone's setting until the button is tapped
- the guide search on console pages (`assets/js/search.ts`)
- the service worker that keeps the guides working offline (`assets/js/sw.ts`), registered by
  `layouts/_partials/offline.html`

## Development

With Docker, nothing else needs installing:

```sh
docker compose up                                      # preview at http://localhost:13131, drafts included
./e2e.sh                                               # rebuild, then run the browser tests
```

Node packages have to be installed inside the Alpine container; the `deps` service does this automatically.

The browser tests are pytest + Playwright in `tests/e2e`, run in Chromium as a Pixel 7 and WebKit as an iPhone 13. Extra
arguments to `./e2e.sh` go to pytest. It needs Docker. CI runs the same tests against the built
`public/` on pull requests, and again on `main` before deploying.

Without Docker, install Hugo 0.171.0 or newer and Node 24, then:

```sh
npm ci
hugo server
```

These versions have to change together:

- the Hugo image tag in `compose.yaml` (`hugo` and `deps`) and `HUGO_VERSION` in `.github/workflows/deploy.yml`
- that image's Node major and `node-version` in `deploy.yml`
- the Playwright image tag in `compose.yaml` and the `playwright` version in `pyproject.toml` (then update `uv.lock`)

Guides are written and reviewed with the `write-guide` skill in `.claude/skills/`. It checks steps against the console's manual,
links physical controls to the tooltips, and records steps it could not confirm under `unverified:` in the guide's
front matter. `validated_against` there shows which firmware a guide was checked against.

Guides live in `content/<console>/`. Each needs a `title` in its front matter and shows up on its console's page
automatically, unless it is a draft.

A console's `_index.md` sets `photo`, the picture beside its name on the home page (a path under `static/`).

This is a VERY new work in progress so stay tuned while I work on getting the groundwork laid!

## Offline support

The first visit saves every published page, plus the CSS, fonts, icons, search script and home page
photos. Full-size console photos are saved when they are viewed. Readers with a connection get the current page from the
network. The saved copy is used only when the network fails or takes more than 4 seconds.

Hugo generates `/sw.js` with the file list and a new build ID on each build, so there is no list to maintain. After a
deploy, the reader's next visit downloads the new copy and then deletes the old one. `hugo server` leaves the worker
out; to try it, serve a production build from `public/`.

### Removing it

Deleting the worker is not enough: phones that already have it keep running it. Instead:

1. Delete `assets/js/sw.ts`, `content/offline.md`, the `offline.html`, `service-worker.html` and `build-id.html` partials,
   the `offline.html` line in `baseof.html`, and the tests that cover them.
2. Add this as `static/sw.js`. It deletes the saved copy and unregisters itself on the reader's next visit.

```js
self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", (event) => {
  event.waitUntil(
    (async () => {
      for (const name of await caches.keys()) await caches.delete(name);
      await self.registration.unregister();
    })(),
  );
});
```

3. Leave `static/sw.js` there for good. A reader who comes back after a year still needs it.
