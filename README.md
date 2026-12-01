# Audio Help

Static site containing basic walkthroughes on how to do specific things on various audio consoles. Currently only for
x32/M32 consoles with work started to expand.

This project uses [Hugo](https://gohugo.io/) to generate a static site, styled with Tailwind v4. It uses its own
layouts, no third-party theme. The only JavaScript is the small inline script for the light/dark button; the site follows
the phone's setting until the button is tapped.

## Development

With Docker, nothing else needs installing:

```sh
docker compose up                                      # preview at http://localhost:1313
docker compose run --rm --entrypoint sh hugo test.sh   # build and check the output
./e2e.sh                                               # rebuild, then run the browser tests
```

Node packages have to be installed inside the Alpine container; the `deps` service does this automatically.

The browser tests are pytest + Playwright in `tests/e2e`, run in Chromium as a Pixel 7 and WebKit as an iPhone 13. Extra
arguments to `./e2e.sh` go to pytest. It needs Docker. Pull requests to `main` run the same tests against the built
`public/`, and merging deploys that tested build without rebuilding, so a direct push to `main` does not deploy.

Without Docker, install Hugo 0.171.0 or newer and Node 24, then:

```sh
npm ci
hugo server
./test.sh    # build and check the output
```

These versions have to change together:

- the Hugo image tag in `compose.yaml` (`hugo` and `deps`) and `HUGO_VERSION` in `.github/workflows/deploy.yml`
- that image's Node major and `node-version` in `deploy.yml`
- the Playwright image tag in `compose.yaml` and the `playwright` version in `pyproject.toml` (then update `uv.lock`)

Guides live in `content/<console>/`. Each needs a `title` in its front matter and shows up on its console's page
automatically, unless it is a draft.

This is a VERY new work in progress so stay tuned while I work on getting the groundwork laid!