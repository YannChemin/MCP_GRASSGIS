#!/bin/bash
# Smoke run for corpus/cartography/psmap-print.md — tmp-project XY.
# Claims under test: ps.map vareas pat=, vlines hcolor/hwidth/offset, vpoints
# symbol= (no icon list, S_read -> G_find_file), vlegend, ps2pdf; and the
# wxGUI alpha recipe: per-class image + .pgm mask -> g.pnmcomp opacity=.
set -u
D=/tmp/opencode/ps3
rm -rf "$D"; mkdir -p "$D/png" "$D/cairo"
g.region n=100 s=0 e=100 w=0 res=2 -a --q
v.mkgrid map=grid grid=5,5 type=area position=region --q --o
r.mapcalc "elev = row() + col()" --q --o
r.contour input=elev output=contour step=20 --q --o
v.random output=pts npoints=20 --q --o

echo "=== glyph dirs linked in etc/symbol:"
ls /usr/local/grass86/etc/symbol | grep mapstyle | head -3
GLYPH=$(ls /usr/local/grass86/etc/symbol/mapstyle_ign_classique 2>/dev/null | head -1)
echo "glyph picked: mapstyle_ign_classique/$GLYPH"

cat > "$D/sheet.psmap" <<EOF
paper a4
end
maploc 2 2 8 8
border y
  color black
  width 1
end
vareas grid
  layer 1
  lpos 1
  color black
  fcolor grey
  pat \$GISBASE/etc/paint/patterns/diag_down.eps
  pwidth 0.5
  label Hatch patch
end
vlines contour
  layer 1
  lpos 2
  color black
  hcolor red
  hwidth 1
  offset 0.5
  label Contour
end
vpoints pts
  layer 1
  lpos 3
  color black
  fcolor red
  symbol mapstyle_ign_classique/$GLYPH
  size 8
  label Points
end
vlegend
  fontsize 10
end
end
EOF

ps.map input="$D/sheet.psmap" output="$D/sheet.ps" --o
echo "ps.map rc=$? bytes=$(wc -c < "$D/sheet.ps" 2>/dev/null)"
grep -c "setpagedevice" "$D/sheet.ps" 2>/dev/null
ps2pdf "$D/sheet.ps" "$D/sheet.pdf"
echo "ps2pdf rc=$? bytes=$(wc -c < "$D/sheet.pdf" 2>/dev/null)"
ps2pdf "$D/does_not_exist.ps" "$D/bogus.pdf" 2>/dev/null
echo "ps2pdf on a MISSING input: rc=$? bytes=$(wc -c < "$D/bogus.pdf" 2>/dev/null) type=$(file -b "$D/bogus.pdf" | cut -c1-30)"

echo "=== alpha pipeline (wxGUI recipe): per-class .ppm + .pgm mask -> g.pnmcomp ==="
export GRASS_RENDER_WIDTH=200 GRASS_RENDER_HEIGHT=200
for DRV in png cairo; do
  export GRASS_RENDER_IMMEDIATE=$DRV
  GRASS_RENDER_FILE="$D/$DRV/a.ppm" GRASS_RENDER_FILE_READ=TRUE GRASS_RENDER_TRANSPARENT=TRUE \
    d.vect map=grid type=area fill_color=255:0:0 color=none --q
  GRASS_RENDER_FILE="$D/$DRV/b.ppm" GRASS_RENDER_FILE_READ=TRUE GRASS_RENDER_TRANSPARENT=TRUE \
    d.vect map=pts type=point icon=basic/circle size=8 fcolor=0:0:255 color=0:0:255 --q
  echo "$DRV wrote: $(cd "$D/$DRV" && ls | tr '\n' ' ')"
done
echo "--- control: no GRASS_RENDER_TRANSPARENT (mask expected absent):"
GRASS_RENDER_FILE="$D/png/opaque.ppm" GRASS_RENDER_FILE_READ=TRUE \
  d.vect map=grid type=area fill_color=0:255:0 color=none --q
echo "opaque case wrote: $(ls "$D/png"/opaque.* 2>/dev/null | xargs -n1 basename | tr '\n' ' ')"

g.pnmcomp input="$D/png/a.ppm,$D/png/b.ppm" mask="$D/png/a.pgm,$D/png/b.pgm" \
  opacity=1.0,0.5 bgcolor=255:255:255 width=200 height=200 output="$D/png/comp.ppm" output_mask="$D/png/comp.pgm"
echo "g.pnmcomp rc=$?"
g.pnmcomp input="$D/png/a.ppm,$D/png/b.ppm" mask="$D/png/a.pgm,$D/png/b.pgm" \
  opacity=1.0,0.5 bgcolor=255:255:255 width=200 height=200 output="$D/cairo/comp2.png" --o 2>&1 | head -2
echo "does g.pnmcomp honour a .png name? $(file -b "$D/cairo/comp2.png" 2>/dev/null | cut -c1-40)"

python3 - <<'EOF'
from PIL import Image
for f in ("png/a.ppm", "png/b.ppm", "png/comp.ppm", "cairo/a.ppm"):
    im = Image.open(f"/tmp/opencode/ps3/{f}").convert("RGB")
    cols = im.getcolors(maxcolors=10**7)
    print(f, "colors:", len(cols), "top:", sorted(cols, reverse=True)[:3])
EOF
