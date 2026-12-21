# Importing vector data (v.in.ogr / v.import) and choosing raster import modes

Getting OGR/GDAL data into GRASS without silent datum, extent or topology damage.
Covers `v.in.ogr` vs `v.import`, virtual linking with GDAL/OGR VRTs, region snapping,
the `r.in.gdal` / `r.import` / `r.external` decision, and post-import topology repair
with `v.clean`. All flags below verified against GRASS 8.6.0dev.

## v.in.ogr (no reprojection) vs v.import (reproject on the fly)

`v.in.ogr` refuses (or misplaces) data whose CRS differs from the project.
Use `v.import` when the source CRS is not the project CRS — it wraps `v.in.ogr`
plus `v.proj` at the cost of an intermediate copy.

```bash
# Inspect first: never import blind
v.in.ogr -l input=/data/parcels.gpkg
v.in.ogr -j input=/data/parcels.gpkg          # projection check only, exit code tells match

# Same CRS as project: direct import
v.in.ogr input=/data/parcels.gpkg layer=parcels output=parcels snap=1e-8

# Column subset + SQL where + only polygons, lowercase column names
v.in.ogr input=/data/cadastre.shp output=cad type=area \
         columns=parcel_id,area_ha where="area_ha > 0.5" -w

# Different CRS: import with on-the-fly reprojection
v.import input=/data/roads.gpkg output=roads extent=region snap=1e-6
```

Useful `v.in.ogr` flags: `-c` skip polygon cleaning (fast, but you inherit the
source's overlapping rings), `-t` no attribute table, `-r` clip to current region,
`-2` force 2D from 3D input.

## Virtual mosaics and OGR instead of copies

GDAL/OGR virtual formats avoid duplicating data before ingest:

```bash
# Raster: VRT mosaic without copying pixels
gdalbuildvrt -input_file_list dem_tiles.txt /vsimem/dem_mosaic.vrt
r.external input=dem_tiles.vrt output=dem_link

# Vector: OGR VRT or a directory of shapefiles as one "datasource"
v.in.ogr input=/data/shp_dir output=parcels        # OGR reads a directory of .shp
# SpatiaLite / PostGIS / GeoPackage all work directly as OGR datasources:
v.in.ogr input="PG:host=db.example.org dbname=gis user=ro" layer=parcels output=parcels
```

## Region snapping before and after import

Vector import does not touch the computational region; raster ops later will crop
to whatever region is left set. Snap the region explicitly:

```bash
g.region vector=parcels align=elevation        # extent of parcels, grid of elevation
g.region -p                                     # confirm nsres == ewres where you need it
# Recommended order for mixed workflows:
g.region raster=dem res=10 align=dem
v.in.ogr input=/data/aoi.gpkg output=aoi
v.clean input=aoi output=aoi_clean tool=break,rmdangle,rmdupl,rmsa
```

`align=` keeps your grid registered even when extent comes from a vector — essential
when a DEM and derived products must share cell centers.

## Raster: r.in.gdal vs r.import vs r.external

| | copies data? | reprojects? | use when |
|---|---|---|---|
| `r.in.gdal` | yes | no (source == project CRS) | native-CRS ingest, fast, `-r` clips to region |
| `r.import`  | yes | yes (resample=...) | source CRS differs; estimate resolution `-e` first |
| `r.external`| no (link) | no | read-only use at native CRS, huge mosaics, avoid copies |

```bash
# Check first, then decide
r.in.gdal -j input=scene.tif       # projection check only
r.in.gdal  input=scene.tif output=scene band=1,2,3,4 -r memory=2000   # clip at import
r.import   input=utm_scene.tif output=scene_rs resample=bilinear \
           resolution=estimated -e        # dry-run resolution estimate
r.external input=big_mosaic.vrt output=dem_link    # zero-copy
```

## v.clean — what the tools actually fix

```bash
# Typical messy CAD/shapefile: break at crossings, snap near-duplicates,
# drop short dangles and duplicate lines
v.clean input=cad_raw output=cad_clean error=problems \
        tool=break,snap,rmdangle,rmdupl,rmsa threshold=0.01,0.01,0.01,,0.01
```

Typical tool chain: `break` (split at intersections), `snap` (threshold in map units —
this is where careless values dissolve small polygons), `rmdangle` (threshold = max
dangle length), `rmarea` (threshold = min area to delete), `rmsa` (remove small
angles at boundary/centroid level). `-c` auto-appends recommended follow-up tools.

## Pitfalls

- **Datum shifts are silent with `v.in.ogr -o` / `r.in.gdal -o`.** Override projection
  check means "I know better"; if you don't, you get data in the wrong place, not an error.
- **`v.in.ogr snap=` is map units.** `snap=1` on a lat/lon project means 1° — instant data loss
  in minutes of arc data. Use `1e-8`–`1e-6` for lat/lon, `0.001`–`0.1` for metres.
- **v.in.ogr polygon cleaning (`-c` off by default)**: import is slower but areas are valid.
  Skipping it (`-c`) with sloppy source data gives zero-area "areas" that break `v.to.rast`.
- **Region is not set by import.** A later `r.mapcalc` run uses whatever region is current —
  often the full extent of the first raster ever imported in the session. Set `g.region`
  deterministically after import (`raster=`, `align=`).
- **PERMANENT is not your scratch space.** Import into your own mapset; several users (and
  several parallel `--exec` sessions) locking/writing PERMANENT is the classic shared-server
  failure. `--overwrite` does not grant write rights to read-only mapsets.
- **`r.in.gdal` memory= is the GDAL cache, not a hard limit** — closing a 24 GB GeoTIFF with
  the default (~40 MB in old GDAL, 300 MB default in GRASS >= 7) turns a 1.5 h import into
  77 h over NFS. Set `memory=` generously (see
  [discourse: r.in.gdal cache speed-up](https://discourse.osgeo.org/t/grass-dev-significant-r-in-gdal-speed-up-predefined-300-mib-as-default-cache-size/78975)).
- **`r.external` links break when the file moves.** The cell file stores a path; on
  HPC scratch purge everything downstream silently reads NULL or fails.

## Sources

- https://grass.osgeo.org/learn/tutorials/content/tutorials/import_data/import_data.html
- https://grasswiki.osgeo.org/wiki/Unleash_the_power_of_GRASS_GIS_at_US-IALE_2017
- https://grasswiki.osgeo.org/wiki/Large_raster_data_processing
- https://grasswiki.osgeo.org/wiki/GRASS_GIS_for_ArcGIS_users
- /usr/local/grass86/docs/html/v.in.ogr.html
- /usr/local/grass86/docs/html/r.import.html, /usr/local/grass86/docs/html/r.external.html
- /usr/local/grass86/docs/html/v.clean.html
