# Point, line and area glyphs as GRASS symbols

GRASS has no SVG support: a point sign is a text symbol file read by `d.vect icon=`, with the
grammar `lib/symbol/read.c` parses - `VERSION 1.0`, `BOX x y x2 y2` (which sets the scale), then
`STRING`/`POLYGON` parts holding `COLOR r g b`/`FCOLOR` and the elements `RING`, `LINE` and `ARC`.
There is no text primitive and no runtime colour: the ink is baked into the file. These glyphs
were drawn from the public description of each sign, one file per palette variant so the ink
matches that standard, and they ship already converted onto that grammar (as the report wrote
them - `COLOR r:g:b`, coordinates loose inside `RING` - the reader refused every one of them).

Installing them (verified on this build): `icon=` is a **closed option**, validated against the
list `d.vect`'s `icon_files()` builds by scanning one directory:

```
$GISBASE/etc/symbol/<group>/<name>     # the only place icon= will accept a name from
<mapset>/symbol/<group>/<name>         # S_read() would find it, but the option parser has
                                       # already refused the value by then
```

So the per-mapset copy that works for other symbol readers is refused here
(`Value <mapstyle_x/glyph> out of range for parameter <icon>`), and `GIS_DATA_PATH` does not
help either. The generated render scripts link their glyph directory into `$GISBASE/etc/symbol`
(user-writable on this machine) at the top of the script, and unlink their own links again on
exit (`trap`) so nothing accumulates in the shared install:

```bash
ln -sfn "$PWD/corpus/cartography/assets/symbols/mapstyle_ign_classique" "$GISBASE/etc/symbol/mapstyle"
d.vect map=pois icon=mapstyle/church size=20       # size in device pixels
```

`size` is a double (default 5, and a scale factor when `size_column=` is used) in **device
pixels**: measured identical on-frame size at 600, 1200 and 2400 px wide frames, and `size=0`
hides the glyph (1 ink pixel vs 33). The report's own scripts carry paper-mm numbers
(0.21-0.28) for signs, which are not those pixels, so the scripts convert with `px_cm`/`px_pt`
at a stated `DPI`. `cartography/grass-styling` has the grammar's failure modes.

To convert an SVG icon of your own instead: `~/dev/svg2grass.symbol` (`svg2grasssymbol`, pure
Python, no dependencies).

## Point glyphs (82)

`aerodrome`, `anchor`, `barrier`, `beacon`, `boulder`, `bridge`, `bunker`, `cable_support`, `cablecar`, `camping`, `castle`, `cave`, `cemetery`, `chapel`, `church`, `circle`, `climbing`, `crag`, `dam`, `disc`, `doctor`, `fence_tick`, `ford`, `fuel`, `golf`, `grass_tuft`, `hiking`, `hospital`, `hostel`, `hut`, `industry`, `information`, `levelcross`, `light`, `lighthouse`, `lock`, `mast`, `menhir`, `monument`, `mosque`, `orchard`, `parking`, `pharmacy`, `picnic`, `pier`, `police`, `pool`, `port`, `post`, `pylon`, `quarry`, `radio_alt`, `rail_tie`, `retaining`, `ruins`, `school`, `shelter`, `silo`, `sinkhole`, `sports`, `spot_height`, `spring`, `square`, `station`, `synagogue`, `talus`, `talus_down`, `toll`, `tower`, `townhall`, `tree`, `tree_broadleaf`, `tree_conifer`, `tree_mixed`, `triangulation`, `viewpoint`, `vine`, `wall_tick`, `waterfall`, `well`, `windmill`, `windturbine`

## Line decorations used (9)

`cable_support`, `crag`, `fence_tick`, `pylon`, `rail_tie`, `retaining`, `talus`, `talus_down`, `wall_tick`

## Area patterns named by the standards (6)

GRASS has no fill pattern: the generated rules emit the tint and a comment naming the
engraving the standard prescribes (`marsh`, `scree`, `sand`, ...). Draw them yourself with
`d.vect icon=` along a grid, or accept the tint and say so in the legend.

`tree_broadleaf`, `tree_conifer`, `tree_mixed`, `grass_tuft`, `vine`, `orchard`

