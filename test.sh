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
bad=$(find "$out" -name '*.html' -exec grep -lE '<script|frontmatter|\[!|:::' {} +) || true
[ -z "$bad" ] || fail "script tag or unconverted VitePress/alert syntax: $bad"
css=$(find "$out" -name '*.css')
for rule in -c-bg .prose; do
  { [ -n "$css" ] && grep -q -e "$rule" $css; } || fail "Tailwind output lacks $rule"
done
guides=$(find content/*/ -name '*.md' ! -name _index.md -exec grep -L '^draft: true' {} + | wc -l)
for page in $(find "$out" -name index.html ! -path "$out/index.html"); do
  links=$(grep -oE 'href=/(x32|sq)/[a-z0-9-]+/' "$page" | sort -u | wc -l)
  [ "$links" -ge "$guides" ] || fail "sidebar incomplete: $page"
done
for src in $(grep -rhoE '<img src=[^ >]+' "$out" | sed 's/.*src=//; s/"//g'); do
  [ -f "$out$src" ] || fail "missing image: $src"
done
echo OK
