# t.drought

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/t.drought`
> **Language**: make, python. Entry point: `t.drought.py`.
> **Status**: local source; not necessarily published online.

Computes gridded drought indices (SPI, SPEI) as space-time raster datasets, from precipitation/PET STRDS imported via t.in.era5 if not already present.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| indices | string | yes | yes | spi,spei | Drought indices to compute (cdi, lfi, rdri_agro are recognized but not yet implemented -- see t.drought.md ROADMAP) |
| start | string | yes |  |  | Start date of the output period, YYYY-MM-DD |
| end | string | yes |  |  | End date of the output period, YYYY-MM-DD (inclusive) |
| fit_start | string | no |  |  | Start date of the calibration/reference period used to fit each index's distribution (default: start=). Use as long a baseline as you have data for -- WMO recommends >=30 years -- since start=/end= alone is usually too short for a stable fit. |
| fit_end | string | no |  |  | End date of the calibration/reference period (default: end=) |
| aggregation | string | no |  | monthly | Temporal aggregation level of one index period |
| custom_days | integer | no |  |  | Length in days of one aggregation period; required when aggregation=custom |
| scales | integer | no | yes | 1,3,6,12,24,48 | Accumulation scales, in number of aggregation periods (with aggregation=monthly, 1,3,6,12,24,48 give the standard SPI-1/SPI-3/.../SPI-48 series; with other aggregation levels these are generalized N-period accumulations, not literal months) |
| region |  | no |  |  | Named region to process into (g.region region=); default is the current computational region |
| precipitation |  | no |  |  | Existing precipitation STRDS (mm per day); if not given, imported via t.in.era5 |
| pet |  | no |  |  | Existing potential evapotranspiration STRDS (mm per day), needed for spei; if not given, imported via t.in.era5 (ERA5 reanalysis PET) |
| output_prefix | string | yes |  | drought | STRDS name prefix; outputs are <output_prefix>_<index><scale>, e.g. drought_spi3 |
| cache_dir |  | no |  |  | Directory to cache t.in.era5 downloads in (only used when precipitation=/pet= are not given); default a temporary directory |
| north,west,south,east | string | no |  |  | Bounding box in WGS84 degrees for t.in.era5 downloads (only used when precipitation=/pet= are not given); default derived from the region |

## Source map

- `t.drought.py`: `cleanup@140`, `parse_date@148`, `complete_name@152`, `month_start@158`, `add_months@162`, `generate_periods@169`, `extend_back@216`, `strds_list_in_range@236`, `period_sum@249`, `rolling_sum@259`, `diff_periods@271`, `fit_gamma_zero@277`, `spi_from_gamma@306`, `fit_loglogistic@317`, `spei_from_loglogistic@364`, `compute_index@375`, `write_index_strds@414`, `ensure_era5_inputs@459`, `main@489`
- `tests/conftest.py`: `grass_session@30`, `td@44`, `np@56`, `special@63`
- `tests/loglogistic_fit_test.py`: `test_fit_loglogistic_recovers_true_shape_sign_and_magnitude@16`, `test_spei_from_loglogistic_recovers_standard_normal_on_calibration_data@31`
- `tests/nan_propagation_test.py`: `test_spi_from_gamma_propagates_nan_pixels@17`, `test_spei_from_loglogistic_propagates_nan_pixels@31`
- `tests/strds_list_test.py`: `test_strds_list_in_range_returns_empty_not_raise@16`

## Documentation found in the project

<!-- source: t.drought.html -->

## DESCRIPTION

*t.drought* computes gridded (per-pixel) drought indices at one or more accumulation scales, over a chosen temporal aggregation level, and registers each `<output_prefix>_<index><scale>` result as its own space-time raster dataset (STRDS), e.g. `drought_spi3`, `drought_spei12`.

If **precipitation=** (and, for SPEI, **pet=**) are not given, the required STRDS are imported automatically via [t.in.era5](t.in.era5.html) -- pulling exactly the date range needed (the requested period, extended back far enough to cover the largest accumulation scale, and the calibration/reference period if it extends further back). t.in.era5's `potential_evaporation` variable (ERA5 reanalysis PET) is used for SPEI's water balance term.

## INDICES

| Index       | Status                                                             |
|-------------|--------------------------------------------------------------------|
| `spi`       | Implemented -- Standardized Precipitation Index                    |
| `spei`      | Implemented -- Standardized Precipitation-Evapotranspiration Index |
| `cdi`       | Not yet implemented (see ROADMAP)                                  |
| `lfi`       | Not yet implemented (see ROADMAP)                                  |
| `rdri_agro` | Not yet implemented (see ROADMAP)                                  |

Requesting `cdi`, `lfi` or `rdri_agro` in **indices=** currently fails with a clear error rather than silently doing nothing.

### SPI

For each accumulation scale (see **scales=** below), precipitation is summed over a rolling window of that many aggregation periods. Within the calibration window (**fit_start=**/**fit_end=**), the accumulated values for each "season group" (see AGGREGATION LEVELS) are pooled per pixel and fit to a zero-inflated gamma distribution using Thom's approximate MLE (WMO 2012), vectorized per pixel. Each output period's accumulated value is then mapped through that pixel/season-group's fitted CDF and transformed to a standard-normal z-score -- the SPI value.

### SPEI

Identical procedure, but on the water balance (precipitation minus PET) instead of raw precipitation, fit to a 3-parameter log-logistic distribution via unbiased probability-weighted moments (the `ub-pwm` estimator used by the R `SPEI` package's `parglo()`, Vicente-Serrano et al. 2010) instead of gamma. This is a closed-form L-moments-style fit, not full MLE -- matches the reference implementation's default, but note it if you are cross-checking against a different SPEI tool that defaults to MLE.

Because the log-logistic PWM fit uses order statistics, it requires a pixel to have a value in *every* calibration sample for that season group (no gaps) -- a season group with any missing period at a pixel is left unfit (NaN) at that pixel.

## AGGREGATION LEVELS

**aggregation=monthly** (the default) reproduces the traditional station-based SPI-1/-3/-6/-12/-24/-48 series when **scales=** is left at its default `1,3,6,12,24,48` (accumulation scale = number of calendar months). Season groups are calendar months (1-12), so a month's fit uses only that same calendar month's history -- capturing seasonality the way standard SPI/SPEI does.

Other aggregation levels generalize the same procedure but the scale number no longer means literal months:

- **weekly** -- periods are ISO calendar weeks (Monday-Sunday); season group is the ISO week number (1-53).
- **daily** -- periods are single days; season group is (month, day), with Feb 29 folded into the Feb 28 group. Needs many years of history for a stable per-day fit -- 366 independent season groups is a lot to calibrate.
- **yearly** -- periods are calendar years; there is only one season group (no intra-annual seasonality to capture).
- **custom** -- periods are fixed **custom_days=**-day blocks starting at the fetched range's start date; season group is the block's position within an approximate year (`round(365.25 / custom_days)` groups).

`scales=1,3,6,12,24,48` with a non-monthly aggregation still means "1, 3, 6, ... consecutive periods", e.g. with `aggregation=weekly` a "scale 12" output is a 12-week accumulation, not 12 months -- name it accordingly when interpreting `<prefix>_spi12` in that case.

## CALIBRATION (fit_start=/fit_end=)

**fit_start=**/**fit_end=** define the reference period the gamma/log-logistic distributions are fit against, independent of the output period **start=**/**end=**. If omitted they default to **start=**/**end=**, which is fine for a quick test but not recommended for real use: WMO guidance for SPI is \>=30 years of reference data, and the log-logistic PWM fit in particular is unstable with few samples. A warning is printed for any (scale, season-group) combination with fewer than 8 calibration samples.

t.drought automatically fetches history far enough back from `min(start, fit_start)` to cover both the calibration period and the largest requested accumulation scale's look-back window.

## EXAMPLE

Standard monthly SPI/SPEI-1/3/6/12/24/48 over Iraq's Karkheh basin region for 2020-2023, calibrated against 1991-2023, importing ERA5 data automatically:

<div class="code">

    g.region region=karkheh

    t.drought indices=spi,spei start=2020-01-01 end=2023-12-31 \
      fit_start=1991-01-01 fit_end=2023-12-31 \
      aggregation=monthly scales=1,3,6,12,24,48 \
      output_prefix=karkheh cache_dir=$HOME/era5_cache

</div>

Weekly SPI-4/-8 (4- and 8-week accumulations) from an already-imported precipitation STRDS:

<div class="code">

    t.drought indices=spi start=2022-01-01 end=2022-12-31 \
      aggregation=weekly scales=4,8 \
      precipitation=karkheh_precipitation output_prefix=karkheh_wk

</div>

## ROADMAP

The remaining EDO/GDO-family indices are recognized in **indices=** but not yet implemented, since each needs a different external data source rather than just t.in.era5:

- **cdi** (Combined Drought Indicator) -- combines SPI, soil moisture anomaly (SMA) and a vegetation stress indicator (fAPAR anomaly); needs the GDO SMA and fAPAR anomaly layers from [drought.emergency.copernicus.eu/gdo](https://drought.emergency.copernicus.eu/gdo/).
- **lfi** (Low Flow Index) -- streamflow-based; needs the JRC European Low Flow Index dataset (GeoTIFF/NetCDF, DOI:10.2905/JRC.B2SRQV0) from [data.jrc.ec.europa.eu](https://data.jrc.ec.europa.eu/).
- **rdri_agro** (GDO Risk of Drought Impact for Agriculture) -- needs the dataset at [data.europa.eu/89h/b4727c91-955f-4e2f-b0cf-dd64145b57e7](http://data.europa.eu/89h/b4727c91-955f-4e2f-b0cf-dd64145b57e7).

Each of these needs a download/ingest path built and verified against the actual portal (format, resolution, access terms) before it can be wired into t.drought the way t.in.era5 is for SPI/SPEI.

## REQUIREMENTS

- GRASS GIS with the temporal framework (`t.create`, `t.register`, `t.rast.list`)
- `numpy`, `scipy`
- [t.in.era5](t.in.era5.html) installed, if **precipitation=**/**pet=** are not given (plus its own requirements: `cdsapi`, `xarray`, GDAL Python bindings, and a `~/.cdsapirc`)

## SEE ALSO

*[t.in.era5](t.in.era5.html)*

## AUTHORS

Yann Chemin

<!-- source: t.drought.md -->

# t.drought

## NAME

**t.drought** - Computes gridded drought indices (SPI, SPEI) as
space-time raster datasets.

## SYNOPSIS

**t.drought**\
**t.drought --help**\
**t.drought** **indices**=*string*[,*string*,...] **start**=*string*
**end**=*string* [**fit_start**=*string*] [**fit_end**=*string*]
[**aggregation**=*string*] [**custom_days**=*integer*]
[**scales**=*integer*[,*integer*,...]] [**region**=*name*]
[**precipitation**=*name*] [**pet**=*name*] **output_prefix**=*string*
[**cache_dir**=*name*] [**area**=*north,west,south,east*]

## DESCRIPTION

*t.drought* computes gridded (per-pixel) drought indices at one or more
accumulation scales, over a chosen temporal aggregation level, and
registers each `<output_prefix>_<index><scale>` result as its own
space-time raster dataset (STRDS), e.g. `drought_spi3`, `drought_spei12`.

If **precipitation=** (and, for SPEI, **pet=**) are not given, the
required STRDS are imported automatically via
*[t.in.era5](t.in.era5.md)* -- pulling exactly the date range needed
(the requested period, extended back far enough to cover the largest
accumulation scale, and the calibration/reference period if it extends
further back). t.in.era5's `potential_evaporation` variable (ERA5
reanalysis PET) is used for SPEI's water balance term.

## INDICES

| Index | Status |
|---|---|
| `spi` | Implemented -- Standardized Precipitation Index |
| `spei` | Implemented -- Standardized Precipitation-Evapotranspiration Index |
| `cdi` | Not yet implemented (see ROADMAP) |
| `lfi` | Not yet implemented (see ROADMAP) |
| `rdri_agro` | Not yet implemented (see ROADMAP) |

Requesting `cdi`, `lfi` or `rdri_agro` in **indices=** currently fails
with a clear error rather than silently doing nothing.

### SPI

For each accumulation scale (see **scales=** below), precipitation is
summed over a rolling window of that many aggregation periods. Within
the calibration window (**fit_start=**/**fit_end=**), the accumulated
values for each "season group" (see AGGREGATION LEVELS) are pooled per
pixel and fit to a zero-inflated gamma distribution using Thom's
approximate MLE (WMO 2012), vectorized per pixel. Each output period's
accumulated value is then mapped through that pixel/season-group's
fitted CDF and transformed to a standard-normal z-score -- the SPI
value.

### SPEI

Identical procedure, but on the water balance (precipitation minus
PET) instead of raw precipitation, fit to a 3-parameter log-logistic
distribution via unbiased probability-weighted moments (the `ub-pwm`
estimator used by the R `SPEI` package's `parglo()`, Vicente-Serrano et
al. 2010) instead of gamma. This is a closed-form L-moments-style fit,
not full MLE -- matches the reference implementation's default, but
note it if you are cross-checking against a different SPEI tool that
defaults to MLE.

Because the log-logistic PWM fit uses order statistics, it requires a
pixel to have a value in *every* calibration sample for that season
group (no gaps) -- a season group with any missing period at a pixel
is left unfit (NaN) at that pixel.

## AGGREGATION LEVELS

**aggregation=monthly** (the default) reproduces the traditional
station-based SPI-1/-3/-6/-12/-24/-48 series when **scales=** is left
at its default `1,3,6,12,24,48` (accumulation scale = number of
calendar months). Season groups are calendar months (1-12), so a
month's fit uses only that same calendar month's history -- capturing
seasonality the way standard SPI/SPEI does.

Other aggregation levels generalize the same procedure but the scale
number no longer means literal months:

- **weekly** -- periods are ISO calendar weeks (Monday-Sunday); season
  group is the ISO week number (1-53).
- **daily** -- periods are single days; season group is (month, day),
  with Feb 29 folded into the Feb 28 group. Needs many years of
  history for a stable per-day fit -- 366 independent season groups is
  a lot to calibrate.
- **yearly** -- periods are calendar years; there is only one season
  group (no intra-annual seasonality to capture).
- **custom** -- periods are fixed **custom_days=**-day blocks starting
  at the fetched range's start date; season group is the block's
  position within an approximate year (`round(365.25 / custom_days)`
  groups).

`scales=1,3,6,12,24,48` with a non-monthly aggregation still means
"1, 3, 6, ... consecutive periods", e.g. with `aggregation=weekly` a
"scale 12" output is a 12-week accumulation, not 12 months -- name it
accordingly when interpreting `<prefix>_spi12` in that case.

## CALIBRATION (fit_start=/fit_end=)

**fit_start=**/**fit_end=** define the reference period the gamma/
log-logistic distributions are fit against, independent of the output
period **start=**/**end=**. If omitted they default to **start=**/
**end=**, which is fine for a quick test but not recommended for real
use: WMO guidance for SPI is >=30 years of reference data, and the
log-logistic PWM fit in particular is unstable with few samples. A
warning is printed for any (scale, season-group) combination with
fewer than 8 calibration samples.

t.drought automatically fetches history far enough back from
`min(start, fit_start)` to cover both the calibration period and the
largest requested accumulation scale's look-back window.

## OPTIONS

### Flags

*(none)*

### Parameters

**indices**\
&nbsp;&nbsp;&nbsp;&nbsp;Comma-separated list of indices to compute (default: `spi,spei`)

**start**, **end**\
&nbsp;&nbsp;&nbsp;&nbsp;Output period, `YYYY-MM-DD`, inclusive

**fit_start**, **fit_end**\
&nbsp;&nbsp;&nbsp;&nbsp;Calibration/reference period (default: **start=**/**end=**)

**aggregation**\
&nbsp;&nbsp;&nbsp;&nbsp;`daily`, `weekly`, `monthly` (default), `yearly` or `custom`

**custom_days**\
&nbsp;&nbsp;&nbsp;&nbsp;Period length in days, required when `aggregation=custom`

**scales**\
&nbsp;&nbsp;&nbsp;&nbsp;Accumulation scales in number of periods (default `1,3,6,12,24,48`)

**region**\
&nbsp;&nbsp;&nbsp;&nbsp;Named saved region to process into; default is the current
computational region

**precipitation**\
&nbsp;&nbsp;&nbsp;&nbsp;Existing precipitation STRDS (mm/day); auto-imported via t.in.era5
if omitted

**pet**\
&nbsp;&nbsp;&nbsp;&nbsp;Existing PET STRDS (mm/day), needed for `spei`; auto-imported via
t.in.era5 if omitted

**output_prefix**\
&nbsp;&nbsp;&nbsp;&nbsp;STRDS name prefix (default: `drought`)

**cache_dir**\
&nbsp;&nbsp;&nbsp;&nbsp;Passed through to t.in.era5 if it needs to fetch data

**area**\
&nbsp;&nbsp;&nbsp;&nbsp;Passed through to t.in.era5 if it needs to fetch data; default
derived from the region

## EXAMPLE

Standard monthly SPI/SPEI-1/3/6/12/24/48 over Iraq's Karkheh basin
region for 2020-2023, calibrated against 1991-2023, importing ERA5
data automatically:

```
g.region region=karkheh

