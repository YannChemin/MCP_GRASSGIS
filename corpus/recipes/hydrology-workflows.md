# Hydrology workflows: r.watershed, stream networks, depressions, flat terrain

Basin and stream derivation that survives audit: `r.watershed` (MFD vs SFD),
stream extraction and ordering (`r.stream.extract`, `r.stream.basins`/`r.stream.order`
— verified installed here — plus the local `r.hydro.*` model chain at `~/dev`),
depression handling with `r.fill.dir`/`r.terraflow`, and the flat-terrain flow
accumulation traps. Flags verified on GRASS 8.6.0dev.

## r.watershed — one call, everything derived consistently

```bash
g.region raster=dem res=10 align=dem

r.watershed elevation=dem threshold=1000 \
            accumulation=flow_acc drainage=flow_dir \
            basin=basins stream=streams half_basin=half_basins \
            tci=tci spi=spi slope_steepness=slope length_slope=lslope \
            memory=6000
```

- `threshold=` is **minimum basin size in cells** (also drives the stream raster):
  1000 cells at 10 m = 1 km²; pick it against a mapped stream network, not folklore.
- Default flow is **MFD** (`convergence=5`, 1–10; higher = more diffusive). `-s`
  switches to SFD/D8 — use SFD for classic Horton/Strahler stream networks and
  `r.stream.*` compatibility; MFD for wetness indices (TCI/SPI) and diffuse flow.
- `-a` keeps positive accumulation where MFD underestimates (slopes' problem areas);
  `-b` beautifies flat areas; `-m` spills to disk when RAM is short (slow but safe).
- `depression=` input accepts *real* known depressions (e.g. karst sinks, pits from
  LiDAR buildings) — this is how you tell the hydrology there is no error there.

## Stream network, ordering, basins from outlets

```bash
# Extraction with vector output in one go (core module, verified)
r.stream.extract elevation=dem accumulation=flow_acc threshold=1000 \
                 stream_raster=stream_r stream_vector=stream_v direction=stream_dir \
                 mexp=0. stream_length=3 memory=6000

# Hierarchy (addon family, installed here): Strahler/Horton/Shreve/Hack
r.stream.order stream_rast=stream_r direction=flow_dir elevation=dem \
               accumulation=flow_acc strahler=order_strahler shreve=order_shreve \
               stream_vect=stream_attrs

# Basins for arbitrary outlets (from points, coordinates, or stream cats)
r.stream.basins direction=flow_dir points=outlets basins=sub_basins -c
# or one basin for one pour point straight from drainage direction:
r.water.outlet input=flow_dir coordinates=651234.5,6861234.5 output=basin_outlet
```

`direction=` for `r.stream.*` is the **`r.watershed` drainage direction map** (not
aspect or `r.fill.dir`'s ANSWERS/AGNPS formats — those are post-hoc models). Snap
digitized outlets onto computed streams first: `r.stream.snap input=outlets
output=outlets_snapped stream_rast=stream_r radius=10` (verified present here).

## Depression handling

```bash
# Depressionless DEM + flow direction (AGNPS/ANSWERS/GRASS direction codes)
r.fill.dir input=dem output=dem_filled direction=fdir areas=problem_areas format=grass

# Massive-grid alternative with filled DEM + accumulation in one pass
r.terraflow elevation=dem filled=dem_flooded direction=tf_dir \
            accumulation=tf_acc tci=tf_tci directory=/scratch/terraflow \
            memory=4000
```

Philosophically: for hydrological *analysis* prefer **not** to carve —
`r.watershed` handles depressions internally (it knows true pits from artifacts).
Carve/fill (`r.fill.dir`) when a model *requires* a depressionless surface
(`r.terraflow`, some external 1D/2D models like the local `r.hydro.rri`/`r.hydro.hbv`
chains in `~/dev`).

## Flat terrain and flow accumulation pitfalls

Flat floodplains and polders are where D8 breaks: zero gradient → arbitrary flow
directions → braided nonsensical accumulation and broken basin nesting. Mitigations:

```bash
# 1. Let r.watershed handle flats: -b beautifies flat areas (MFD default)
r.watershed elevation=dem threshold=500 accumulation=acc_flat -b memory=6000

# 2. For SFD networks on flats, add synthetic gradient (lidar-derived micro-topo
#    preferred; epsilon-grade trick as last resort) — record it in map history:
r.mapcalc "dem_eps = dem + (row() + col()) * 1e-5"   # gentle SE tie-break slope
r.support map=dem_eps history="epsilon gradient 1e-5/row for flat-area D8 tie-breaking"
```

And validate: stream network over Landsat/SWBD backdrop (`d.vect stream_v` on
`d.rast` satellite mosaics), accumulation at gauges
(`r.what map=flow_acc coordinates=...`) against known upstream areas.

## Pitfalls

- **Threshold/cell-size coupling.** Halving resolution quadruples cells per basin:
  `threshold=1000` at 30 m ≠ at 10 m streams. Recompute threshold as
  `area_km2 / (ewres*nsres/1e6)` in your scripts; never hardcode across projects.
- **`r.watershed drainage=` direction codes are a private encoding** shared with
  `r.water.outlet` and `r.stream.*`; do NOT feed it `r.fill.dir format=grass`
  output or aspect — silently wrong basins, no error.
- **Masking before watershed changes results drastically** (`r.mask` intercepts
  `r.watershed` input) and is invisible to casual inspection. Remove masks
  (`r.mask -r`) before hydrological runs; check for one with
  `g.list type=raster pattern=MASK mapset=.` if unsure.
- **MFD vs SFD comparison**: accumulation magnitudes are not comparable between
  modes; stream *density* can be 2–3× different on the same DEM. Fix one mode per
  product line and document it.
- **Vertical units/zscale**: a DEM in feet... `r.watershed` takes elevation
  differences relative to horizontal map units for slope lengths — with
  lat/lon projects and degree-based DEMs slope lengths become fantasy.
  Reproject to a metric CRS for anything length-related.
- **Memory**: `r.watershed` is a whole-map algorithm — `memory=` is real. Continental
  10 m runs need `--exec` on a fat node or `-m` disk swap (multiplied runtime).
  The local `r.watershed.opencl` (GPU, present here) is a drop-in for big DEMs but
  outputs only accumulation/drainage/stream/basin.

## Sources

- https://grasswiki.osgeo.org/wiki/Creating_watersheds
- https://grasswiki.osgeo.org/wiki/R.stream.*_modules
- https://grasswiki.osgeo.org/wiki/Category:Hydrology
- https://workshop.isnew.info/nsf-pose-2025-r.topmodel/
- https://grass.osgeo.org/learn/tutorials/content/tutorials/parallelization/SIMWE_parallelization.html
- /usr/local/grass86/docs/html/r.watershed.html, r.stream.extract.html, r.fill.dir.html, r.terraflow.html, r.water.outlet.html
- Local: /home/yann/dev/r.hydro.hbv* , /home/yann/dev/r.hydro.rri (model chains consuming these outputs)
