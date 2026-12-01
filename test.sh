#!/bin/sh
# Builds the site and checks the rendered output; a clean Hugo exit does not catch empty pages.
set -eu
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
"${HUGO:-hugo}" --gc --minify --panicOnWarning --noBuildLock --quiet -d "$out"
fail() { echo "FAIL: $1" >&2; exit 1; }
pages=$(find content -name '*.md' -exec grep -L '^draft: true' {} + | wc -l)
[ "$(find "$out" -name index.html | wc -l)" -ge "$pages" ] || fail "expected at least $pages pages"
[ -z "$(find "$out" -name '*.html' -empty)" ] || fail "empty HTML page"
# find, not grep --include: BusyBox grep (in the Docker image) rejects it, which made this check pass silently.
bad=$(find "$out" -name '*.html' -exec grep -lE 'frontmatter|\[!|:::' {} +) || true
[ -z "$bad" ] || fail "unconverted VitePress/alert syntax: $bad"
# The theme button's inline script is the only JavaScript allowed.
for page in $(find "$out" -name '*.html'); do
  { [ "$(grep -o '<script' "$page" | wc -l)" -eq 1 ] && grep -q '<script id=theme>' "$page"; } || fail "unexpected or missing script: $page"
done
css=$(find "$out" -name '*.css')
for rule in -c-bg .prose; do
  { [ -n "$css" ] && grep -q -e "$rule" $css; } || fail "Tailwind output lacks $rule"
done
for index in content/*/_index.md; do
  section=$(basename "$(dirname "$index")")
  for guide in $(find "content/$section" -name '*.md' ! -name _index.md -exec grep -L '^draft: true' {} +); do
    slug=$(basename "$guide" .md)
    grep -qE "href=/$section/$slug/[ >]" "$out/$section/index.html" || fail "/$section/ does not list $slug"
    grep -qE "href=/$section/[ >]" "$out/$section/$slug/index.html" || fail "no link back to /$section/ from $slug"
  done
done
for src in $(grep -rhoE '<img src=[^ >]+' "$out" | sed 's/.*src=//; s/"//g'); do
  [ -f "$out$src" ] || fail "missing image: $src"
done
echo OK
