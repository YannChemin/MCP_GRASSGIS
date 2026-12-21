# Terrain analysis: slope/aspect, curvatures, geomorphons, horizons, solar radiation

Derivatives and irradiation from DEMs: `r.slope.aspect` (with its partial-derivative
outputs), `r.geomorphon` landform classification, `r.relief`, `r.horizon` → `r.sun`
solar radiation chains, `r.param.scale` morphometry, and volume accounting with
`r.volume`. All signatures verified on GRASS 8.6.0dev.

## Slope, aspect and curvature family

```bash
g.region raster=dem align=dem

r.slope.aspect elevation=dem zscale=1.0 format=degrees precision=FCELL \
               slope=slope aspect=aspect \
               pcurvature=prof_curv tcurvature=tang_curv \
               dx=fx dy=fy dxx=fxx dyy=fyy dxy=fxy nprocs=8
```

- Output is Horn's 3×3 by default. `pcurvature`/`tcurvature` come from the same
  finite differences — compute them in the same pass as slope (cheap) rather than
  with a second module later (likely on a different grid!).
- `-n` gives aspect as azimuth degrees clockwise from north with flat = -9999
  (default is CCW from east, flat = 0) — knowing which convention you are in is
  half the solar-model debugging.
- `zscale=` converts vertical units to horizontal (0.3048 for a feet DEM in a meter
  project). Wrong `zscale` scales slopes and everything downstream.
- `-e` computes values at edges/NULL-adjacent cells (else those are NULL).
- For curvature derived at *scale* (real landform curvature, not 3×3 pixel noise),
  use `r.param.scale size=... method=profc|planc` or `r.resamp.rst` derivatives.

## Landforms: r.geomorphon

```bash
r.geomorphon elevation=dem search=30 skip=5 flat=1. dist=0. \
             forms=geomorphons ternary=patterns range=relief_range \
             intensity=rel_intensity exposition=exposition
```

Scale is everything: `search` (outer radius, in cells or meters with `-m`) should
match the landform size of interest (5–10 cells for field-scale, `search=50 -m`
for valley/ridge scale). `-e` extends the 10-class form set with correction.
The `ternary=` output is the real information density (27 patterns) if the 10
`forms=` classes are too coarse for your classifier.

## Shaded relief

```bash
r.relief input=dem output=hillshade altitude=30 azimuth=270 zscale=1
# vertical exaggeration for visualization only:
r.relief input=dem output=hillshade_x2 zscale=2
```

Never feed a z-exaggerated hillshade into `r.his` colour drapes meant to represent
real geometry; exaggerate for the figure, keep the numbers flat.

## Horizons and solar radiation

```bash
# multidirectional horizon in 15-degree steps (basename -> horizon_000 ... )
r.horizon elevation=dem output=horizon step=15. start=0. end=360. maxdistance=20000 \
          bufferzone=500 nprocs=8

# per-point horizon profile (used for site assessment, JSON or plain):
r.horizon elevation=dem coordinates=651234,6861234 distance=1. format=plain file=profile.txt
```

Then feed horizons to `r.sun` for a big speedup and terrain-shadow-correct irradiation:

```bash
# Mode 2: daily sums (Wh/m2/day), day-of-year; horizon via basename + step
r.sun -m elevation=dem slope=slope aspect=aspect linke=2.5 albedo=0.2 \
      horizon_basename=horizon horizon_step=15. \
      beam_rad=beam diff_rad=diff refl_rad=refl glob_rad=global insol_time=insol \
      day=172 step=0.5 nprocs=8 npartitions=4

# Mode 1: instantaneous (W/m2) at a civil time
r.sun elevation=dem slope=slope aspect=aspect \
      beam_rad=beam_t diff_rad=diff_t time=10.5 day=172
```

For PV-style runs swap terrain slope/aspect for panel tilt/azimuth via
`slope_value=`/`aspect_value=` (aspect_value=270 is due south — note the model's
compass convention). `linke=` and `albedo=` accept rasters (seasonal turbidity,
burn-scar albedo).

## Morphometry and volumes

```bash
r.param.scale input=dem output=feature method=feature size=15 exponent=0.5
r.param.scale input=dem output=long_curv method=longc size=15

# Cut/fill or per-object volume (clumps of equal value if clump= omitted... use clump)
r.clump input=zones output=zones_clump
r.volume input=dem clump=zones_clump output=volumes.csv format=csv
```

## Pitfalls

- **Curvature units are 1/map-unit and noise-dominated at fine resolution.** A 1 m
  DEM curvature map at 1 m resolution is mostly micro-roughness. Smooth or use
  `r.param.scale` with a window matching the process scale.
- **Aspect at flat cells**: default flat=0° (= east!) lies. Use `-n` (flat=-9999)
  or mask `slope < min_slope` before any aspect statistics (circular statistics on
  garbage flats scatter wildly).
- **r.sun + lat/lon**: `lat=`/`long=` input rasters only matter for large lat/lon
  extents; in projected projects coordinates are converted internally. But if the
  project has *no* projection (XY), `r.sun` output is meaningless — always compute
  in a real CRS.
- **Horizon buffers**: `r.horizon`/`r.sun` read DEM beyond the current region for
  shadowing only if `bufferzone=`/`*_buff=` requests it. Regional runs without a
  buffer underestimate morning/evening shading from the neighboring terrain —
  classic edge-effect arcs in the irradiation map.
- **`r.sun` is embarrassingly parallel but OpenMP builds can misbehave** (known
  issues; check output invariance when raising `nprocs`). `npartitions=memory`
  splits vertically if RAM is tight.
- **`r.volume` semantics**: without `clump=` the whole region is one clump and the
  "volume" is sum * cell_area * — which is what you want for a DEM above datum
  (`r.mapcalc "above = if(dem > datum, dem - datum, null())"` first), not otherwise.

## Sources

- https://grass.osgeo.org/learn/tutorials/content/tutorials/terrain_and_DEMs/GRASS_terrain.html
- https://grass.osgeo.org/learn/tutorials/content/tutorials/terrain_and_DEMs/GRASS_terrain_pt.html
- https://grass.osgeo.org/learn/tutorials/content/tutorials/viewshed/visibility_analysis.html
- https://grasswiki.osgeo.org/wiki/GRASS_GIS_Performance (parallel modules section)
- /usr/local/grass86/docs/html/r.slope.aspect.html, r.geomorphon.html, r.relief.html, r.horizon.html, r.sun.html, r.param.scale.html, r.volume.html
