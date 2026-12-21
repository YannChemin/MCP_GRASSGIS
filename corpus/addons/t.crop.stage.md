# t.crop.stage

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/t.crop.stage`
> **Language**: make, python. Entry point: `t.crop.stage.py`.
> **Status**: local source; not necessarily published online.

Estimates per-pixel crop growth stage (A-E) from an NDVI space time raster dataset.

## Interface (from parser directives / C definitions)

Flags:

- `-e` Also write extended output maps (velocity, value, days since peak, upper threshold)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| upper_percentile | double | no |  | 90.0 | Percentile of each pixel's NDVI series used as the adaptive peak threshold |
| min_peak_ndvi | double | no |  | 0.50 | Hard floor for the adaptive peak (upper) threshold |
| lower_threshold | double | no |  | 0.35 | Fixed lower NDVI threshold separating bare soil/residue from vegetated stages |
| min_peak_width | integer | no |  | 5 | Minimum consecutive days above the upper threshold to confirm a genuine seasonal peak |
| min_observations | integer | no |  | 30 | Minimum length (days) of the smoothed daily series for a reliable estimate |
| measurement_noise | double | no |  | 0.005 | Kalman filter observation noise variance |
| process_noise_level | double | no |  | 0.001 | Kalman filter process noise for the NDVI level state |
| process_noise_velocity | double | no |  | 0.0001 | Kalman filter process noise for the NDVI velocity state |
| nprocs | integer | no |  | 1 | Number of parallel processes for per-pixel estimation |

## Source map

- `crop_stage_algo.py`: `_whittaker_smooth@47`, `smooth_daily_interpolate_ndvi@59`, `_derive_upper_threshold@93`, `_kalman_velocity@97`, `_find_last_peak@125`, `estimate_stage_adaptive@143`
- `t.crop.stage.py`: `_algo_module@143`, `_pixel_worker@158`, `_init_worker@179`, `main@184`
- `testsuite/t_crop_stage_test.py`: `ndvi_session@23`, `_bell_curve@61`, `_run_module@68`, `_expected_stage_code@81`, `test_stage_classification_matches_reference@90`, `test_category_labels_are_set@105`, `test_extended_outputs_created@121`, `test_insufficient_data_is_null@132`

## Documentation found in the project

<!-- source: t.crop.stage.html -->

## DESCRIPTION

*t.crop.stage* estimates the current crop growth stage, per pixel, from an NDVI space time raster dataset (STRDS) using a crop-agnostic, curve-relative model. Most row crops and vegetables follow a similar NDVI trajectory over a growing season — a rise to peak vegetative vigor followed by senescence — so a single curve-relative model can locate "where on the curve" a given pixel currently sits, without crop-specific calibration.

The output is a single classified raster map with five generic stages:

| Category | Stage | Description                        |
|----------|-------|------------------------------------|
| 1        | A     | Bare soil / planting / emergence   |
| 2        | B     | Greenup / rapid growth             |
| 3        | C     | Peak maturity                      |
| 4        | D     | Senescence                         |
| 5        | E     | Post-harvest / residue / bare soil |

Pixels whose NDVI series is too short or too sparse (fewer than **min_observations** days once resampled to a daily grid) are left NULL in the output.

For each pixel, the maps registered in the **input** STRDS (optionally filtered with **where**) are read in the current computational region, resampled to a daily grid, gap-filled with PCHIP interpolation, and smoothed with a Whittaker filter. The stage of the *last* observation is then decided from three signals:

| Signal       | Description                                                                    |
|--------------|--------------------------------------------------------------------------------|
| NDVI level   | Position relative to the adaptive **lower_threshold** / upper (peak) threshold |
| Trend        | Rising or falling, estimated with a Kalman filter                              |
| Peak history | Whether a genuine seasonal peak has already been confirmed                     |

| Stage | NDVI level               | Trend   | Peak confirmed |
|-------|--------------------------|---------|----------------|
| A     | below lower threshold    | any     | no             |
| B     | between thresholds       | rising  | no             |
| C     | at/above upper threshold | any     | —              |
| D     | between thresholds       | falling | yes            |
| E     | below lower threshold    | any     | yes            |

The upper (peak) threshold is derived per pixel as `max(percentile(NDVI, upper_percentile), min_peak_ndvi)`; a peak only counts as "confirmed" once the pixel stays above it for at least **min_peak_width** consecutive days (guards against noise spikes).

With the **-e** flag, four additional DCELL maps are written alongside *output*:

- *output*\_velocity — Kalman-estimated NDVI rate of change (NDVI/day)
- *output*\_value — last NDVI value used in the estimate
- *output*\_days_since_peak — days elapsed since the detected seasonal peak
- *output*\_upper_threshold — the adaptive upper threshold used per pixel

## NOTES

- The module operates on the *current computational region* — set *g.region* to the input STRDS extent/resolution beforehand (e.g. `t.info -g input=ndvi_strds` followed by `g.region`).
- Per-pixel estimation (PCHIP interpolation, Whittaker smoothing, Kalman filtering) is done in Python and is the dominant cost; keep the region to the field/site extent you actually need. Use **nprocs** to parallelize across pixels.
- NDVI values are expected in the conventional \[-1, 1\] (or \[0, 1\]) range; no rescaling is performed.
- The underlying algorithm is adapted from the [crop-stage-detection](https://github.com/nasaharvest/crop-stage-detection) project (NASA Harvest / Agmatix); see `NOTICE` in the addon source for attribution.

## EXAMPLES

Set the region to the input STRDS and classify crop stage:

<div class="code">

    t.crop.stage input=ndvi_strds output=crop_stage
    r.category map=crop_stage

</div>

Restrict to a temporal subset and also write the extended diagnostic maps:

<div class="code">

    t.crop.stage input=ndvi_strds output=crop_stage_2026 \
      where="start_time >= '2026-01-01'" -e nprocs=4

</div>

Use custom thresholds for a low-vigor crop:

<div class="code">

    t.crop.stage input=ndvi_strds output=crop_stage \
      lower_threshold=0.25 min_peak_ndvi=0.40 upper_percentile=85

</div>

## SEE ALSO

*[r.category](r.category.html), [t.rast.list](t.rast.list.html), [t.rast.series](t.rast.series.html), [t.info](t.info.html)*

## AUTHORS

Yann Chemin

Crop stage model adapted from [crop-stage-detection](https://github.com/nasaharvest/crop-stage-detection) by Ran Pelta (Agmatix / GrowersTech, NASA Harvest).

<!-- source: t.crop.stage.md -->

# t.crop.stage

## DESCRIPTION

*t.crop.stage* estimates the current crop growth stage, per pixel, from an
NDVI space time raster dataset (STRDS) using a crop-agnostic, curve-relative
model. Most row crops and vegetables follow a similar NDVI trajectory over a
growing season — a rise to peak vegetative vigor followed by senescence — so
a single curve-relative model can locate "where on the curve" a given pixel
currently sits, without crop-specific calibration.

The output is a single classified raster map with five generic stages:

| Category | Stage | Description |
|----------|-------|--------------|
| 1 | A | Bare soil / planting / emergence |
| 2 | B | Greenup / rapid growth |
| 3 | C | Peak maturity |
| 4 | D | Senescence |
| 5 | E | Post-harvest / residue / bare soil |

Pixels whose NDVI series is too short or too sparse (fewer than
**min_observations** days once resampled to a daily grid) are left NULL in
the output.

For each pixel, the maps registered in the **input** STRDS (optionally
filtered with **where**) are read in the current computational region,
resampled to a daily grid, gap-filled with PCHIP interpolation, and smoothed
with a Whittaker filter. The stage of the *last* observation is then decided
from three signals:

| Signal | Description |
|--------|-------------|
| NDVI level | Position relative to the adaptive **lower_threshold** / upper (peak) threshold |
| Trend | Rising or falling, estimated with a Kalman filter |
| Peak history | Whether a genuine seasonal peak has already been confirmed |

| Stage | NDVI level | Trend | Peak confirmed |
|-------|------------|-------|:---------------:|
| A | below lower threshold | any | no |
| B | between thresholds | rising | no |
| C | at/above upper threshold | any | — |
| D | between thresholds | falling | yes |
| E | below lower threshold | any | yes |

The upper (peak) threshold is derived per pixel as
`max(percentile(NDVI, upper_percentile), min_peak_ndvi)`; a peak only counts
as "confirmed" once the pixel stays above it for at least
**min_peak_width** consecutive days (guards against noise spikes).

With the **-e** flag, four additional DCELL maps are written alongside
*output*:

- *output*\_velocity — Kalman-estimated NDVI rate of change (NDVI/day)
- *output*\_value — last NDVI value used in the estimate
- *output*\_days_since_peak — days elapsed since the detected seasonal peak
- *output*\_upper_threshold — the adaptive upper threshold used per pixel

## NOTES

- The module operates on the *current computational region* — set
  **g.region** to the input STRDS extent/resolution beforehand
  (e.g. `t.info -g input=ndvi_strds` followed by `g.region`).
- Per-pixel estimation (PCHIP interpolation, Whittaker smoothing, Kalman
  filtering) is done in Python and is the dominant cost; keep the region to
  the field/site extent you actually need. Use **nprocs** to parallelize
  across pixels.
- NDVI values are expected in the conventional [-1, 1] (or [0, 1]) range;
  no rescaling is performed.
- The underlying algorithm is adapted from the
  [crop-stage-detection](https://github.com/nasaharvest/crop-stage-detection)
  project (NASA Harvest / Agmatix); see `NOTICE` in the addon source for
  attribution.

## EXAMPLES

Set the region to the input STRDS and classify crop stage:

```sh
g.region raster=$(t.rast.list input=ndvi_strds output=- method=comma method=... )
t.crop.stage input=ndvi_strds output=crop_stage
r.category map=crop_stage
```

Restrict to a temporal subset and also write the extended diagnostic maps:

```sh
t.crop.stage input=ndvi_strds output=crop_stage_2026 \
  where="start_time >= '2026-01-01'" -e nprocs=4
```

Use custom thresholds for a low-vigor crop:

```sh
t.crop.stage input=ndvi_strds output=crop_stage \
  lower_threshold=0.25 min_peak_ndvi=0.40 upper_percentile=85
```

## SEE ALSO

*[r.category](r.category.html), [t.rast.list](t.rast.list.html),
[t.rast.series](t.rast.series.html), [t.info](t.info.html)*

## AUTHORS

Yann Chemin

Crop stage model adapted from
[crop-stage-detection](https://github.com/nasaharvest/crop-stage-detection)
by Ran Pelta (Agmatix / GrowersTech, NASA Harvest).