t.drought indices=spi,spei start=2020-01-01 end=2023-12-31 \
  fit_start=1991-01-01 fit_end=2023-12-31 \
  aggregation=monthly scales=1,3,6,12,24,48 \
  output_prefix=karkheh cache_dir=$HOME/era5_cache
```

Weekly SPI-4/-8 (4- and 8-week accumulations) from an already-imported
precipitation STRDS:

```
t.drought indices=spi start=2022-01-01 end=2022-12-31 \
  aggregation=weekly scales=4,8 \
  precipitation=karkheh_precipitation output_prefix=karkheh_wk
```

## ROADMAP

The remaining EDO/GDO-family indices are recognized in **indices=**
but not yet implemented, since each needs a different external data
source rather than just t.in.era5:

- **cdi** (Combined Drought Indicator) -- combines SPI, soil moisture
  anomaly (SMA) and a vegetation stress indicator (fAPAR anomaly);
  needs the GDO SMA and fAPAR anomaly layers from
  <https://drought.emergency.copernicus.eu/gdo/>.
- **lfi** (Low Flow Index) -- streamflow-based; needs the JRC European
  Low Flow Index dataset (GeoTIFF/NetCDF,
  DOI:10.2905/JRC.B2SRQV0) from <https://data.jrc.ec.europa.eu/>.
- **rdri_agro** (GDO Risk of Drought Impact for Agriculture) -- needs
  the dataset at
  <http://data.europa.eu/89h/b4727c91-955f-4e2f-b0cf-dd64145b57e7>.

Each of these needs a download/ingest path built and verified against
the actual portal (format, resolution, access terms) before it can be
wired into t.drought the way t.in.era5 is for SPI/SPEI.

## REQUIREMENTS

- GRASS GIS with the temporal framework (`t.create`, `t.register`,
  `t.rast.list`)
- `numpy`, `scipy`
- *[t.in.era5](t.in.era5.md)* installed, if **precipitation=**/**pet=**
  are not given (plus its own requirements: `cdsapi`, `xarray`, GDAL
  Python bindings, and a `~/.cdsapirc`)

## SEE ALSO

*[t.in.era5](t.in.era5.md)*

## AUTHORS

Yann Chemin

