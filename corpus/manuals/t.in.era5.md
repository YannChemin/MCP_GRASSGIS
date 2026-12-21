<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.in.era5*** - Imports ERA5-Land (falling back to plain ERA5, by default via the public ARCO-ERA5 Google Cloud archive) daily climate variables as one space-time raster dataset per variable.

## KEYWORDS

[temporal](temporal.html), [import](topic_import.html), [climate](keywords.html#climate), [hydrology](keywords.html#hydrology)

## SYNOPSIS

<div id="name">

**t.in.era5**  

</div>

**t.in.era5 --help**  

<div id="synopsis">

**t.in.era5** \[-**ecmh**\] **variables**=*string*\[,*string*,...\] \[**pressure_levels**=*integer*\[,*integer*,...\]\] **start**=*string* **end**=*string* \[**area**=*north,west,south,east*\] **output_prefix**=*string* \[**cache_dir**=*name*\] \[**arco_world_cache**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-e**  
Force plain ERA5 for every variable (skip the ERA5-Land attempt entirely)

**-c**  
Use the CDS API instead of ARCO-ERA5 (Google Cloud) for the plain-ERA5 tier -- requires a working ~/.cdsapirc for that tier too; by default that tier reads the public, no-login ARCO-ERA5 Zarr archive instead

**-m**  
Monthly means instead of daily -- one raster per calendar month, read from the CDS monthly-means products (reanalysis-era5-land-monthly-means, reanalysis-era5-single-levels-monthly-means and reanalysis-era5-pressure-levels-monthly-means). Needs a working ~/.cdsapirc. This is the only mode that supports pressure levels: ARCO-ERA5 stores pressure-level data in whole-globe all-37-level chunks of about 154 MB per single hour, so neither an area nor a level subset reduces what must be transferred, which makes any multi-year pressure-level request impractical there. Accumulated fields come back as the monthly mean of the daily total, which is how ECMWF publishes them

**-h**  
Hourly output instead of daily -- one raster per hour (~24x more STRDS maps for the same period, budget cache space and t.register time accordingly). Supported by every source tier (ERA5-Land raw-hourly, ARCO-ERA5, and plain-ERA5 raw-hourly via CDS); accumulated fields (precipitation, potential_evaporation, solar_radiation, snowfall) are correctly de-accumulated to genuine per-hour amounts, not just relabeled daily totals -- see NOTES in t.in.era5.md for each source's forecast-cycle reset schedule

**--help**  
Print usage summary

**--verbose**  
Verbose module output

**--quiet**  
Quiet module output

**--ui**  
Force launching GUI dialog

</div>

<div id="parameters">

### Parameters:

**variables**=*string\[,*string*,...\]* **\[required\]**  
Climate variables to import, one STRDS per variable (named \<output_prefix\>\_\<variable\>); the \*\_pl variables are on pressure levels and need pressure_levels= (one STRDS per variable and level)

Options: *precipitation, temperature, temperature_min, temperature_max, dewpoint_temperature, potential_evaporation, solar_radiation, wind_u, wind_v, surface_pressure, snowfall, mean_sea_level_pressure, snow_depth, snowmelt, latent_heat_flux, net_solar_radiation, net_thermal_radiation, clear_sky_solar_radiation, land_sea_mask, soil_type, surface_geopotential, convective_snowfall_rate, soil_water_1, soil_water_2, soil_water_3, soil_water_4, soil_temperature_1, soil_temperature_2, soil_temperature_3, soil_temperature_4, geopotential_pl, temperature_pl, wind_u_pl, wind_v_pl, specific_humidity_pl*

**pressure_levels**=*integer\[,*integer*,...\]*  
Pressure levels in hPa for the \*\_pl variables; each becomes its own STRDS named \<output_prefix\>\_\<variable\>\_\<level\>. Required with any \*\_pl variable, ignored otherwise

Options: *1, 2, 3, 5, 7, 10, 20, 30, 50, 70, 100, 125, 150, 175, 200, 225, 250, 300, 350, 400, 450, 500, 550, 600, 650, 700, 750, 775, 800, 825, 850, 875, 900, 925, 950, 975, 1000*

**start**=*string* **\[required\]**  
Start date, YYYY-MM-DD

**end**=*string* **\[required\]**  
End date, YYYY-MM-DD (inclusive)

**area**=*north,west,south,east*  
Bounding box in WGS84 degrees (north,west,south,east); default derived from the current region

**output_prefix**=*string* **\[required\]**  
STRDS name prefix; each variable becomes \<output_prefix\>\_\<variable\>

Default: *era5*

**cache_dir**=*name*  
Directory to cache downloaded NetCDF files in (default a temporary, run-scoped directory -- pass a persistent path to avoid re-downloading on repeat runs)

**arco_world_cache**=*name*  
Directory to permanently cache full-world ARCO-ERA5 monthly data in, reused across every future run regardless of area/output_prefix (default \$HOME/RSDATA/ERA5World) -- ARCO-ERA5 downloads a whole-globe chunk per hour touched no matter how small the requested area is, so keeping the whole globe instead of discarding it costs nothing extra and means that time period is never fetched from Google Cloud again for any region

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#arco-era5-(google-cloud)-source" class="toc">ARCO-ERA5 (Google Cloud) SOURCE</a>
  - <a href="#cost/performance:-whole-globe-per-hour-chunking,-and-the-world-cache" class="toc">Cost/performance: whole-globe-per-hour chunking, and the world cache</a>
  - <a href="#data-freshness:-final-vs.-preliminary-(era5t),-and-the-cds-gap-fill" class="toc">Data freshness: final vs. preliminary (ERA5T), and the CDS gap-fill</a>
- <a href="#hourly-output-(-h)" class="toc">HOURLY OUTPUT (-h)</a>
  - <a href="#per-source-tier-support" class="toc">Per-source-tier support</a>
- <a href="#monthly-means-(-m)" class="toc">MONTHLY MEANS (-m)</a>
- <a href="#pressure-levels" class="toc">PRESSURE LEVELS</a>
  - <a href="#why-pressure-levels-need--m" class="toc">Why pressure levels need -m</a>
- <a href="#variables" class="toc">VARIABLES</a>
  - <a href="#pressure-level-variables" class="toc">Pressure-level variables</a>
- <a href="#cds-account-setup" class="toc">CDS ACCOUNT SETUP</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*t.in.era5* downloads one or more daily climate variables and imports each as its own STRDS (`<output_prefix>_<variable>`), ready to feed [r.hydro.hbv.forcing](r.hydro.hbv.forcing.html) (which reduces a STRDS to a per-basin table for [r.hydro.hbv](r.hydro.hbv.html)), or any other temporal GRASS workflow.

For each variable, **ERA5-Land** (~9km grid, generally preferable for land applications) is tried first via the Copernicus Climate Data Store (CDS); if that fails for a given month (explicit CDS error, no `~/.cdsapirc` configured, network issue, or a genuine coverage gap), the module automatically falls back to **plain ERA5** (~31km grid, longer historical record) for that month only -- other months/ variables are unaffected. By default that fallback tier is read straight from the public [ARCO-ERA5](#arco-era5-google-cloud-source) Google Cloud archive (no CDS account needed at all for it); pass **-c** to use CDS's own plain-ERA5 product there instead.

One CDS quirk drives part of the ERA5-Land fallback even when ERA5-Land data actually exists: the `derived-era5-land-daily-statistics` product used for "instantaneous" variables (temperature, wind, pressure, ...) explicitly refuses to compute daily statistics for *accumulated* variables (precipitation, potential evaporation, solar radiation, snowfall). For those, *t.in.era5* requests raw hourly `reanalysis-era5-land` data instead and sums it to a daily total itself -- still ERA5-Land, just via a different CDS product -- before falling back to the plain-ERA5 tier only if that also fails.

Requests are chunked per (variable, year, month), so a single failure doesn't force re-fetching a whole multi-year request, and repeat runs against the same **cache_dir** reuse already-downloaded months instead of re-downloading them.

## <span id="arco-era5-(google-cloud)-source"></span><span id="arco-era5-google-cloud-source"></span>ARCO-ERA5 (Google Cloud) SOURCE

By default, the plain-ERA5 fallback tier is read directly from [ARCO-ERA5](https://github.com/google-research/arco-era5), a public, anonymous-access Zarr mirror of ERA5 on Google Cloud Storage (`gs://gcp-public-data-arco-era5`), via `xarray`/`zarr`/`gcsfs` instead of a CDS request. This needs no CDS account for that tier and sidesteps the CDS download queue entirely, but ARCO-ERA5 only ever provides plain ERA5 (~31km grid) -- it has no ERA5-Land counterpart. ERA5-Land is still tried first via CDS unless **-e** is also given; **-e** alone (without **-c**) means *t.in.era5* never contacts CDS at all, needing no CDS account whatsoever. Pass **-c** to use CDS's own plain-ERA5 product for that tier instead (needs `~/.cdsapirc`).

*t.in.era5* opens the store with `xarray.open_zarr(..., chunks=None, storage_options=dict(token="anon"))` -- matching [Google's own arco-era5 usage examples](https://github.com/google-research/arco-era5) for this exact dataset, and confirmed in practice to be both simpler (no `dask` dependency at all) and faster than `chunks="auto"`, which only adds a dask-array layer that regroups the store's own chunks without reducing what gets transferred.

ARCO-ERA5 is an unmodified GRIB-to-Zarr conversion of the raw archive, so accumulated variables (precipitation, potential evaporation, solar radiation, snowfall) are still in ECMWF's raw forecast-accumulation form and are de-accumulated locally to daily totals, following ECMWF's published conversion guidance for these fields. This is a different correction than the one applied to ERA5-Land's raw hourly data (see above) -- do not assume the two behave the same way.

Reading ARCO-ERA5 requires the `gcsfs` and `zarr` Python packages in addition to `xarray`/`netCDF4`. `make venv` (see the Makefile) builds a dedicated virtualenv with all of these under the installed addon's own `etc/t.in.era5/venv`, which *t.in.era5.py* detects and uses automatically -- no manual `pip install` needed, and none is attempted against GRASS's own Python installation (which a plain `pip install` often can't touch anyway, blocked by PEP 668's externally-managed-environment guard on modern Debian/Ubuntu).

### <span id="cost/performance:-whole-globe-per-hour-chunking,-and-the-world-cache">Cost/performance: whole-globe-per-hour chunking, and the world cache</span>

Per arco-era5's own README, the `ar/full_37-1h-0p25deg-chunk-1.zarr-v3` array this module reads is chunked `{"time": 1, "latitude": 721, "longitude": 1440}` -- **one Zarr chunk per hour, spanning the entire globe** (confirmed directly against the store's chunk metadata: ~4.15 MB uncompressed, ~1.7-1.9 MB compressed per hourly chunk for a 2D surface field). There is no bounding box small enough to avoid downloading and decompressing that whole-globe chunk for every hour touched -- **area** only trims what's *kept* after each hourly chunk is already in memory, not what gets *transferred*. A full calendar month is ~720-745 such chunks, so budget roughly **1.2-1.3 GB transferred per accumulated variable per month** the *first* time that (variable, year, month) is ever requested.

Since keeping the whole globe costs nothing beyond what a bbox-only fetch already pays for, *t.in.era5* does exactly that: every ARCO-ERA5 fetch is cached permanently, at full world coverage, under **arco_world_cache** (default `$HOME/RSDATA/ERA5World`), keyed only by (variable, reduction, year, month) -- deliberately independent of **area**, **output_prefix**, or which run asked for it. The very first request for a given (variable, month) anywhere in the world pays the full download; every later request for that same (variable, month) -- for *any* region, *any* project, *any* future run -- is served from that local file with no network access at all. Confirmed in practice: a second fetch for a different continent's bounding box, same month, dropped from ~82s to ~0.05s. This directory grows over time by design (each cached month is a genuine, reusable slice of world coverage, compressed to a few MB per variable per month for typical fields) and is never pruned automatically -- treat it as a small, permanent local ERA5 mirror you're building up, and manage its size yourself if that ever matters. A handful of days for a brand-new month is still fast (a few minutes, paid once); only a large historical multi-month backfill of variables/months never requested before is slow, and even then only once -- for a true first-time bulk historical load, **-c** (CDS, which subsets server-side and so is cheaper per single request but never builds up a reusable local archive) may still be preferable.

#### Estimated arco_world_cache disk usage

Every cached month/variable is a full 721x1440 (0.25 deg) daily-resolution global field, ~126 MB uncompressed, compressed to roughly **60-65 MB** (measured: a real cached month of daily-mean temperature came to 63.5 MB against a 124.6 MB uncompressed baseline, ~51% -- precipitation and potential evaporation are accumulated fields with large near-zero areas and should compress at least as well, likely somewhat better). For `precipitation`, `temperature`, and `potential_evaporation` over a 2021-2026 span (72 months if requesting through end of 2026 -- note ARCO itself only has data up to `valid_time_stop_era5t`, currently a few months behind "now", so fewer months will actually exist on disk until requested after ARCO catches up):

|                                                    | per variable | x 3 variables |
|----------------------------------------------------|--------------|---------------|
| 72 months                                          | ~4.6 GB      | **~14 GB**    |
| 65 months (roughly what's available as of writing) | ~4.2 GB      | **~13 GB**    |

Requesting `temperature_min`/`temperature_max` in addition to `temperature` adds separate cache entries each of comparable size (same underlying hourly source, but cached per daily reduction -- mean, min, max are each their own file), roughly tripling the temperature share of this estimate if all three are used.

### <span id="data-freshness:-final-vs.-preliminary-(era5t),-and-the-cds-gap-fill">Data freshness: final vs. preliminary (ERA5T), and the CDS gap-fill</span>

ARCO-ERA5 itself tracks two coverage boundaries in the store's own metadata (`ds.attrs`, confirmed via a live read): `valid_time_stop` (final, stable ERA5 -- permanent, never revised) and `valid_time_stop_era5t` (preliminary ERA5T -- available sooner, but **silently revised in place** once the final ERA5 ships for that period, typically ~3 months later). A snapshot at time of writing: `valid_time_stop=2026-04-30`, `valid_time_stop_era5t=2026-08-17`.

*t.in.era5* checks these on every month it fetches from ARCO-ERA5, and caches accordingly:

- **Final** (within `valid_time_stop`): cached as `<var>_<reduction>_<year><month>.nc` -- trusted forever once cached, no re-check on later hits (final data never changes, so there's nothing to gain by re-touching ARCO for it).
- **ERA5T / preliminary** (beyond `valid_time_stop` but within `valid_time_stop_era5t`): cached separately, as `<var>_<reduction>_<year><month>_era5t.nc` -- this data is real and usable now, but is *not* guaranteed to be the exact values that will eventually be archived once ARCO ingests the final release for that month. Kept apart so a cache hit never silently serves stale-but-still-present-on-disk provisional data as if it were final: every `_era5t` cache hit re-checks ARCO's own `valid_time_stop` (cheap -- metadata only, no data re-fetch), and once the final release has landed, *t.in.era5* automatically fetches and caches the real final month and **deletes the superseded `_era5t` file** -- no stale provisional data left behind for good cleaning practice, and no manual cleanup needed.
- **Not yet ingested at all** (beyond `valid_time_stop_era5t`): ARCO-ERA5 has nothing for this month yet -- not even provisionally. In this case *t.in.era5* automatically falls back to the CDS API for that one month only (needs `~/.cdsapirc`; a warning is printed), so the run still completes instead of silently producing a gap. **Is this the same data ARCO will eventually have for that month?** Not verifiably -- CDS and ARCO are independent pipelines (CDS's own ERA5T is itself provisional and can differ in fine detail from what ARCO eventually ingests), so this CDS-sourced fallback is cached under yet another distinct name (`<year><month>_arco_gap_cds.nc`, in the per-run **cache_dir**, *not* the permanent world cache) rather than being trusted as equivalent to genuine ARCO data. It is never reused as a substitute once ARCO does ingest that month -- a later run will fetch and cache the real ARCO version normally.

## <span id="hourly-output-(-h)"></span><span id="hourly-output--h"></span>HOURLY OUTPUT (-h)

By default *t.in.era5* reduces everything to one raster per day. Pass **-h** to instead get one raster per HOUR -- the raw temporal resolution ERA5(-Land) is actually observed/forecast at, before any daily reduction. This roughly **multiplies the number of STRDS maps by 24** for the same date range: budget cache disk space, `t.register` time, and downstream processing accordingly. A 3-month hourly pull is already ~2160 maps per variable, versus ~90 for the same period daily.

Accumulated fields (`precipitation`, `potential_evaporation`, `solar_radiation`, `snowfall`) are correctly **de-accumulated** to genuine per-hour amounts, not just relabeled daily totals split evenly -- ECMWF's raw archive stores these as running totals since a periodic reset, not as hourly increments, so getting this right means differencing consecutive raw readings and special-casing the reset hour itself (which is already a genuine 1-hour amount, not a diff). Two DIFFERENT reset schedules are involved, handled separately and correctly for each source:

- **ERA5-Land** (`reanalysis-era5-land`, already used by the daily path for accumulated variables too): a single reset per calendar day, at 01 UTC.
- **ARCO-ERA5 and plain-ERA5's own raw hourly CDS product**: two 12h forecast cycles per day, based at 06 and 18 UTC (first genuine, non-diffed hour at 07 and 19 UTC respectively). Confirmed the same schedule applies to both: ARCO-ERA5 is an unmodified Zarr mirror of this exact same raw ERA5 archive, not a separately-behaving product (see [ARCO-ERA5 SOURCE](#arco-era5-google-cloud-source) above), so plain-ERA5's raw hourly CDS product (`reanalysis-era5-single-levels`) reuses the identical `ECMWF_CYCLE_RESET_HOURS = {7, 19}` de-accumulation, not a separately-derived schedule.

### <span id="per-source-tier-support">Per-source-tier support</span>

| tier                                                                                  | hourly output | notes                                                                                                                                                                                                                |
|---------------------------------------------------------------------------------------|---------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ERA5-Land (default, tried first)                                                      | **yes**       | via the same raw-hourly `reanalysis-era5-land` product the daily path already uses for accumulated variables -- in **-h** mode it's used for ALL variables, not just accumulated ones                                |
| ARCO-ERA5 (default fallback tier)                                                     | **yes**       | genuinely hour-native at the Zarr store level; see [ARCO-ERA5 SOURCE](#arco-era5-google-cloud-source) above                                                                                                          |
| plain ERA5 via CDS (**-c** fallback tier, and the one-month ARCO-unavailable stopgap) | **yes**       | via `fetch_era5_raw_hourly()` against CDS's raw `reanalysis-era5-single-levels` product (not `fetch_era5()`'s daily-statistics product, which has no hourly output) -- see the request-schema difference noted below |

All three source tiers now support **-h**.

**One real, non-obvious request-schema difference found while implementing the plain-ERA5 raw-hourly fetch**: unlike `reanalysis-era5-land` (no ensemble/product-type concept at all), `reanalysis-era5-single-levels` is part of the same "single-levels" product family as `fetch_era5()`'s derived-daily-statistics product, and CDS's schema for that family requires an explicit `product_type: "reanalysis"` request key (distinguishing the deterministic reanalysis from CDS's separate ensemble-member products for the same physical field). `fetch_era5_raw_hourly()` carries this key, mirroring `fetch_era5()`'s own existing single-levels request; `fetch_era5land_raw_hourly()` correctly does NOT, since ERA5-Land has no such family/product-type distinction to make.

## <span id="monthly-means-(-m)"></span><span id="monthly-means--m"></span>MONTHLY MEANS (-m)

With **-m** the module reads the CDS monthly-means products instead of reducing daily or hourly data locally, and writes one raster per calendar month, stamped on the first of the month.

Three collections are used, chosen per variable:

| variable kind            | CDS collection                                  |
|--------------------------|-------------------------------------------------|
| pressure-level (`*_pl`)  | `reanalysis-era5-pressure-levels-monthly-means` |
| no ERA5-Land counterpart | `reanalysis-era5-single-levels-monthly-means`   |
| everything else          | `reanalysis-era5-land-monthly-means`            |

All three use `product_type: monthly_averaged_reanalysis`. One request is issued per variable and **year**, not per month: the products accept a month list, a small area returns a tiny response, and CDS queues each request separately, so asking once a year rather than once a month cuts the queue wait by about twelve.

Accumulated fields (precipitation, evaporation, radiation, snowfall, snowmelt, latent heat flux) come back as the **monthly mean of the daily total**, which is how ECMWF publishes them — not as a monthly sum. Multiply by the number of days in the month for a monthly total.

**-m** requires `~/.cdsapirc`: ARCO-ERA5 has no monthly product, and reducing its hourly data locally would mean transferring every hour of the period (see below).

## <span id="pressure-levels"></span><span id="pressure-levels"></span>PRESSURE LEVELS

The five `*_pl` variables — `geopotential_pl`, `temperature_pl`, `wind_u_pl`, `wind_v_pl` and `specific_humidity_pl` — are fields above the surface and need **pressure_levels** to say which levels to fetch, in hPa. Each variable and level becomes its own STRDS, named `<output_prefix>_<variable>_<level>`.

The 37 levels ERA5 publishes are offered: 1, 2, 3, 5, 7, 10, 20, 30, 50, 70, 100, 125, 150, 175, 200, 225, 250, 300, 350, 400, 450, 500, 550, 600, 650, 700, 750, 775, 800, 825, 850, 875, 900, 925, 950, 975 and 1000.

`geopotential_pl` is divided by standard gravity (9.80665 m/s2) and reported as geopotential **height in metres**, which is how the field is normally read.

### <span id="why-pressure-levels-need--m">Why pressure levels need -m</span>

ERA5-Land is a land-surface rerun and models nothing above the surface, so that tier never applies. ARCO-ERA5 does carry all 37 levels, but stores them in chunks spanning the whole globe and every level for a single hour:

| field                                         | chunk shape                    | one chunk |
|-----------------------------------------------|--------------------------------|-----------|
| pressure-level (e.g. `temperature`)           | (1 hour, 37 levels, 721, 1440) | ~154 MB   |
| single-level (e.g. `mean_sea_level_pressure`) | (1 hour, 721, 1440)            | ~4 MB     |

Neither an area subset nor a level subset reduces what must be transferred, because both are smaller than one chunk. A single hour of one pressure-level variable therefore costs about 154 MB, and any multi-year request becomes impractical — roughly 250 GB for one hour per month over 2000–2026 for five variables, for data that the CDS monthly-means product delivers, already area- and level-subset, in megabytes.

Requesting a `*_pl` variable without **-m** is therefore refused outright rather than started and left to fail.

## <span id="variables">VARIABLES</span>

| key                         | CDS variable                               | native units   | converted to |
|-----------------------------|--------------------------------------------|----------------|--------------|
| `precipitation`             | total_precipitation                        | m/day (accum.) | mm/d         |
| `temperature`               | 2m_temperature (daily mean)                | K              | deg C        |
| `temperature_min`           | 2m_temperature (daily min)                 | K              | deg C        |
| `temperature_max`           | 2m_temperature (daily max)                 | K              | deg C        |
| `dewpoint_temperature`      | 2m_dewpoint_temperature                    | K              | deg C        |
| `potential_evaporation`     | potential_evaporation                      | m/day (accum.) | mm/d         |
| `solar_radiation`           | surface_solar_radiation_downwards          | J/m2 (accum.)  | MJ/m2/d      |
| `wind_u`                    | 10m_u_component_of_wind                    | m/s            | m/s          |
| `wind_v`                    | 10m_v_component_of_wind                    | m/s            | m/s          |
| `surface_pressure`          | surface_pressure                           | Pa             | kPa          |
| `snowfall`                  | snowfall                                   | m (accum.)     | mm/d         |
| `mean_sea_level_pressure`   | mean_sea_level_pressure                    | Pa             | kPa          |
| `snow_depth`                | snow_depth                                 | m w.e.         | mm w.e.      |
| `snowmelt`                  | snowmelt                                   | m (accum.)     | mm/d         |
| `latent_heat_flux`          | surface_latent_heat_flux                   | J/m2 (accum.)  | MJ/m2/d      |
| `net_solar_radiation`       | surface_net_solar_radiation                | J/m2 (accum.)  | MJ/m2/d      |
| `net_thermal_radiation`     | surface_net_thermal_radiation              | J/m2 (accum.)  | MJ/m2/d      |
| `clear_sky_solar_radiation` | surface_solar_radiation_downward_clear_sky | J/m2 (accum.)  | MJ/m2/d      |
| `land_sea_mask`             | land_sea_mask                              | fraction       | fraction     |
| `soil_type`                 | soil_type                                  | class 1-7      | class 1-7    |
| `soil_water_1`..`_4`        | volumetric_soil_water_layer_1..4           | m3/m3          | m3/m3        |
| `soil_temperature_1`..`_4`  | soil_temperature_level_1..4                | K              | deg C        |

Soil layers follow ERA5's four-layer scheme, shared with ERA5-Land: layer 1 is 0–7 cm, layer 2 is 7–28 cm, layer 3 is 28–100 cm and layer 4 is 100–289 cm.

`mean_sea_level_pressure`, `land_sea_mask`, `soil_type` and `clear_sky_solar_radiation` have no ERA5-Land counterpart — ERA5-Land is a land-surface rerun driven by ERA5's atmosphere — so the ERA5-Land tier is skipped for them outright rather than attempted and warned about on every chunk.

`land_sea_mask` and `soil_type` are invariant fields: they are returned for every requested timestamp, with the same values each time.

### <span id="pressure-level-variables">Pressure-level variables</span>

Require **pressure_levels** and **-m**; see [PRESSURE LEVELS](#pressure-levels) above.

| key                    | CDS variable        | native units | converted to            |
|------------------------|---------------------|--------------|-------------------------|
| `geopotential_pl`      | geopotential        | m2/s2        | m (geopotential height) |
| `temperature_pl`       | temperature         | K            | deg C                   |
| `wind_u_pl`            | u_component_of_wind | m/s          | m/s                     |
| `wind_v_pl`            | v_component_of_wind | m/s          | m/s                     |
| `specific_humidity_pl` | specific_humidity   | kg/kg        | g/kg                    |

## <span id="cds-account-setup">CDS ACCOUNT SETUP</span>

Only needed for the **ERA5-Land** tier (tried by default unless **-e** is given) and for the plain-ERA5 fallback tier if **-c** is given -- with **-e -c** never needed at all, and with just **-e** (ARCO-ERA5 default) or no flags at all, a missing/invalid `~/.cdsapirc` only causes the affected month to fall back further, with a warning, rather than aborting the whole run.

*t.in.era5* uses the `cdsapi` Python package, which reads credentials from `~/.cdsapirc`. Create a free account at <https://cds.climate.copernicus.eu>, accept the ERA5/ERA5-Land dataset licences on the CDS website (one-time, per dataset), then copy your personal access token from your CDS profile page into `~/.cdsapirc`:

<div class="code">

    url: https://cds.climate.copernicus.eu/api
    key: <your-personal-access-token>

</div>

(the `url`/`key` values above are the real format this file takes -- only the token itself is account-specific).

## <span id="example">EXAMPLE</span>

<div class="code">

    g.region n=34 s=31 e=49 w=47 res=0:06 # ~0.1 deg, matches ERA5-Land's native grid

    t.in.era5 variables=precipitation,temperature,potential_evaporation \
      start=2001-06-01 end=2001-08-31 \
      output_prefix=karkheh cache_dir=$HOME/era5_cache

    r.hydro.hbv.forcing strds=karkheh_precipitation basins=basins \
      basins_vector=basins_v output_table=karkheh_precip_table

</div>

Hourly output for a distributed hydrology model needing sub-daily forcing (e.g. *r.hydro.rri*, not a per-basin-lumped model like *r.hydro.hbv*):

<div class="code">

    t.in.era5 -h variables=precipitation start=2001-06-01 end=2001-06-07 \
      output_prefix=karkheh_hourly cache_dir=$HOME/era5_cache
    # -> karkheh_hourly_precipitation, one raster per hour (168 maps for
    #    this 7-day window instead of 7)

</div>

Monthly means, as a foundation model or a climate-normals workflow usually wants them:

<div class="code">

    t.in.era5 -m variables=temperature,precipitation,soil_water_1,soil_temperature_1 \
      start=2000-01-01 end=2020-12-31 \
      output_prefix=mleiha cache_dir=$HOME/era5_cache
    # -> mleiha_temperature, ... one raster per calendar month (252 maps)

</div>

Pressure-level fields on the 13 levels used by biodiversity and weather foundation models, which need **-m**:

<div class="code">

    t.in.era5 -m \
      variables=geopotential_pl,temperature_pl,wind_u_pl,wind_v_pl,specific_humidity_pl \
      pressure_levels=50,100,150,200,250,300,400,500,600,700,850,925,1000 \
      start=2000-01-01 end=2020-06-30 \
      area=25.46,55.29,24.74,56.55 \
      output_prefix=mleiha cache_dir=$HOME/era5_cache
    # -> 5 variables x 13 levels = 65 STRDS, named e.g. mleiha_temperature_pl_850,
    #    each with one raster per calendar month

</div>

## <span id="see-also">SEE ALSO</span>

*[r.hydro.hbv](r.hydro.hbv.html), [r.hydro.hbv.forcing](r.hydro.hbv.forcing.html), [t.create](t.create.html), [t.register](t.register.html), [r.import](r.import.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [t.in.era5 source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/t.in.era5) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/t.in.era5))

Latest change: Wednesday Dec 02 18:21:47 2026 in commit: ed414d1ea5b59a5caedea4a25e5a3bdcabc6bfff

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
