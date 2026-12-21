# Visualization and export: d.* chains, PNG/Cairo monitors, ps.map, notebook rendering

Headless cartography that runs in cron: monitor-less rendering with
`GRASS_RENDER_IMMEDIATE`, `d.mon` PNG/Cairo drivers, the canonical `d.rast` →
`d.legend` → `d.barscale` → `d.text` chain, quick raster export (`r.out.png`), and
when to move to `ps.map` (or not). Flag names verified on 8.6.0dev.

## Headless rendering: environment variables beat monitors in scripts

From the `d.mon` manual itself: for non-interactive use set `GRASS_RENDER_IMMEDIATE`
and friends — no `d.mon start/stop` bookkeeping, and it is thread-of-execution safe:

```bash
export GRASS_RENDER_IMMEDIATE=cairo      # or: png
export GRASS_RENDER_FILE=/out/ndvi_2026_07.png
export GRASS_RENDER_WIDTH=2400
export GRASS_RENDER_HEIGHT=1600
export GRASS_RENDER_FILE_READ=TRUE       # Cairo: composite layers onto existing file
export GRASS_RENDER_TRANSPARENT=FALSE

g.region raster=ndvi -p
d.rast map=ndvi
d.vect map=streams color=blue width=1
d.legend raster=ndvi title="NDVI 2026-07" at=5,35,3,8 -s
d.barscale style=classic at=70,8 length=10000 units=kilometers
d.text text="Gran Chaco AOI" color=white at=2,95 size=4
```

The cairo driver picks format from the file extension: `.png .bmp .ppm .pdf .ps .svg`
(vector output where possible). Default driver is cairo when compiled in.

## The d.mon monitor form (interactive or file output)

```bash
d.mon start=cairo output=/out/map.png width=1600 height=1600 bgcolor=white
d.rast map=elevation
d.vect map=streams type=line color=aqua
d.mon stop=cairo

# PNG driver variant; -u/-update semantics and state:
d.mon start=png output=/out/map.png
d.rast map=elevation
d.mon -l                 # list running monitors
d.mon stop=png
```

Compose layouts cheaply with `d.frame` (named frames + per-frame `d.rast`) before
reaching for Inkscape.

## The d.* chain worth automating

```bash
g.region raster=landcover align=landcover
d.rast map=landcover
d.vect map=aoi type=boundary color=black width=2
d.legend -c raster=landcover at=70,89,2,5 color=white fontsize=14   # -c no cat numbers
d.northarrow style=fancy_compass at=90,10
d.barscale at=72,5.8 length=500 units=meters segment=2 bgcolor=none text_position=left
d.text -s text="Landcover 2024" color=white at=2,98 size=24          # -s pixel sizing
```

Categorical legends: `d.legend -c -n` (skip unlabeled) with `use=11,24,31,...` to
show only classes present; continuous data: `-s` smooth gradient (+ `-d` histogram).
Everything is `at=x,y` or `at=bottom,top,left,right` in percent — parameterise these
in your script constants, not magic numbers per figure.

## Quick raster export (no cartography needed)

```bash
r.out.png input=ndvi output=ndvi.png -t      # -t NULL->transparent; -w world file
r.out.gdal input=ndvi output=ndvi.tif format=COG   # or GTiff + createopt (see perf page)
# color-relief to PNG with the map's color table is r.out.png; for shaded products
# blend programmatically: r.his h_map=relief i_map=ndvi, or r.composite r= g= b=
```

Notebooks (`grass.jupyter`) render the same `d.*` calls through
`gj.Map()`/`gj.SeriesMap()`/`gj.TimeSeriesMap()`; `gj.InteractiveMap()` gives
folium/OpenStreetMap output for quick review — use `use_region=True` so figures match
the analysis grid.

## When ps.map instead

`ps.map` (Cartographic Composer `g.gui.psmap` is its GUI) is the only path to
print-grade EPS/PDF with fixed mm positions, multi-frame layouts and proper
typography control via instruction files:

```bash
cat > map_script.txt <<'EOF'
paper a3
maploc 40 60 220 240
raster landcover
vector streams
    width 1
    color blue
grid 10000
    color grey
scalebar 2
    length 10km
    segment 2
labels labels_file
EOF
ps.map input=map_script.txt output=map.ps           # -e for EPS, -r rotate
ps2pdf map.ps map.pdf                               # or gs -sDEVICE=pdfwrite
```

Constraints worth knowing before designing: **one raster (or RGB set) per map frame**
— stack overlapping rasters with `r.patch`/r.composite or layer as `r.his` first;
multi-panel figures need EPS-per-panel + EPS include (see the wiki "Ps.map_scripts").

## Export of vector cartography

```bash
v.out.ogr input=derived_streams output=/out/streams.gpkg format=GPKG \
          lco="SPATIAL_INDEX=YES"
```
And for web maps: `v.out.leaflet`/`m.proj`-assisted WGS84 exports; keep the GRASS
native map as the source of truth.

## Pitfalls

- **Monitor state leakage in scripts**: `d.mon` monitors are *global per mapset*;
  two parallel jobs on one mapset interleave draws into one PNG. Headless env-var
  rendering (`GRASS_RENDER_IMMEDIATE`) is per-process — use it for batch.
- **Figure size = region rows×cols relationship**: the Cairo note is right — output
  resolution follows the current region's aspect. Scale `WIDTH/HEIGHT` by the same
  whole factor or your maps stretch. `d.mon resolution=` scales vs region size if
  you prefer that mental model.
- **`d.legend at=` units are percent of the IMAGE**, and for `d.legend` it's
  `at=bottom,top,left,right`; for `d.text`/`d.barscale` `at=x,y` is top-left in
  percent (`-p` pixel mode available). Mixing the two conventions is how legends
  land in the sea.
- **Fonts**: `d.text font=` needs fontconfig-visible names and `path=`/`charset=`
  behave differently across PNG vs cairo drivers; cairo is the predictable one.
  Render text into PDF/SVG through cairo, not the PNG driver.
- **Alpha/transparency**: PNG driver requires `-t`-style NULL handling per module
  (`r.out.png -t`); cairo `GRASS_RENDER_TRANSPARENT=TRUE` only for bitmap formats.
  White-background PDFs in reports: leave transparency off.
- **Color tables are metadata**: `r.colors` is not export — `r.out.png` bakes it,
  `r.out.gdal` writes it as a GDAL color table unless `-c`. External tools may
  ignore it entirely; for delivered products pre-render RGBA or ship a style file.

## Sources

- https://baharmon.github.io/cartography-in-grass
- https://grasswiki.osgeo.org/wiki/Ps.map_scripts
- https://grasswiki.osgeo.org/wiki/Cairo_driver
- https://grasswiki.osgeo.org/wiki/GRASS_GIS_for_ArcGIS_users (display vs ps.map philosophy)
- https://grass.osgeo.org/learn/tutorials/content/tutorials/thematic_maps/thematic_maps.html
- https://grass.osgeo.org/grass-stable/manuals/d.mon.html, displaydrivers.html, cairodriver.html
- https://lists.osgeo.org/pipermail/grass-user/2021-November/082726.html (multi-layer PDF discussion)
- /usr/local/grass86/docs/html/d.legend.html, d.barscale.html, d.text.html, d.vect.html, ps.map.html, r.out.png.html
