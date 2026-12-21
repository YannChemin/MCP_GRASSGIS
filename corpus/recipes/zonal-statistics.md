# Zonal statistics and getting tables into pandas

Per-zone summaries the reliable way: `r.univar zones=`, `r.stats.zonal`,
`v.rast.stats`, `r.quantile`, `r.stats`, and piping results to CSV/pandas
without locale or separator surprises. Verified against GRASS 8.6.0dev —
note `r.univar -g/-t` are deprecated here in favour of `format=`.

## Raster zones: r.univar -z / zones=

```bash
# One stats table for all zones at once (zones must be CELL)
r.univar map=ndvi zones=basins output=ndvi_per_basin.csv separator=comma \
         format=csv percentile=5,25,50,75,95 -e nprocs=8

# shell-style key=val output for scripting (format=shell replaces deprecated -g)
r.univar map=ndvi format=shell | grep -E "^(n|null_cells|mean|stddev)="

# Map onto the zone grid (per-zone mean as raster):
r.stats.zonal base=basins cover=ndvi method=average output=ndvi_zonal_mean
```

`r.univar zones=` gives *long* format rows per `map`×`zone` — the pandas-ready
shape. Multiple `map=a,b,zones=z` is allowed and stacks rows.

## Raster stats written back to a raster

```bash
r.stats.zonal base=zones cover=ndvi method=stddev output=ndvi_zonal_sd
r.stats.zonal base=zones cover=ndvi method=count output=cells_per_zone   # area proxy
# -c uses cover map's category labels as the summarized values
# -r writes a reclass map with statistics as category labels (quick plotting)
```

Methods: `count,sum,min,max,range,average,avedev,variance,stddev,skewness,kurtosis`
plus the `*2` population-variance variants. Note `r.stats.zonal` outputs a *raster*;
for a table use `r.univar zones=`.

## Vector zones: v.rast.stats

```bash
v.rast.stats map=catchments raster=ndvi column_prefix=ndvi \
             method=number,minimum,maximum,average,stddev,percentile percentile=90
# multiple rasters, multiple methods in one pass:
v.rast.stats -c map=catchments raster=ndvi,ndwi column_prefix=ndvi,ndwi \
             method=average,stddev
v.db.select map=catchments separator=comma format=csv file=catch_stats.csv
```

Use `-c` to continue despite existing columns when re-running (otherwise it aborts
by design — stale columns from a previous parameterization are a real hazard).
`-d` densifies thin lines/areas so line zones actually sample all crossed cells.

## Quantiles and distributions

```bash
r.quantile input=ndvi percentiles=10,50,90 bins=100000
r.quantile input=ndvi quantiles=4 file=quartiles.txt
# recode rules from quantiles -> classification map:
r.quantile -r input=ndvi quantiles=5 rules=quantile_rules.txt
r.recode input=ndvi output=ndvi_quintile rules=quantile_rules.txt

# full cross-tab of class co-occurrence (area aware with -a):
r.stats -ac input=lc_2020,lc_2025 separator=comma format=csv output=transition.csv
```

## CSV → pandas, without the usual damage

```bash
# Recommended: let modules write CSV themselves (separator=comma format=csv),
# never parse human-oriented text output
r.univar map=ndvi zones=basins format=csv separator=comma output=stats.csv

python3 - <<'EOF'
import pandas as pd
df = pd.read_csv("stats.csv")           # header row included by format=csv
wide = df.pivot(index="zone", columns="map", values="mean")
print(wide.head())
EOF
```

For vectors: `v.db.select map=... format=csv separator=comma file=out.csv` or
`db.select sql="..." format=csv`. Locales: force `LC_ALL=C` in cron/batch contexts
— decimal commas in `plain` formatted floats are the classic silent CSV killer.

## Pitfalls

- **Region wins again**: `r.univar`/`r.stats` compute over the *current region*,
  not the map extent. Quantiles of a continental map at `res=1` from a leftover
  study region measure the leftover study region. There is `-r` on `r.univar`
  (use the map's native extent+resolution) — but being explicit with `g.region` is
  reproducible; `-r` on multi-map runs with mismatched grids gives mismatched grids.
- **`r.univar -g`/`-t` are deprecated in 8.5+** (verified warnings) — use
  `format=shell|csv|json`. `json` output is the robust contract for scripts.
- **Zones must be CELL**; FCELL zone maps are rejected or silently wrong via
  `v.to.rast` truncation. `r.clump` or `r.recode` float label maps to integers first.
- **NULL zones / NULL values**: cells where *either* map is NULL are excluded and
  counted in `null_cells` — check `null_cells` per zone before trusting `mean`
  (90%-cloud zone means are not means).
- **Method semantics differ subtly**: `variance` vs `variance2` (biased vs unbiased),
  `r.stats.zonal`'s `average` on count=0 zones gives NULL not 0.
- **v.rast.stats on lines with default thin (non-densified) lines** samples only
  vertex-adjacent cells — use `-d` for streams/transects or you under-sample curves.
- **Percentile semantics**: `r.univar percentile=` requires `-e`; `r.quantile`'s
  two-pass algorithm is region-binned (`bins=`) — `bins` too small skews tails.

## Sources

- https://grass.osgeo.org/learn/tutorials/content/tutorials/time_series/time_series_query_with_vector.html
- https://grass.osgeo.org/learn/tutorials/content/tutorials/good_looking_plots/good_looking_plots_in_grass.html
- /usr/local/grass86/docs/html/r.univar.html, r.stats.zonal.html, v.rast.stats.html, r.quantile.html, r.stats.html, db.select.html
