# r.dem.bias

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/ncsu-geoforall-lab/r.dem/src/r.dem.bias`
> **Language**: make, python. Entry point: `r.dem.bias.py`.
> **Status**: local source; not necessarily published online.

Remove terrain-correlated systematic bias from a DoD

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| dod |  | yes |  |  | Input DEM of Difference raster to correct |
| output |  | yes |  |  | Output bias-corrected DoD raster |
| method | string | yes |  |  | Bias-correction method |
| predictors |  | no |  |  | Terrain predictor rasters (method=regression) |
| stable_mask |  | no |  |  | Stable-terrain mask defining the regression fit region (method=regression) |
| mask |  | no |  |  | Mask of cells used for the local bias field, e.g. forest (method=forest) |
| bias_field |  | no |  |  | Optional output of the estimated bias field that was subtracted |
| output_se |  | no |  |  | Output coefficient-uncertainty SE raster of the bias model, sqrt(x' Cov x) (method=regression, 1 sigma, excludes residual variance) |
| output_leverage |  | no |  |  | Output extrapolation-distance raster d = sqrt(n*h - 1) in fit-sd units (method=regression) |
| fit_json |  | no |  |  | JSON file persisting the fit (n, s2, coefficients, covariance, transforms; method=regression) |
| spline_tension | double | no |  | 40.0 | v.surf.rst tension for the spline bias field (method=spline) |
| spline_smooth | double | no |  | 5.0 | v.surf.rst smoothing for the spline bias field (method=spline; oversmoothing is the safe direction for a long-wavelength field) |
| spline_npoints | integer | no |  | 50000 | Stable cells sampled as spline fit points (method=spline; deterministic seed) |
| spline_res | double | no |  | 10.0 | Interpolation resolution (m) for the spline bias field, resampled bilinearly to the analysis grid (method=spline) |
| log_predictors | string | no | yes |  | Predictors to log-transform before z-scoring (must be listed in predictors; explicit, never data-triggered) |
| window | integer | no |  | 21 | Window size in cells for the local bias field (method=forest) |
| trim_low | double | no |  | 2.5 | Lower trimming percentile for the local bias core (method=forest) |
| trim_high | double | no |  | 97.5 | Upper trimming percentile for the local bias core (method=forest) |

## Source map

- `r.dem.bias.py`: `cleanup@162`, `zscore@181`, `sample_stable_cells@224`, `fit_ols@253`, `quad_expression@297`, `correct_regression@318`, `correct_forest@456`, `correct_spline@510`, `main@600`
- `tests/conftest.py`: `session@9`
- `tests/r_dem_bias_test.py`: `_exists@4`, `_univar@8`, `test_forest_bump_removed@15`, `test_forest_leaves_unmasked_cells_unchanged@36`, `test_regression_reduces_variance@60`, `test_regression_output_se@78`, `test_regression_se_pointwise@142`, `test_log_fallback_recorded_as_linear@192`, `test_spline_removes_smooth_bump@224`

## Documentation found in the project

<!-- source: r.dem.bias.html -->

## DESCRIPTION

*r.dem.bias* removes terrain-correlated systematic bias that remains in a DEM of Difference (DoD) after rigid co-registration. Alignment tools such as *r.dem.coregister*, *r.dem.nk*, and *r.dem.icp* remove translation and rotation, but a residual elevation difference often still varies with terrain (for example a positive canopy bump in forest, or error that scales with slope, roughness, or point density). This tool models that residual and subtracts it.

Three methods are provided through the **method** option.

### method=regression

Fits a multivariable linear model of the DoD on z-scored terrain predictors over stable terrain, then subtracts the fitted surface from the full DoD.

- The dependent variable is the DoD restricted to the **stable_mask** region.
- Each **predictors** raster is standardized to zero mean and unit variance, on a log scale for the predictors named in **log_predictors** (positive values only; a predictor carrying non-positive values falls back to the linear scale with a warning). Log transforms are explicit, never data-triggered.
- An ordinary-least-squares fit (numpy, on sampled stable cells; above 2 million cells a deterministic subsample is drawn) estimates the intercept, per-predictor coefficients, and the coefficient covariance, and the fitted bias field `b0 + sum(b_i * z_i)` is subtracted from the DoD.
- The optional **output_se** raster is the 1-sigma coefficient uncertainty of the bias model, `sqrt(x' Cov x)` on the transformed predictors. It deliberately excludes the residual variance `s2` so downstream quadratures (*r.dem.lod* **sigma_extra**, *r.dem.errprop* **sigma**) do not double count. The covariance is iid OLS and understates coefficient uncertainty under spatially correlated residuals.
- The optional **output_leverage** raster is the extrapolation distance `d = sqrt(n*h - 1)` in fit-sd units, the distance-from-control map: coefficient uncertainty cannot express model-form error under extrapolation.
- The optional **fit_json** file persists the whole fit (n, residual variance, intercept, coefficients, covariance matrix, applied transforms) so a reported correction can be reproduced without refitting.

Predictor rasters are typically produced by *r.dem.stats* (slope, roughness, landform diversity, local sigma) together with a reference-DEM uncertainty surface.

### method=spline

Interpolates the stable-cell residuals into a smooth spatial bias field with *v.surf.rst* and subtracts it; no terrain predictors, no collinearity pathologies. The field is fit from **spline_npoints** randomly sampled stable cells (deterministic seed) at the coarse **spline_res** resolution with **spline_tension** and **spline_smooth**, then resampled bilinearly to the analysis grid. Most trustworthy near stable cells; validate with a holdout before trusting extrapolation.

### method=forest

Estimates a local trimmed-median bias field over a masked subset of cells (classically a forest canopy bump) and subtracts it.

- Within the **mask** region the DoD is trimmed to its \[**trim_low**, **trim_high**\] percentile core to exclude outliers.
- A moving-window median of that core over a **window**-cell window gives the local bias field.
- Outside the mask the bias field is zero, so unmasked cells are unchanged.

However, a local trimmed median cannot separate a canopy bump from real elevation change, so any deposition or scour inside **mask** is removed along with the bias. Keep known and suspected change areas out of the mask, using the footprint from a coarse *r.dem.screen* pass where one is available.

## NOTES

The optional **bias_field** output stores the estimated correction surface that was subtracted, which is useful for inspection and reporting.

For `method=regression` the corrected DoD is NULL wherever any predictor is NULL (the fitted surface is undefined there); **output_se** follows the same predictor-driven NULL pattern, and is defined even where the input DoD is NULL.

The mask used by `method=forest` is applied through a temporary mask context and is removed automatically; the user's existing mask and computational region are left untouched. Intermediate rasters are removed on exit.

## EXAMPLES

The commands below use the example scene built in the *[r.dem](r.dem.html)* toolset manual, which is derived from the North Carolina sample dataset. Build it there first.

The scene carries three bias components, and each method removes a different one. Chain them: no single method removes all three.

Start with the long-wavelength dome, fitted from the stable cells and interpolated across the map:

<div class="code">

    g.region raster=elev_lid792_1m

    r.dem.bias dod=dod_raw output=dod_spline method=spline \
        stable_mask=stable_terrain bias_field=bias_spline

</div>

Then the canopy bump, estimated as a local trimmed median under the forest mask:

<div class="code">

    r.dem.bias dod=dod_spline output=dod_debiased method=forest \
        mask=forest window=21

</div>

The residual on stable terrain falls from 0.17 m to under 0.01 m, and the residual over forest falls from 1.68 m to under 0.01 m.

The regression path models the bias against terrain predictors instead, keeping the coefficient uncertainty for the uncertainty budget downstream:

<div class="code">

    r.dem.bias dod=dod_raw output=dod_regression method=regression \
        predictors=roughness stable_mask=stable_terrain \
        output_se=bias_se output_leverage=bias_leverage \
        fit_json=bias_fit.json

</div>

<div align="center" style="margin: 10px">

[<img src="r_dem_bias_methods.png" data-border="0" width="600" alt="r.dem.bias example" />](r_dem_bias_methods.png)  
*Figure: Raw DoD carrying the survey bias, the fitted spline bias field, and the difference after the spline and forest stages.*

</div>

## SEE ALSO

*[r.dem](r.dem.html)*, *[r.dem.coregister](r.dem.coregister.html)*, *[r.dem.errprop](r.dem.errprop.html)*, *[r.dem.stats](r.dem.stats.html)*, *[r.neighbors](r.neighbors.html)*, *[v.surf.rst](v.surf.rst.html)*

## AUTHORS

Corey T. White, Center for Geospatial Analytics, NC State University

<!-- source: r.dem.bias.md -->

## DESCRIPTION

*r.dem.bias* removes terrain-correlated systematic bias that remains in a DEM
of Difference (DoD) after rigid co-registration. Alignment tools such as
*r.dem.coregister*, *r.dem.nk*, and *r.dem.icp* remove translation and rotation,
but a residual elevation difference often still varies with terrain (for
example a positive canopy bump in forest, or error that scales with slope,
roughness, or point density). This tool models that residual and subtracts it.

Three methods are provided through the **method** option.

### method=regression

Fits a multivariable linear model of the DoD on z-scored terrain predictors
over stable terrain, then subtracts the fitted surface from the full DoD.

- The dependent variable is the DoD restricted to the **stable_mask** region.
- Each **predictors** raster is standardized to zero mean and unit variance,
  on a log scale for the predictors named in **log_predictors** (positive
  values only; a predictor with non-positive values falls back to the linear
  scale with a warning).
- An ordinary-least-squares fit (numpy, on sampled stable cells; above 2
  million cells a deterministic subsample is drawn) estimates the intercept,
  per-predictor coefficients, and the coefficient covariance, and the fitted
  bias field `b0 + sum(b_i * z_i)` is subtracted from the DoD.
- The optional **output_se** raster is the 1-sigma coefficient-uncertainty
  term of the bias model, `sqrt(x' Cov x)` evaluated on the transformed
  predictors. It deliberately excludes the residual variance `s2` (reported
  in the raster metadata and the message stream) so that downstream
  quadratures (*r.dem.lod* **sigma_extra**, *r.dem.errprop* **sigma**) can
  combine it with local dispersion and registration terms without double
  counting. The covariance is iid OLS: under spatially
  correlated residuals it understates coefficient uncertainty, so treat the
  magnitude as a lower bound pending an autocorrelation-aware covariance.
- The optional **output_leverage** raster is the extrapolation distance
  `d = sqrt(n*h - 1)` in fit-sd units (Mahalanobis distance of each cell
  from the fit-cell predictor mean). It is independent of `n` and of the
  covariance assumptions, and is the honest "distance from control" map:
  coefficient uncertainty cannot express model-form error under
  extrapolation, which must be checked out-of-sample.
- The optional **fit_json** file persists the whole fit (`n_fit`, residual
  variance `s2_m2`, intercept, per-predictor coefficients, the coefficient
  covariance matrix, the applied transforms, and `max_fit_cells`) so a
  reported correction can be reproduced or re-applied without refitting.
- Log transforms are explicit via **log_predictors**; the earlier
  data-triggered skew rule was removed because a region-scoped statistic
  crossing a threshold must not silently change the model form (and a log
  of datum-referenced elevation would make the model datum-dependent).

Predictor rasters are typically produced by *r.dem.stats* (slope, roughness,
landform diversity, local sigma) together with a reference-DEM uncertainty
surface.

### method=spline

Interpolates the stable-cell residuals into a smooth spatial bias field with
*v.surf.rst* and subtracts it. This models the systematic error as what it
physically is, a smooth surface over the map (photogrammetric doming),
rather than a function of terrain predictors, and therefore has no
collinearity pathologies. The field is fit from **spline_npoints** randomly
sampled stable cells (deterministic seed) at the coarse **spline_res**
resolution (the error is long-wavelength) with **spline_tension** and
**spline_smooth**, then resampled bilinearly to the analysis grid.
Splines interpolate well and extrapolate poorly, so the correction is most
trustworthy near the stable cells; validate against independent data
(holdout) before trusting it far from control.

### method=forest

Estimates a local trimmed-median bias field over a masked subset of cells
(classically a forest canopy bump) and subtracts it.

- Within the **mask** region the DoD is trimmed to its
  [**trim_low**, **trim_high**] percentile core to exclude outliers.
- A moving-window median of that core over a **window**-cell window gives the
  local bias field.
- Outside the mask the bias field is zero, so unmasked cells are unchanged.

However, a local trimmed median cannot separate a canopy bump from real elevation
change, so any deposition or scour inside **mask** is removed along with the
bias. Keep known and suspected change areas out of the mask, using the
footprint from a coarse *r.dem.screen* pass where one is available.

## NOTES

The optional **bias_field** output stores the estimated correction surface that
was subtracted, which is useful for inspection and reporting.

For `method=regression` the corrected DoD is NULL wherever any predictor is
NULL (the fitted surface is undefined there); **output_se** follows the same
predictor-driven NULL pattern, and is defined even where the input DoD is
NULL.

The mask used by `method=forest` is applied through a temporary mask context and
is removed automatically; the user's existing mask and computational region are
left untouched. Intermediate rasters are removed on exit.

## EXAMPLES

The commands below use the example scene built in the
*[r.dem](r.dem.md)* toolset manual, which is derived from the North
Carolina sample dataset. Build it there first.

The scene carries three bias components, and each method removes a
different one. Chain them: no single method removes all three.

Start with the long-wavelength dome, fitted from the stable cells and
interpolated across the map:

```sh
g.region raster=elev_lid792_1m

r.dem.bias dod=dod_raw output=dod_spline method=spline \
    stable_mask=stable_terrain bias_field=bias_spline
```

Then the canopy bump, estimated as a local trimmed median under the forest
mask:

```sh
r.dem.bias dod=dod_spline output=dod_debiased method=forest \
    mask=forest window=21
```

The residual on stable terrain falls from 0.17 m to under 0.01 m, and the
residual over forest falls from 1.68 m to under 0.01 m.

The regression path models the bias against terrain predictors instead,
keeping the coefficient uncertainty for the uncertainty budget downstream:

```sh
r.dem.bias dod=dod_raw output=dod_regression method=regression \
    predictors=roughness stable_mask=stable_terrain \
    output_se=bias_se output_leverage=bias_leverage \
    fit_json=bias_fit.json
```

![r.dem.bias example](r_dem_bias_methods.png)  
*Figure: Raw DoD carrying the survey bias, the fitted spline bias field, and
the difference after the spline and forest stages.*

## SEE ALSO

*[r.dem](r.dem.md)*,
*[r.dem.coregister](r.dem.coregister.md)*,
*[r.dem.errprop](r.dem.errprop.md)*,
*[r.dem.stats](r.dem.stats.md)*,
*[r.neighbors](r.neighbors.md)*,
*[v.surf.rst](v.surf.rst.md)*

## AUTHORS

Corey T. White, Center for Geospatial Analytics, NC State University

