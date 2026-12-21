#!/bin/sh
# Convert the installed GRASS HTML manual pages to Markdown for the corpus.
#
# Usage: sh scripts/build_manuals.sh [GISBASE]
#
# Source:  $GISBASE/docs/html/*.html   (the single-source manual pages)
# Output:  MCP_GRASSGIS/corpus/manuals/<page>.md
#
# Images are not copied; Markdown pages may reference png files that live in
# $GISBASE/docs/html. Runs pandoc on all CPU cores.

set -eu

GISBASE="${1:-${GRASS_PREFIX:-/usr/local/grass86}}"
SRC="$GISBASE/docs/html"
HERE="$(cd "$(dirname "$0")" && pwd)"
OUT="$HERE/../corpus/manuals"

if [ ! -d "$SRC" ]; then
    echo "no manual pages under $SRC" >&2
    exit 1
fi

mkdir -p "$OUT"
export OUT

find "$SRC" -maxdepth 1 -name '*.html' -print0 |
    xargs -0 -P "$(nproc)" -I@ sh -c '
        f="@"
        b="$(basename "$f" .html)"
        pandoc -f html -t gfm --wrap=none "$f" -o "$OUT/$b.md" 2>/dev/null || {
            echo "pandoc failed on $f" >&2 && exit 1
        }
    '

n=$(find "$OUT" -name '*.md' | wc -l)
echo "corpus/manuals: $n markdown pages from $SRC"
