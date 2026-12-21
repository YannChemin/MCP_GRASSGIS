# LiDAR and point clouds: binned rasters, class/return filters, IGN LiDAR HD

Point-cloud → raster truths in GRASS 8: the canonical tools `r.in.lidar`/`v.in.lidar`
and their PDAL successors `r.in.pdal`/`v.in.pdal` are **not compiled in this local
install** (verified), so this recipe gives the portable fallbacks (`r.in.xyz`,
`v.in.ascii`, PDAL CLI) and the local workflow `r.in.lidarhd` (source
`~/dev/r.in.lidarhd`, installed here) for French IGN LiDAR HD derived products.

## Availability matrix on this machine (verified with --help)

| need | canonical | here |
|---|---|---|
| LAS/LAZ → raster binning | `r.in.pdal` (PDAL) / `r.in.lidar` (libLAS, GRASS 7) | **missing** → PDAL CLI + `r.in.xyz`, or `g.extension r.in.pdal` if the base lib has PDAL |
| LAS/LAZ → vector points | `v.in.pdal` / `v.in.lidar` | **missing** → PDAL CLI → `v.in.ascii`/`v.in.ogr` |
| ASCII xyz → raster binning | `r.in.xyz` | works |
| IGN LiDAR HD MNT/MNS/MNH mosaics | — | `r.in.lidarhd` (local addon) |

```bash
# Check before promising capability in a pipeline:
for m in r.in.pdal v.in.pdal r.in.lidar v.in.lidar; do
  command -v $m >/dev/null && echo "$m OK" || echo "$m MISSING"
done
```

## DEM/DSM by binning (the fast, scalable way)

```bash
# First scan the cloud for its extent, then lock the grid, then bin:
r.in.xyz input=ground.xyz separator=comma method=mean output=dem_scan -s -g
g.region n=... s=... e=... w=... res=0.5

r.in.xyz  input=ground.xyz  separator=comma x=1 y=2 z=3 output=dem method=mean
r.in.xyz  input=firstret.xyz separator=comma x=1 y=2 z=3 output=dsm method=max
r.mapcalc "chm = if(isnull(dem), null(), dsm - dem)"

# Density & noise products from the same pass:
r.in.xyz input=ground.xyz separator=comma x=1 y=2 z=3 output=n_per_cell method=n
```

`method=` (verified): `n,min,max,range,sum,mean,stddev,variance,coeff_var,median,
percentile,skewness,trimmean`, with `percentile=`, `pth=`, `trim=` modifiers.
`min` is a free noise filter (premature hits are high); `max` is first-return DSM
(proxy) height; `range` ≈ crude canopy height per cell.

With PDAL CLI available, keep the LAS compressed and filter before binning:

```bash
# ground-only xyz stream (ASPRS class 2, last returns) into GRASS:
pdal translate ground.laz ground.csv \
  --filters.ferry --filters.range=Classification==2 --writers.gdal 2>/dev/null || \
pdal pipeline ground_pipeline.json    # filters: range (Classification), ferry, merge
```

TODO verify: exact PDAL pipeline JSON on a machine with PDAL installed (the GRASS
side above, `r.in.xyz`, is verified; the PDAL flags are the unverified surface).

## Class and return filters (semantics from r.in.pdal's manual, which documents them)

- `class_filter=2,9` keeps ASPRS ground + water (2=ground, 9=water, 6=building…).
- `return_filter=first|mid|last` — first→DSM-ish, last→DTM-ish where returns exist.
- `zrange=min,max` outlier clip *after* `base_raster` height reference — powerful for
  normalising flight strips with differing ellipsoidal heights.
- Decimation: `v.in.pdal`-style point skipping is "keep every Nth" upstream (PDAL
  `filters.sample`); for raster binning decimate by *resolution choice*, not by points.
- Mind the region-boundary rule (documented for the PDAL/r.in.lidar family): points
  on the **south/east region bounds are excluded**; grow with `g.region s=s-0.000001`
  style nudges for exact-edge tilings.

## Vector route for sparse/large-extent clouds

