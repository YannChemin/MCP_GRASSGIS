#!/usr/bin/env bash
# SPDX-License-Identifier: Unlicense
# Build a private GRASS etc folder that holds the shipped signs, and print its path.
#
# d.vect accepts icon= only from $GRASS_ETCDIR/symbol/*/*, which is $GISBASE/etc unless the
# variable is set (lib/gis/resource_dirs.c). The overlay links every entry of the installed etc
# folder and adds the mapstyle_* signs of corpus/cartography/assets/symbols, so the installed
# GRASS is left alone and no other job can remove the signs during a run.
#
# Usage: ETCO=$(bash scripts/symbol_overlay.sh [folder])
#        grass <mapset> --exec bash -c "export GRASS_ETCDIR='$ETCO'; bash render_fr_ign25.sh"
set -euo pipefail
SIGNS=$(cd "$(dirname "$0")/../corpus/cartography/assets/symbols" && pwd)
OUT=${1:-${XDG_CACHE_HOME:-$HOME/.cache}/grassgis/grass_etc}
SYS=${GISBASE:-$(grass --config path)}/etc
[ -d "$SYS/symbol" ] || { echo "no GRASS symbols under $SYS" >&2; exit 1; }
if [ -e "$OUT" ] && [ ! -e "$OUT/.symbol_overlay" ]; then
    echo "$OUT exists and is not an overlay made by this script" >&2
    exit 1
fi
mkdir -p "$OUT/symbol"
touch "$OUT/.symbol_overlay"
for entry in "$SYS"/*; do
    [ "${entry##*/}" = symbol ] || ln -sfn "$entry" "$OUT/${entry##*/}"
done
for group in "$SYS"/symbol/* "$SIGNS"/mapstyle_*; do
    ln -sfn "$group" "$OUT/symbol/${group##*/}"
done
echo "$OUT"
