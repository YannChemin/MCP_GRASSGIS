# Point, line and area glyphs as GRASS symbols

GRASS has no SVG support: a point sign is a text symbol file read by `d.vect icon=`, with the
grammar `VERSION/BOX/COLOR/FCOLOR/POLYGON/RING/LINE/ARC/POINT` (`POINT`/`LINE` primitives only,
no text and no runtime colour - the ink is baked in the file). These glyphs were drawn from the
public description of each sign, one file per palette variant so the ink matches that standard.

Install (GRASS looks in these two places only):

```
$GISBASE/etc/symbol/<group>/<name>     # system-wide, needs root
<mapset>/symbol/<group>/<name>         # per mapset: the right place for these
```

```bash
mkdir -p "$MAPSET/symbol" && cp -r corpus/cartography/assets/symbols/mapstyle_ign_classique "$MAPSET/symbol/mapstyle"
d.vect map=pois icon=mapstyle/church size=2000        # size is in map units
```

To convert an SVG icon of your own instead: `~/dev/svg2grass.symbol` (`svg2grasssymbol`, pure
Python, no dependencies).

## Point glyphs (79)

`aerodrome`, `anchor`, `barrier`, `beacon`, `boulder`, `bridge`, `bunker`, `cable_support`, `cablecar`, `camping`, `castle`, `cave`, `cemetery`, `chapel`, `church`, `climbing`, `crag`, `dam`, `doctor`, `fence_tick`, `ford`, `fuel`, `golf`, `grass_tuft`, `hiking`, `hospital`, `hostel`, `hut`, `industry`, `information`, `levelcross`, `light`, `lighthouse`, `lock`, `mast`, `menhir`, `monument`, `mosque`, `orchard`, `parking`, `pharmacy`, `picnic`, `pier`, `police`, `pool`, `port`, `post`, `pylon`, `quarry`, `radio_alt`, `rail_tie`, `retaining`, `ruins`, `school`, `shelter`, `silo`, `sinkhole`, `sports`, `spot_height`, `spring`, `station`, `synagogue`, `talus`, `talus_down`, `toll`, `tower`, `townhall`, `tree`, `tree_broadleaf`, `tree_conifer`, `tree_mixed`, `triangulation`, `viewpoint`, `vine`, `wall_tick`, `waterfall`, `well`, `windmill`, `windturbine`

## Line decorations used (9)

`cable_support`, `crag`, `fence_tick`, `pylon`, `rail_tie`, `retaining`, `talus`, `talus_down`, `wall_tick`

## Area patterns named by the standards (6)

GRASS has no fill pattern: the generated rules emit the tint and a comment naming the
engraving the standard prescribes (`marsh`, `scree`, `sand`, ...). Draw them yourself with
`d.vect icon=` along a grid, or accept the tint and say so in the legend.

`tree_broadleaf`, `tree_conifer`, `tree_mixed`, `grass_tuft`, `vine`, `orchard`

