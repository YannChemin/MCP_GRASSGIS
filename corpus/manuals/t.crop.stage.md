<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.crop.stage*** - Estimates per-pixel crop growth stage (A-E) from an NDVI space time raster dataset.

## KEYWORDS

[temporal](temporal.html), [raster](topic_raster.html), [NDVI](keywords.html#NDVI), [crop](keywords.html#crop), [phenology](keywords.html#phenology), [time](keywords.html#time)

## SYNOPSIS

<div id="name">

**t.crop.stage**  

</div>

**t.crop.stage --help**  

<div id="synopsis">

**t.crop.stage** \[-**e**\] **input**=*name* **output**=*name* \[**where**=*sql_query*\] \[**upper_percentile**=*float*\] \[**min_peak_ndvi**=*float*\] \[**lower_threshold**=*float*\] \[**min_peak_width**=*integer*\] \[**min_observations**=*integer*\] \[**measurement_noise**=*float*\] \[**process_noise_level**=*float*\] \[**process_noise_velocity**=*float*\] \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-e**  
Also write extended output maps (velocity, value, days since peak, upper threshold)

**--overwrite**  
Allow output files to overwrite existing files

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

**input**=*name* **\[required\]**  
Name of the input NDVI space time raster dataset

**output**=*name* **\[required\]**  
Name for output crop stage raster map (categories: 1=A 2=B 3=C 4=D 5=E)

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword used in the temporal GIS framework

Example: start_time \> '2001-01-01 12:30:00'

**upper_percentile**=*float*  
Percentile of each pixel's NDVI series used as the adaptive peak threshold

Options: *0-100*

Default: *90.0*

**min_peak_ndvi**=*float*  
Hard floor for the adaptive peak (upper) threshold

Default: *0.50*

**lower_threshold**=*float*  
Fixed lower NDVI threshold separating bare soil/residue from vegetated stages

Default: *0.35*

**min_peak_width**=*integer*  
Minimum consecutive days above the upper threshold to confirm a genuine seasonal peak

Default: *5*

**min_observations**=*integer*  
Minimum length (days) of the smoothed daily series for a reliable estimate

Default: *30*

**measurement_noise**=*float*  
Kalman filter observation noise variance

Default: *0.005*

**process_noise_level**=*float*  
Kalman filter process noise for the NDVI level state

Default: *0.001*

**process_noise_velocity**=*float*  
Kalman filter process noise for the NDVI velocity state

Default: *0.0001*

**nprocs**=*integer*  
Number of parallel processes for per-pixel estimation

Default: *1*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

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

## <span id="notes">NOTES</span>

- The module operates on the *current computational region* — set *g.region* to the input STRDS extent/resolution beforehand (e.g. `t.info -g input=ndvi_strds` followed by `g.region`).
- Per-pixel estimation (PCHIP interpolation, Whittaker smoothing, Kalman filtering) is done in Python and is the dominant cost; keep the region to the field/site extent you actually need. Use **nprocs** to parallelize across pixels.
- NDVI values are expected in the conventional \[-1, 1\] (or \[0, 1\]) range; no rescaling is performed.
- The underlying algorithm is adapted from the [crop-stage-detection](https://github.com/nasaharvest/crop-stage-detection) project (NASA Harvest / Agmatix); see `NOTICE` in the addon source for attribution.

## <span id="examples">EXAMPLES</span>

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

## <span id="see-also">SEE ALSO</span>

*[r.category](r.category.html), [t.rast.list](t.rast.list.html), [t.rast.series](t.rast.series.html), [t.info](t.info.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

Crop stage model adapted from [crop-stage-detection](https://github.com/nasaharvest/crop-stage-detection) by Ran Pelta (Agmatix / GrowersTech, NASA Harvest).

## SOURCE CODE

Available at: [t.crop.stage source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/t.crop.stage) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/t.crop.stage))

Latest change: Monday Aug 17 08:14:01 2026 in commit: 3649ab556e4878c6ebf825bdb7bd198a6bce6ba8

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
