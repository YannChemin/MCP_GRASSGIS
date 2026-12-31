# r.dem.dod

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/ncsu-geoforall-lab/r.dem/src/r.dem.dod`
> **Language**: make, python. Entry point: `r.dem.dod.py`.
> **Status**: local source; not necessarily published online.

Computes a DEM of Difference (DoD)

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| dem |  |  |  |  | Later DEM |
| reference |  |  |  |  | Earlier reference DEM |
| interp | string | no |  | bilinear | Interpolation for inputs not aligned with the computational region |
| range | double | no |  |  | Default is the 98th percentile of /DoD/, rounded up to one significant digit |

## Source map

- `r.dem.dod.py`: `cleanup@88`, `grid_offset@100`, `align_input@110`, `nice_ceil@157`, `saturation@163`, `color_rules@175`, `raster_units@187`, `read_timestamp@193`, `main@205`
- `tests/conftest.py`: `session@13`, `tools@50`
- `tests/r_dem_dod_test.py`: `_colors@6`, `test_aligned_inputs_difference_exactly@18`, `test_offset_below_tolerance_is_not_resampled@28`, `test_offset_above_tolerance_is_resampled@38`, `test_misaligned_input_is_resampled_with_warning@46`, `test_interp_option_reaches_resampling@60`, `test_finer_input_warns@77`, `test_range_sets_palette@85`, `test_default_range_is_rounded_98th_percentile@98`, `test_invalid_range_fails@108`, `test_metadata_and_history@113`, `test_timestamps_propagate@126`, `test_no_timestamp_without_input_timestamps@135`, `test_unit_mismatch_warns@143`

## Documentation found in the project

<!-- source: r.dem.dod.html -->

## DESCRIPTION

*r.dem.dod* computes a DEM of Difference (DoD), `output = dem - reference`, on the current computational region. Negative values are surface lowering (erosion) and positive values are surface raising (deposition). The output is the DoD that *r.dem.bias*, *r.dem.lod*, *r.dem.change*, *r.dem.errprop*, and *r.dem.screen* take through their **dod** option.

Inputs that are not aligned with the computational region, either because their resolution differs or because their cell edges are offset from the region grid, are resampled onto the region with *r.resamp.interp* before differencing. The **interp** option selects `bilinear` (default) or `bicubic` interpolation. A warning reports the resolution and origin offset of every resampled input. Inputs already on the region grid, such as the output of *r.dem.nk*, are differenced directly.

The output carries the r.dem DoD color palette: erosion runs yellow to orange to red to magenta as it deepens, near-zero differences are pale green, and deposition runs cyan to teal to blue to navy. The palette breaks sit at 0.1, 0.3, 0.6, and 1.0 times a saturation value R on either side of zero. **range** sets R. Without it, R is the 98th percentile of `|DoD|` rounded up to one significant digit. Differences beyond R keep the end colors.

The output metadata records the command, both source maps, the interpolation method, and R. Units are copied from **dem**. When both inputs have timestamps, the output receives the interval from the start of the **reference** timestamp to the end of the **dem** timestamp, so it can be registered in a space-time raster dataset with *t.register*.

## NOTES

Differencing respects the computational region and the raster mask. Cells that are null in either input are null in the output.

When an input is finer than the computational region, interpolation samples it without aggregating the cells in between. Aggregate it first with a method like *r.resamp.stats* `method=average` if that matters for the analysis.

To compare multiple DoDs, for example before and after co-registration, pass the same **range** so the maps share one color scale.

## EXAMPLES

Difference a co-registered post-event DEM against the reference lidar DEM:

<div class="code">

    g.region raster=elev_lid792_1m
    r.dem.dod dem=dsm_post_nk reference=elev_lid792_1m output=dod

</div>

Two DoDs on a shared color scale, before and after co-registration:

<div class="code">

    r.dem.dod dem=dsm_post reference=elev_lid792_1m output=dod_raw range=1
    r.dem.dod dem=dsm_post_nk reference=elev_lid792_1m output=dod_nk range=1

</div>

## SEE ALSO

*[r.dem](r.dem.html), [r.dem.bias](r.dem.bias.html), [r.dem.change](r.dem.change.html), [r.dem.lod](r.dem.lod.html), [r.dem.nk](r.dem.nk.html), [r.resamp.interp](r.resamp.interp.html), [r.resamp.stats](r.resamp.stats.html), [t.register](t.register.html)*

## AUTHORS

Corey T. White, Center for Geospatial Analytics, NC State University

<!-- source: r.dem.dod.md -->

## DESCRIPTION

*r.dem.dod* computes a DEM of Difference (DoD), `output = dem - reference`,
on the current computational region. Negative values are surface lowering
(erosion) and positive values are surface raising (deposition). The output is
the DoD that *r.dem.bias*, *r.dem.lod*, *r.dem.change*, *r.dem.errprop*, and
*r.dem.screen* take through their **dod** option.

Inputs that are not aligned with the computational region, either because
their resolution differs or because their cell edges are offset from the
region grid, are resampled onto the region with *r.resamp.interp* before
differencing. The **interp** option selects `bilinear` (default) or
`bicubic` interpolation. A warning reports the resolution and origin offset
of every resampled input. Inputs already on the region grid, such as the
output of *r.dem.nk*, are differenced directly.

The output carries the r.dem DoD color palette: erosion runs yellow to orange
to red to magenta as it deepens, near-zero differences are pale green, and
deposition runs cyan to teal to blue to navy. The palette breaks sit at 0.1,
0.3, 0.6, and 1.0 times a saturation value R on either side of zero. **range**
sets R. Without it, R is the 98th percentile of `|DoD|` rounded up to one
significant digit. Differences beyond R keep the end colors.

The output metadata records the command, both source maps, the interpolation
method, and R. Units are copied from **dem**. When both inputs have
timestamps, the output receives the interval from the start of the
**reference** timestamp to the end of the **dem** timestamp, so it can be
registered in a space-time raster dataset with *t.register*.

## NOTES

Differencing respects the computational region and the raster mask. Cells
that are null in either input are null in the output.

When an input is finer than the computational region, interpolation samples
it without aggregating the cells in between. Aggregate it first with a method
like *r.resamp.stats* `method=average` if that matters for the analysis.

To compare multiple DoDs, for example before and after co-registration,
pass the same **range** so the maps share one color scale.

## EXAMPLES

Difference a co-registered post-event DEM against the reference lidar DEM:

```sh
g.region raster=elev_lid792_1m
r.dem.dod dem=dsm_post_nk reference=elev_lid792_1m output=dod
```

Two DoDs on a shared color scale, before and after co-registration:

```sh
r.dem.dod dem=dsm_post reference=elev_lid792_1m output=dod_raw range=1
r.dem.dod dem=dsm_post_nk reference=elev_lid792_1m output=dod_nk range=1
```

## SEE ALSO

*[r.dem](r.dem.md)*,
*[r.dem.bias](r.dem.bias.md)*,
*[r.dem.change](r.dem.change.md)*,
*[r.dem.lod](r.dem.lod.md)*,
*[r.dem.nk](r.dem.nk.md)*,
*[r.resamp.interp](r.resamp.interp.md)*,
*[r.resamp.stats](r.resamp.stats.md)*,
*[t.register](t.register.md)*

## AUTHORS

Corey T. White, Center for Geospatial Analytics, NC State University

