# i.hyper.ree

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/i.hyper.ree`
> **Language**: make, python. Entry point: `i.hyper.ree.py`.
> **Status**: local source; not necessarily published online.

Estimate dissolved rare earth element (REE) concentration in water from the depth of the diagnostic REE absorption features

## Interface (from parser directives / C definitions)

Flags:

- `-k` Keep the extracted band slices and intermediate rasters (for debugging)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input |  | yes |  |  | Input hyperspectral 3D raster map (from i.hyper.import) covering the visible and near-infrared |
| water_mask |  | no |  |  | Raster restricting the computation to water pixels; cells null here are null in every output. The calibration is for dissolved REE in water and means nothing over land, so this is strongly recommended |
| output |  | yes |  |  | Output total dissolved REE concentration raster |
| depth_prefix |  | no |  |  | Write the per-feature absorption depth as <prefix>_<wavelength>, one raster per feature |
| concentration_prefix |  | no |  |  | Write each feature's own concentration estimate as <prefix>_<wavelength>, before they are combined |
| uncertainty |  | no |  |  | Output raster holding the standard deviation of the per-feature concentration estimates, in the same units as output=. Features disagreeing by more than the published standard error of prediction mark pixels where the model is out of its depth |
| features | double | no | yes | 443,520,574,736,790,861 | Centre wavelengths (nanometers) of the diagnostic REE absorption features to use. Only the six calibrated ones are accepted |
| window | double | no |  | 10.0 | Width (nanometers) of the local continuum window centred on each feature. The published calibration used 10 nm; widening it to fit a coarser sensor changes the depths and so invalidates the coefficients |
| method | string | no |  | mean | How the per-feature concentration estimates are combined into output= |
| units | string | no |  | g/l | Units of the concentration outputs. The calibration is in g/L; the others are a plain rescaling |
| detection_limit | double | no |  | 0.075 | Total REE concentration (g/L) below which output cells are set to null. The published detection limit is 0.075 g/L; below it the absorption features are not developed enough to measure. Set to 0 to keep every value, including the negative ones the linear model returns where there is no feature |

## Source map

- `i.hyper.ree.py`: `_cleanup@168`, `_tmp@179`, `load_band_wavelengths@185`, `select_feature_bands@253`, `extract_slice@269`, `feature_depth@297`, `main@342`
- `tests/i_hyper_ree_test.py`: `wavelengths@45`, `spectrum@49`, `write_cube@61`, `run@91`, `run_expect_failure@108`, `read2d@121`, `ds@126`, `test_depth_recovers_what_was_injected@136`, `test_concentration_follows_the_published_calibration@154`, `test_units_rescale_the_output@170`, `test_detection_limit_nulls_what_is_below_it@184`, `test_water_mask_restricts_every_output@194`, `test_uncertainty_is_the_spread_between_features@213`, `test_coarse_sampling_is_refused_not_approximated@230`, `test_uncalibrated_feature_is_refused@240`

## Documentation found in the project

<!-- source: i.hyper.ree.html -->

## DESCRIPTION

*i.hyper.ree* estimates the concentration of **dissolved rare earth elements (REE)** in water from a hyperspectral cube, by measuring the depth of the diagnostic REE absorption features and converting each depth into a concentration with a published linear calibration.

Rare earth ions in the 3+ state absorb light at a set of very narrow, wavelength-stable positions, caused by electronic transitions within the 4f configuration. Unlike the broad vibrational features of most minerals, these are a few nanometres wide and sit at fixed wavelengths, so their *depth* is a direct measure of how much absorber the light passed through. The module uses the six features Dai et al. (2013) calibrated against ICP-MS measurements of leachate and stream water from rare earth mines in Jiangxi, China:

| Feature (nm) | Slope  | Intercept | r²     | Standard error of prediction |
|--------------|--------|-----------|--------|------------------------------|
| 443          | 40.092 | -0.0160   | 0.9719 | 0.0545 g/L                   |
| 520          | 20.677 | +0.0128   | 0.9791 | 0.0470 g/L                   |
| 574          | 15.703 | -0.0057   | 0.9753 | 0.0511 g/L                   |
| 736          | 29.295 | -0.2549   | 0.9673 | 0.0588 g/L                   |
| 790          | 10.835 | +0.0088   | 0.9738 | 0.0526 g/L                   |
| 861          | 26.062 | +0.0293   | 0.9726 | 0.0538 g/L                   |

Each gives `concentration (g/L) = slope x depth + intercept`, and **method=** combines the per-feature estimates into **output=**.

### How a depth is measured

For each feature the module takes a **local** continuum, not a whole-spectrum convex hull:

1.  The bands inside a **window=** wide window centred on the feature are selected (10 nm in the original work, e.g. 785-795 nm for the 790 nm feature).
2.  The continuum is the straight line between the two outermost bands of that window.
3.  For every band in between, the depth is `1 - R_band / R_continuum`, with the continuum evaluated at that band's own wavelength.
4.  The feature's depth is the deepest of those, which is the band bottom wherever it falls inside the window.

This is the definition the coefficients were fitted against, so a depth measured any other way — in particular with a continuum drawn across the whole spectrum, as *i.hyper.continuum* does — is **not** interchangeable with it, and the table above would no longer apply.

Because a depth is a ratio of two reflectances, a cube stored as scaled integers (reflectance x 10000, as *i.hyper.import* writes) needs no rescaling: the factor cancels.

## NOTES

### What this module is calibrated for, and what it is not

The calibration relates absorption depth to REE **dissolved in water**, measured in the laboratory on filtered samples in a beaker, lit by a lamp at 30 degrees and referenced to a Spectralon panel. Two consequences are worth being blunt about:

- **Over land the numbers mean nothing.** Give **water_mask=** so that only water pixels carry a value. Without it the module warns once and computes everywhere, which is useful for inspection and misleading as a product.
- **An airborne or satellite pixel is not a beaker.** Between the water and the sensor sit the atmosphere, the water surface and whatever the water column and bottom contribute. The module applies a laboratory calibration to whatever reflectance it is given; it cannot tell that the geometry has changed. Treat the output as a relative indicator to be validated against samples before it is read as a concentration.

### Detection limit

Below a total REE concentration of about **0.075 g/L** the six features are not developed enough to measure, which is the limit the original samples established. **detection_limit=** nulls everything below it by default. That is a high bar: it is met in mine leachate ponds and in streams directly polluted by them, and not in ordinary surface water. A map that comes back empty is the expected result outside a mining area, and the module says so rather than leaving an all-null raster unexplained.

Setting `detection_limit=0` keeps every value, including the negative concentrations the linear model returns where a feature has no depth at all.

### Which features a cube can resolve

A feature needs at least three bands inside its window: two shoulders and one candidate for the band bottom. With the default `window=10`, that asks for a spectral sampling of about 5 nm or finer. A 10 nm-sampled sensor resolves none of the six and the module says which, rather than returning a plausible-looking map built on one band. Widening **window=** will make the features "fit", but it changes the depths and therefore invalidates the coefficients — the honest answer for a coarse sensor is that it cannot see these features.

The features themselves are dominated by Nd(3+). Of the 15 REE, Pr, Nd and Sm track the depths most closely (r² \> 0.98), and **Ce does not track them at all** (r² \< 0.03), since it is not in the 3+ state in these solutions. A map of "total REE" from these features is therefore weighted towards the light REE and is blind to cerium.

### Cross-checking with uncertainty=

The six features are independent measurements of the same quantity. **uncertainty=** writes the standard deviation of their estimates, which is the cheapest available check: where it is much larger than the published standard error of prediction (about 0.05 g/L), the pixel is not behaving like the calibration samples, whatever the mean says.

### Performance

Only the bands the chosen features need are extracted from the cube, each once, with *r3.cross.rast*. For the six default features on a finely sampled cube that is a few dozen 2D slices out of several hundred bands, not a full *r3.to.rast* pass. Progress is reported through GRASS's own mechanism, which the MetaMonitor shim (<https://github.com/YannChemin/MetaMonitor>) forwards.

## EXAMPLES

### Map dissolved REE in a water body

<div class="code">

    g.region raster_3d=cube -p3
    i.hyper.ree input=cube water_mask=water output=ree_total

</div>

### Keep every feature's own estimate and the disagreement between them

<div class="code">

    i.hyper.ree input=cube water_mask=water output=ree_total \
        depth_prefix=ree_depth concentration_prefix=ree_conc \
        uncertainty=ree_sd units=mg/l

</div>

### Use only the two strongest features, and keep sub-threshold values

<div class="code">

    i.hyper.ree input=cube water_mask=water output=ree_weak \
        features=574,790 detection_limit=0

</div>

## REFERENCES

- Dai, J., Wang, D., Wang, R., Chen, Z. (2013). Quantitative estimation of concentrations of dissolved rare earth elements using reflectance spectroscopy. *Journal of Applied Remote Sensing*, 7(1), 073513. [DOI: 10.1117/1.JRS.7.073513](https://doi.org/10.1117/1.JRS.7.073513)
- Rowan, L.C., Kingston, M.J., Crowley, J.K. (1986). Spectral reflectance of carbonatites and related alkalic igneous rocks. *Economic Geology*, 81(4), 857-871.
- Clark, R.N. (1999). Spectroscopy of rocks and minerals, and principles of spectroscopy. In *Remote Sensing for the Earth Sciences*, Wiley, 3-58.

## SEE ALSO

*[i.hyper.continuum](i.hyper.continuum.html)*, *[i.hyper.geology](i.hyper.geology.html)*, *[i.hyper.import](i.hyper.import.html)*, *[i.hyper.methane](i.hyper.methane.html)*, *[i.hyper.spectroscopy](i.hyper.spectroscopy.html)*, *[r.series](r.series.html)*, *[r3.cross.rast](r3.cross.rast.html)*

## AUTHORS

Yann Chemin

<!-- source: i.hyper.ree.md -->

## DESCRIPTION

*i.hyper.ree* estimates the concentration of **dissolved rare earth
elements (REE)** in water from a hyperspectral cube, by measuring the depth
of the diagnostic REE absorption features and converting each depth into a
concentration with a published linear calibration.

Rare earth ions in the 3+ state absorb light at a set of very narrow,
wavelength-stable positions, caused by electronic transitions within the 4f
configuration. Unlike the broad vibrational features of most minerals, these
are a few nanometres wide and sit at fixed wavelengths, so their *depth* is
a direct measure of how much absorber the light passed through. The module
uses the six features Dai et al. (2013) calibrated against ICP-MS
measurements of leachate and stream water from rare earth mines in Jiangxi,
China:

| Feature (nm) | Slope | Intercept | r² | Standard error of prediction |
|---|---|---|---|---|
| 443 | 40.092 | -0.0160 | 0.9719 | 0.0545 g/L |
| 520 | 20.677 | +0.0128 | 0.9791 | 0.0470 g/L |
| 574 | 15.703 | -0.0057 | 0.9753 | 0.0511 g/L |
| 736 | 29.295 | -0.2549 | 0.9673 | 0.0588 g/L |
| 790 | 10.835 | +0.0088 | 0.9738 | 0.0526 g/L |
| 861 | 26.062 | +0.0293 | 0.9726 | 0.0538 g/L |

Each gives `concentration (g/L) = slope x depth + intercept`, and
**method=** combines the per-feature estimates into **output=**.

### How a depth is measured

For each feature the module takes a **local** continuum, not a
whole-spectrum convex hull:

1. The bands inside a **window=** wide window centred on the feature are
   selected (10 nm in the original work, e.g. 785-795 nm for the 790 nm
   feature).
2. The continuum is the straight line between the two outermost bands of
   that window.
3. For every band in between, the depth is `1 - R_band / R_continuum`,
   with the continuum evaluated at that band's own wavelength.
4. The feature's depth is the deepest of those, which is the band bottom
   wherever it falls inside the window.

This is the definition the coefficients were fitted against, so a depth
measured any other way — in particular with a continuum drawn across the
whole spectrum, as *i.hyper.continuum* does — is **not** interchangeable
with it, and the table above would no longer apply.

Because a depth is a ratio of two reflectances, a cube stored as scaled
integers (reflectance x 10000, as *i.hyper.import* writes) needs no
rescaling: the factor cancels.

## NOTES

### What this module is calibrated for, and what it is not

The calibration relates absorption depth to REE **dissolved in water**,
measured in the laboratory on filtered samples in a beaker, lit by a lamp at
30 degrees and referenced to a Spectralon panel. Two consequences are worth
being blunt about:

- **Over land the numbers mean nothing.** Give **water_mask=** so that only
  water pixels carry a value. Without it the module warns once and computes
  everywhere, which is useful for inspection and misleading as a product.
- **An airborne or satellite pixel is not a beaker.** Between the water and
  the sensor sit the atmosphere, the water surface and whatever the water
  column and bottom contribute. The module applies a laboratory calibration
  to whatever reflectance it is given; it cannot tell that the geometry has
  changed. Treat the output as a relative indicator to be validated against
  samples before it is read as a concentration.

### Detection limit

Below a total REE concentration of about **0.075 g/L** the six features are
not developed enough to measure, which is the limit the original samples
established. **detection_limit=** nulls everything below it by default. That
is a high bar: it is met in mine leachate ponds and in streams directly
polluted by them, and not in ordinary surface water. A map that comes back
empty is the expected result outside a mining area, and the module says so
rather than leaving an all-null raster unexplained.

Setting `detection_limit=0` keeps every value, including the negative
concentrations the linear model returns where a feature has no depth at all.

### Which features a cube can resolve

A feature needs at least three bands inside its window: two shoulders and
one candidate for the band bottom. With the default `window=10`, that asks
for a spectral sampling of about 5 nm or finer. A 10 nm-sampled sensor
resolves none of the six and the module says which, rather than returning a
plausible-looking map built on one band. Widening **window=** will make the
features "fit", but it changes the depths and therefore invalidates the
coefficients — the honest answer for a coarse sensor is that it cannot see
these features.

The features themselves are dominated by Nd(3+). Of the 15 REE, Pr, Nd and
Sm track the depths most closely (r² > 0.98), and **Ce does not track them
at all** (r² < 0.03), since it is not in the 3+ state in these solutions. A
map of "total REE" from these features is therefore weighted towards the
light REE and is blind to cerium.

### Cross-checking with uncertainty=

The six features are independent measurements of the same quantity.
**uncertainty=** writes the standard deviation of their estimates, which is
the cheapest available check: where it is much larger than the published
standard error of prediction (about 0.05 g/L), the pixel is not behaving
like the calibration samples, whatever the mean says.

### Performance

Only the bands the chosen features need are extracted from the cube, each
once, with *r3.cross.rast*. For the six default features on a finely
sampled cube that is a few dozen 2D slices out of several hundred bands,
not a full *r3.to.rast* pass. Progress is reported through GRASS's own
mechanism, which the MetaMonitor shim
(<https://github.com/YannChemin/MetaMonitor>) forwards.

## EXAMPLES

### Map dissolved REE in a water body

```sh
g.region raster_3d=cube -p3
i.hyper.ree input=cube water_mask=water output=ree_total
```

### Keep every feature's own estimate and the disagreement between them

```sh
i.hyper.ree input=cube water_mask=water output=ree_total \
    depth_prefix=ree_depth concentration_prefix=ree_conc \
    uncertainty=ree_sd units=mg/l
