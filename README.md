# Audio Help

Static site containing basic walkthroughes on how to do specific things on various audio consoles. Currently only for
x32/M32 consoles with work started to expand.

This project uses [Hugo](https://gohugo.io/) to generate a static site with no JavaScript. It uses its own layouts, no
theme.

## Development

With Docker, nothing else needs installing:

```sh
docker compose up                                      # preview at http://localhost:1313
docker compose run --rm --entrypoint sh hugo test.sh   # build and check the output
```

Without Docker, install Hugo 0.171.0 or newer, then:

```sh
hugo server
./test.sh    # build and check the output
```

The Hugo version is pinned in both `compose.yaml` and `.github/workflows/deploy.yml`; change them together.

Guides live in `content/<console>/`. Each needs a `title` in its front matter and shows up in the sidebar
automatically.

This is a VERY new work in progress so stay tuned while I work on getting the groundwork laid!