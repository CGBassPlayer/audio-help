#!/bin/sh
# Rebuilds the site first so the browser tests never run against stale output.
set -eu
cd "$(dirname "$0")"
UID_GID="$(id -u):$(id -g)"
export UID_GID
rm -rf public
docker compose run --rm --entrypoint hugo hugo --gc --minify --panicOnWarning --noBuildLock -d public
docker compose run --rm e2e "$@"