```

### Use only the two strongest features, and keep sub-threshold values

```sh
i.hyper.ree input=cube water_mask=water output=ree_weak \
    features=574,790 detection_limit=0
```

## REFERENCES

- Dai, J., Wang, D., Wang, R., Chen, Z. (2013). Quantitative estimation of
  concentrations of dissolved rare earth elements using reflectance
  spectroscopy. *Journal of Applied Remote Sensing*, 7(1), 073513.
  [DOI: 10.1117/1.JRS.7.073513](https://doi.org/10.1117/1.JRS.7.073513)
- Rowan, L.C., Kingston, M.J., Crowley, J.K. (1986). Spectral reflectance of
  carbonatites and related alkalic igneous rocks. *Economic Geology*, 81(4),
  857-871.
- Clark, R.N. (1999). Spectroscopy of rocks and minerals, and principles of
  spectroscopy. In *Remote Sensing for the Earth Sciences*, Wiley, 3-58.

## SEE ALSO

*[i.hyper.continuum](i.hyper.continuum.md)*,
*[i.hyper.geology](i.hyper.geology.md)*,
*[i.hyper.import](i.hyper.import.md)*,
*[i.hyper.methane](i.hyper.methane.md)*,
*[i.hyper.spectroscopy](i.hyper.spectroscopy.md)*,
*[r.series](r.series.md)*,
*[r3.cross.rast](r3.cross.rast.md)*

## AUTHORS

Yann Chemin

