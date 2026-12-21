# DEM ingest and repair: mosaicking, reprojection, void filling

DEM pipelines where the cost of a wrong resampling choice is a wrong slope map.
Covers `r.in.gdal`/`r.import` reprojection decisions for elevation, void filling
(`r.fillnulls`), the `r.resamp.*` family (they are not interchangeable), `r.patch`
and `r.series` mosaicking. Syntax verified on GRASS 8.6.0dev.

## Choose the import mode for elevation data

```bash
# Native CRS tiles -> gdalbuildvrt mosaic -> link or import
gdalbuildvrt -input_file_list srtm_tiles.txt srtm.vrt
r.in.gdal input=srtm.vrt output=srtm_raw memory=2000

# Foreign CRS: always r.import. For DEMs use bilinear (nearest makes terraces
# when reprojecting, wrong class of error for continuous surfaces)
r.import input=aster_gdem.tif output=aster resample=bilinear resolution=estimated

# Estimate first if you care about the resulting grid:
r.import -e input=aster_gdem.tif output=aster resample=bilinear
```

Resolution handling in `r.import`: `resolution=estimated` (default, GDAL's estimate),
`resolution=region` (current computational region grid, use `extent=region` with it),
`resolution=value resolution_value=30` (explicit, e.g. forcing SRTM 1-arcsec ≈ 30 m).

## Mosaicking and seam handling

```bash
# Simple NULL-favoured mosaic (first non-NULL input wins)
r.patch input=tile_n,tile_s,tile_e,tile_w output=dem_mosaic

# Overlapping tiles with mixed reliability: take the median of overlaps instead
r.series input=tile_n,tile_s,tile_e,tile_w output=dem_median method=median
# Prefer the finer/authoritative source first in r.patch order, then fill from coarser:
r.patch input=highres_core,srtm_fill output=dem_hybrid
```

## Void filling

SRTM voids (radar shadow/layover) and ASTER holes must be filled before any
derivative; `r.fillnulls` interpolates NULL regions from their rims (RST splines
internally = `v.surf.rst` over the hole edges):

```bash
r.fillnulls input=srtm_raw output=srtm_filled method=rst tension=40. smooth=0.1
# Small holes / thin corridors: bilinear is cheaper and doesn't overshoot
r.fillnulls input=srtm_raw output=srtm_filled method=bilinear
```

For big voids (> few km), prefer patching in an authoritative lower-resolution DEM
and treating the margin with `r.fillnulls edge=5`, or do proper 3D interpolation
from contour lines with `v.surf.rst` — pure spline fill across an entire basin
produces knife-edge artifacts on ridges.

## r.resamp.* — pick the right one

```bash
# Finer grid, interpolation (continuous surfaces): bilinear/bicubic/lanczos
r.resamp.interp input=dem output=dem_10m method=bilinear

# Coarser grid, aggregation (never interpolation! per-cell statistics)
r.resamp.stats input=dem output=dem_100m method=average
r.resamp.stats input=dem output=dem_100m_min method=minimum     # conservative DTM

# Smoothed/low-pass resampling with an analytic kernel (anti-alias before decimation)
r.resamp.filter input=dem output=dem_smooth filter=gauss radius=2

# Reinterpolation with terrain derivatives in one pass (RST, memory-hungry)
r.resamp.rst input=dem elevation=dem_rst slope=slope pcurvature=prof \
             ew_res=10 ns_res=10 tension=40.
```

There is no `r.resample` improvement policy — the (old) `r.resample` does nearest
neighbor only. For DEM downsampling use `r.resamp.stats`; for upsampling
`r.resamp.interp`. `r.resamp.rst` deserves its memory reputation: `segmax=`
(here: rows/cols overlap segmentation) and huge point counts drive RAM, not
`memory=`.

## One-tile-at-a-time mosaic for very large DEMs

When a continental DEM won't fit memory in one pass, mosaic per tile row with
`r.series file=` over accumulated lists, or use the local tiled mapcalc
(verified present in this install):

```bash
# bounded-memory median mosaic over hundreds of tiles
ls /tiles/*.vrt | sed 's/^/|/' > list_with_weights # r.series file= format: map|weight
r.series file=tile_list.txt output=dem_cat method=median
```

## Pitfalls

- **Bilinear resampling of a DEM is only safe when source == target datum.** Crossing
  WGS84 ↔ EGM96/ETRS89 vertical datums is not a resampling problem: no `r.import` fix,
  use a geoid-aware workflow (GDAL/PROJ `+vgridshift` via `gdalwarp -ct`, or
  `projinfo`-driven `cs2cs`) before slope et al. are computed.
- **Region vs resolution mismatch**: `r.resamp.interp` output extent follows current
  region — a leftover coarse region silently zooms your 1 m DTM to 30 m output.
  `g.region raster=dem_1m res=5 align=dem_1m` then run.
- **`r.fillnulls` needs NULLs, not zeroes.** If the source encodes voids as -9999,
  convert first: `r.mapcalc "dem_fixed = if(dem_raw == -9999, null(), dem_raw)"`.
  Otherwise you interpolate across -9999 cliffs and get absurd gradients.
- **`r.patch -z`** treats 0 as transparent too; with real elevation 0 cells (coastal
  plains) you will punch holes in them. Default (NULL transparency) is right for DEMs.
- **Slope from a reprojected DEM ≠ reprojected slope.** Compute derivatives in the
  DEM's native projected CRS (metre units), reproject the products afterwards.
  In lat/lon, `r.slope.aspect` accounts for latitude — fine — but `zscale=` errors
  (feet vs metres) are the classic wrong-slope cause.
- **Seams**: `r.series method=median` over 3+ overlapping tiles removes double-void
  edges; a plain `r.patch` keeps the seam visible in every curvature product.

## Sources

- https://grass.osgeo.org/learn/tutorials/content/tutorials/terrain_and_DEMs/GRASS_terrain.html
- https://grass.osgeo.org/learn/tutorials/content/tutorials/hydro_flattening/hydro_flatenning.html
- https://grasswiki.osgeo.org/wiki/Large_raster_data_processing
- /usr/local/grass86/docs/html/r.import.html
- /usr/local/grass86/docs/html/r.fillnulls.html
- /usr/local/grass86/docs/html/r.resamp.interp.html, r.resamp.stats.html, r.resamp.filter.html, r.resamp.rst.html
- /usr/local/grass86/docs/html/r.series.html, /usr/local/grass86/docs/html/r.patch.html
