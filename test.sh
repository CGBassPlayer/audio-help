#!/bin/sh
# Builds the site and checks the rendered output; a clean Hugo exit does not catch empty pages.
set -eu
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
"${HUGO:-hugo}" --gc --minify --panicOnWarning --quiet -d "$out"
fail() { echo "FAIL: $1" >&2; exit 1; }
pages=$(find content -name '*.md' | wc -l)
[ "$(find "$out" -name index.html | wc -l)" -ge "$pages" ] || fail "expected at least $pages pages"
[ -z "$(find "$out" -name '*.html' -empty)" ] || fail "empty HTML page"
! grep -rqE '<script|frontmatter|\[!|:::' "$out" --include='*.html' || fail "script tag or unconverted VitePress/alert syntax"
guides=$(find content/*/ -name '*.md' ! -name _index.md | wc -l)
for page in $(find "$out" -name index.html ! -path "$out/index.html"); do
  links=$(grep -oE 'href=/(x32|sq)/[a-z0-9-]+/' "$page" | sort -u | wc -l)
  [ "$links" -ge "$guides" ] || fail "sidebar incomplete: $page"
done
for src in $(grep -rhoE '<img src=[^ >]+' "$out" | sed 's/.*src=//; s/"//g'); do
  [ -f "$out$src" ] || fail "missing image: $src"
done
echo OK
