# GRASS GIS recipes — index

Expert-level, runnable GRASS 8.x workflow recipes for agents and humans. Every
command verified against local GRASS 8.6.0dev (`grass --tmp-project XY --exec
<module> --help`); missing or local-only modules are called out per page. Online
companion: `ONLINE_SOURCES.md` (live tutorials, wiki, courses, blogs; 2026-12-20).

## Data in

- [import-vector-data.md](import-vector-data.md) — v.in.ogr vs v.import, OGR/GDAL
  virtual data, region snapping `align=`, r.in.gdal/r.import/r.external table, v.clean.
- [import-raster-dem.md](import-raster-dem.md) — DEM import/reprojection choices,
  mosaicking (r.patch/r.series), void filling (r.fillnulls), r.resamp.* family.
- [satellite-imagery-base.md](satellite-imagery-base.md) — Landsat i.landsat.toar +
  i.atcorr (6S), Sentinel-2 i.sentinel.*, semantic labels (r.support; no
  r.semanticlabel exists), cloud/shadow masks.
- [lidar-and_points.md](lidar-and_points.md) — point-cloud binning vs interpolation,
  class/return filters, this build's missing LAS importers, local IGN LiDAR HD
  addon `r.in.lidarhd` (~ /dev).

## Analysis

- [map-algebra.md](map-algebra.md) — r.mapcalc typing traps (integer division),
  NULL propagation, eval()/mod(), real cell addressing (no col(x,y)), seed=, r3.
- [vegetation-indices.md](vegetation-indices.md) — i.vi index list, hand-rolled
  NDVI/EVI/SAVI, local i.hyper.indices (~ /dev/i.hyper.indices), coefficient traps.
- [image-classification.md](image-classification.md) — i.cluster+i.maxlik, ML via
  r.learn.ml / r.learn.train + r.learn.predict, i.segment OBIA, r.kappa (format=json).
- [hydrology-workflows.md](hydrology-workflows.md) — r.watershed MFD vs SFD,
  r.stream.extract + r.stream.basins/order/snap, r.fill.dir/r.terraflow, flat terrain.
- [terrain-analysis.md](terrain-analysis.md) — r.slope.aspect derivatives, r.geomorphon,
  r.relief, r.horizon → r.sun chains, r.param.scale, r.volume.
- [zonal-statistics.md](zonal-statistics.md) — r.univar zones=, r.stats.zonal,
  v.rast.stats, r.quantile, r.stats crosstabs, CSV → pandas round trips.

## Time

- [time-series-tgrass.md](time-series-tgrass.md) — t.create/t.register semantics
  (absolute vs relative), t.rast.series/mapcalc/algebra/extract, t.rast.gapfill,
  the t.animate rename trap.

## Engineering

- [python-command-patterns.md](python-command-patterns.md) — grass.script call
  family, kwargs/flags, CalledModuleError, region save/restore, grass.jupyter,
  parallel --exec/--tmp-mapset sessions and GIS_LOCK.
- [batch-and-automation.md](batch-and-automation.md) — grass --exec one-liners,
  --tmp-project XY, --tmp-mapset, GRASS_BATCH_JOB legacy, cron, where nprocs= pays.
- [performance-and-bigdata.md](performance-and-bigdata.md) — region-first tuning,
  r.in.gdal cache economics, r.external zero-copy, r.tile/r.mapcalc.tiled, GDAL
  creation options, memory-hungry module table.
- [databases-sql.md](databases-sql.md) — db.* drivers and per-mapset SQLite,
  db.execute/db.select (csv/json), db.in.ogr/db.out.ogr, v.db.join and
  raster→table→vector joins, pg-driver caveat of this build.
- [visualization-and-export.md](visualization-and-export.md) — headless
  GRASS_RENDER_* rendering, d.mon png/cairo, d.rast/d.legend/d.barscale/d.text,
  r.out.png, when ps.map wins (one raster per frame).