```bash
# Massive point import: skip topology+table, clip to region
v.in.ascii input=cloud.xyz output=cloud format=point separator=comma \
           x=1 y=2 z=3 -z -b -t -r
# then either interpolate...
v.surf.rst input=cloud zcolumn=value output=dem_rst slope=slope_rst tension=40.
# or bin per polygon/patch with v.vect.stats (add-on) / v.rast.stats round trips
```

The three-stage classical filtering chain `v.lidar.edgedetection` →
`v.lidar.growing` → `v.lidar.correction` (then `v.surf.rst`) still exists for
building/ground separation — expect parameter calibration work.

## French Copernicus/IGN LiDAR HD workflow (local, real example)

`r.in.lidarhd` (verified installed; docs `~/dev/r.in.lidarhd/r.in.lidarhd.md`)
downloads IGN *Géoplateforme* LiDAR HD GeoTIFF tiles (MNT=DTM, MNS=DSM, MNH=CHM),
masks to the current region, caches tiles under `$HOME/RSDATA/LidarHD` by default,
gdalbuildvrt-mosaics and `r.import`s (reprojecting if the project isn't EPSG:2154):

```bash
g.region n=6861000 s=6860000 e=650000 w=649000 res=0.5
r.in.lidarhd -l output=dummy type=mnt          # list intersecting tiles first
r.in.lidarhd output=mnt_lidarhd type=mnt       # DTM  (0.5 m native)
r.in.lidarhd output=mns_lidarhd type=mns resolution=value resolution_value=1
r.mapcalc "mnh = mns_lidarhd - mnt_lidarhd"    # or type=mnh where published
```

Related local material: `~/dev/lidarhd2DSM` — a spec for building DSM workflows
against the Géoplateforme WFS tile-index API
(`https://data.geopf.fr/wfs/ows?...&typename=IGNF_LIDAR-HD_METADONNEE:metadata`).
Metropolitan France only; the tile cache is never cleaned — budget disk.

## Pitfalls

- **Binning ≠ interpolation.** `method=mean` DEMs over forest have canopy bias where
  only canopy returns hit the cell; ground-class-filtered `min`/`mean` plus void
  filling (`r.fillnulls`) is the honest DTM recipe. State which you used.
- **Ellipsoidal vs orthometric heights**: LAS Z is often ellipsoidal (GRS80); your
  DEM needs geoid orthometric. No import module fixes this — apply a geoid model
  (`pdal` transformation stage or `gdalwarp -ct` with a `+geoidgrids` pipeline).
- **Resolution vs point density**: cells with `method=mean` on a 2 pts/m² cloud at
  0.5 m are single-point or empty — `method=n` first and mask `n < 3`.
- **LAS CRS metadata ≠ project CRS**: the importers test CRS only if the LAS has
  GeoTIFF/VLR keys (often absent in vendor deliveries). Wrong-CRS imports fail the
  test loudly — good; *missing* CRS tests pass silently with garbage alignment.
- **Memory in vector form**: millions of points as `v.in.ascii` with topology+table
  will OOM; the `-bt` flags are mandatory above ~10⁶ points.
- **This build lacks the LAS importers** — pipelines copied from the wiki's LIDAR
  page (which assumes `r.in.lidar`) will fail at step 1; either
  `g.extension extension=r.in.pdal` on a PDAL-enabled system or keep the PDAL CLI +
  `r.in.xyz` path, which is slower but dependency-free.

## Sources

- https://grasswiki.osgeo.org/wiki/LIDAR
- https://grasswiki.osgeo.org/wiki/Processing_lidar_and_UAV_point_clouds_in_GRASS_GIS_(workshop_at_FOSS4G_Boston_2017)
- https://grass.osgeo.org/grass-stable/manuals/r.in.pdal.html (filter/stat semantics)
- https://grass.osgeo.org/grass-stable/manuals/v.in.pdal.html
- https://grass.osgeo.org/grass-stable/manuals/topic_LIDAR.html
- https://training.gismentors.cz/grass-gis-workshop-jena/units/18.html
- Local: /home/yann/dev/r.in.lidarhd/r.in.lidarhd.md, /home/yann/dev/lidarhd2DSM/instructions.txt
