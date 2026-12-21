<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#how-a-depth-is-measured" class="toc">How a depth is measured</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#what-this-module-is-calibrated-for,-and-what-it-is-not" class="toc">What this module is calibrated for, and what it is not</a>
  - <a href="#detection-limit" class="toc">Detection limit</a>
  - <a href="#which-features-a-cube-can-resolve" class="toc">Which features a cube can resolve</a>
  - <a href="#cross-checking-with-uncertainty=" class="toc">Cross-checking with uncertainty=</a>
  - <a href="#performance" class="toc">Performance</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#map-dissolved-ree-in-a-water-body" class="toc">Map dissolved REE in a water body</a>
  - <a href="#keep-every-feature&#39;s-own-estimate-and-the-disagreement-between-them" class="toc">Keep every feature's own estimate and the disagreement between them</a>
  - <a href="#use-only-the-two-strongest-features,-and-keep-sub-threshold-values" class="toc">Use only the two strongest features, and keep sub-threshold values</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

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

### <span id="how-a-depth-is-measured">How a depth is measured</span>

For each feature the module takes a **local** continuum, not a whole-spectrum convex hull:

1.  The bands inside a **window=** wide window centred on the feature are selected (10 nm in the original work, e.g. 785-795 nm for the 790 nm feature).
2.  The continuum is the straight line between the two outermost bands of that window.
3.  For every band in between, the depth is `1 - R_band / R_continuum`, with the continuum evaluated at that band's own wavelength.
4.  The feature's depth is the deepest of those, which is the band bottom wherever it falls inside the window.

This is the definition the coefficients were fitted against, so a depth measured any other way — in particular with a continuum drawn across the whole spectrum, as *i.hyper.continuum* does — is **not** interchangeable with it, and the table above would no longer apply.

Because a depth is a ratio of two reflectances, a cube stored as scaled integers (reflectance x 10000, as *i.hyper.import* writes) needs no rescaling: the factor cancels.

## <span id="notes">NOTES</span>

### <span id="what-this-module-is-calibrated-for,-and-what-it-is-not">What this module is calibrated for, and what it is not</span>

The calibration relates absorption depth to REE **dissolved in water**, measured in the laboratory on filtered samples in a beaker, lit by a lamp at 30 degrees and referenced to a Spectralon panel. Two consequences are worth being blunt about:

- **Over land the numbers mean nothing.** Give **water_mask=** so that only water pixels carry a value. Without it the module warns once and computes everywhere, which is useful for inspection and misleading as a product.
- **An airborne or satellite pixel is not a beaker.** Between the water and the sensor sit the atmosphere, the water surface and whatever the water column and bottom contribute. The module applies a laboratory calibration to whatever reflectance it is given; it cannot tell that the geometry has changed. Treat the output as a relative indicator to be validated against samples before it is read as a concentration.

### <span id="detection-limit">Detection limit</span>

Below a total REE concentration of about **0.075 g/L** the six features are not developed enough to measure, which is the limit the original samples established. **detection_limit=** nulls everything below it by default. That is a high bar: it is met in mine leachate ponds and in streams directly polluted by them, and not in ordinary surface water. A map that comes back empty is the expected result outside a mining area, and the module says so rather than leaving an all-null raster unexplained.

Setting `detection_limit=0` keeps every value, including the negative concentrations the linear model returns where a feature has no depth at all.

### <span id="which-features-a-cube-can-resolve">Which features a cube can resolve</span>

A feature needs at least three bands inside its window: two shoulders and one candidate for the band bottom. With the default `window=10`, that asks for a spectral sampling of about 5 nm or finer. A 10 nm-sampled sensor resolves none of the six and the module says which, rather than returning a plausible-looking map built on one band. Widening **window=** will make the features "fit", but it changes the depths and therefore invalidates the coefficients — the honest answer for a coarse sensor is that it cannot see these features.

The features themselves are dominated by Nd(3+). Of the 15 REE, Pr, Nd and Sm track the depths most closely (r² \> 0.98), and **Ce does not track them at all** (r² \< 0.03), since it is not in the 3+ state in these solutions. A map of "total REE" from these features is therefore weighted towards the light REE and is blind to cerium.

### <span id="cross-checking-with-uncertainty=">Cross-checking with uncertainty=</span>

The six features are independent measurements of the same quantity. **uncertainty=** writes the standard deviation of their estimates, which is the cheapest available check: where it is much larger than the published standard error of prediction (about 0.05 g/L), the pixel is not behaving like the calibration samples, whatever the mean says.

### <span id="performance">Performance</span>

Only the bands the chosen features need are extracted from the cube, each once, with *r3.cross.rast*. For the six default features on a finely sampled cube that is a few dozen 2D slices out of several hundred bands, not a full *r3.to.rast* pass. Progress is reported through GRASS's own mechanism, which the MetaMonitor shim (<https://github.com/YannChemin/MetaMonitor>) forwards.

## <span id="examples">EXAMPLES</span>

### <span id="map-dissolved-ree-in-a-water-body">Map dissolved REE in a water body</span>

<div class="code">

    g.region raster_3d=cube -p3
    i.hyper.ree input=cube water_mask=water output=ree_total

</div>

### <span id="keep-every-feature's-own-estimate-and-the-disagreement-between-them">Keep every feature's own estimate and the disagreement between them</span>

<div class="code">

    i.hyper.ree input=cube water_mask=water output=ree_total \
        depth_prefix=ree_depth concentration_prefix=ree_conc \
        uncertainty=ree_sd units=mg/l

</div>

### <span id="use-only-the-two-strongest-features,-and-keep-sub-threshold-values">Use only the two strongest features, and keep sub-threshold values</span>

<div class="code">

    i.hyper.ree input=cube water_mask=water output=ree_weak \
        features=574,790 detection_limit=0

</div>

## <span id="references">REFERENCES</span>

- Dai, J., Wang, D., Wang, R., Chen, Z. (2013). Quantitative estimation of concentrations of dissolved rare earth elements using reflectance spectroscopy. *Journal of Applied Remote Sensing*, 7(1), 073513. [DOI: 10.1117/1.JRS.7.073513](https://doi.org/10.1117/1.JRS.7.073513)
- Rowan, L.C., Kingston, M.J., Crowley, J.K. (1986). Spectral reflectance of carbonatites and related alkalic igneous rocks. *Economic Geology*, 81(4), 857-871.
- Clark, R.N. (1999). Spectroscopy of rocks and minerals, and principles of spectroscopy. In *Remote Sensing for the Earth Sciences*, Wiley, 3-58.

## <span id="see-also">SEE ALSO</span>

*[i.hyper.continuum](i.hyper.continuum.html)*, *[i.hyper.geology](i.hyper.geology.html)*, *[i.hyper.import](i.hyper.import.html)*, *[i.hyper.methane](i.hyper.methane.html)*, *[i.hyper.spectroscopy](i.hyper.spectroscopy.html)*, *[r.series](r.series.html)*, *[r3.cross.rast](r3.cross.rast.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin
