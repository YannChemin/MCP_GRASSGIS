# i.hyper.targetdetect

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/i.hyper.targetdetect`
> **Language**: make, python. Entry point: `i.hyper.targetdetect.py`.
> **Status**: local source; not necessarily published online.

Detects known target spectra in a hyperspectral cube (matched filter, ACE, CEM, SAM) and scores detection against false alarms from true footprints.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| target |  |  |  |  | CSV of target spectra: wavelength (nm) then one column per target, with a header row |
| targets | string | no | yes |  | Target columns to use (default: all) |
| method | string | no | yes | ace,mf | ace;Adaptive coherence (cosine) estimator;mf;Matched filter, unit gain on the full target;cem;Constrained energy minimisation;sam;Spectral angle (cosine of the angle, no background model) |
| output | string | yes |  |  | Base name for score maps <output>_<method> (and <output>_<method>_target with several targets) |
| mask |  | no |  |  | Raster whose non-null, non-zero cells form the background sample (default: whole cube) |
| exclude | double | no |  | 0.01 | Share of the highest matched-filter scores dropped from the background in a second pass |
| shrinkage | double | no |  | 0.001 | Diagonal loading of the background covariance, as a share of its mean variance |
| wavelengths | string | no |  |  | Wavelength window used for detection (nm), e.g. 420-1350,1450-1700 |
| truth |  | no |  |  | True target footprints (areas) for scoring |
| min_fraction | double | no |  | 0.25 | Footprint share above which a pixel counts as a target pixel in pixel scoring |
| far | double | no |  |  | False-alarm rate (false pixels per km2) that sets the detection threshold per method |
| threshold | double | no | yes |  | Detection threshold, one value or one per method (instead of far=) |
| report |  | no |  |  | JSON report (scores, thresholds, per-target detection, detection by footprint share) |
| roc |  | no |  |  | CSV of detection probability against false-alarm rate, per method |

## Source map

- `i.hyper.targetdetect.py`: `import_deps@154`, `load_hyper_meta@171`, `band_axis@188`, `parse_windows@203`, `read_targets@218`, `resample_target@247`, `background_stats@264`, `scores@274`, `truth_table@304`, `truth_attributes@345`, `detect@356`, `evaluate@391`, `main@492`
- `tests/targetdetect_test.py`: `td@23`, `background@31`, `test_mf_unit_gain_and_zero_mean@37`, `test_ace_bounded_and_cem_unit_gain@48`, `test_resample_target_flat_and_windows@60`, `test_read_targets@72`, `write_envi@80`, `test_module_detects_planted_targets@105`

## Documentation found in the project

<!-- source: i.hyper.targetdetect.html -->

## DESCRIPTION

*i.hyper.targetdetect* searches a hyperspectral cube for known target spectra (paints, fabrics, materials) without knowing where the targets are, and, when their true footprints are given, measures how many it finds against how many false alarms it raises.

Four detectors are available (**method**):

- **ace**: adaptive coherence estimator, the squared cosine between pixel and target after whitening by the background covariance, signed by the matched filter. It lies between -1 and 1 and does not depend on the pixel's brightness.
- **mf**: matched filter, scaled so that a pixel equal to the target scores 1 and the background mean 0. For a target filling a share f of a pixel over a typical background it scores about f.
- **cem**: constrained energy minimisation, unit gain on the target with the least output energy over the scene (correlation matrix, not centred).
- **sam**: cosine of the spectral angle, with no background model, for comparison.

The background mean and covariance come from the whole cube, or from the cells of **mask**. A second pass drops the share **exclude** of pixels that look most like any target (matched filter), so that targets do not inflate the background statistics. The covariance gets a diagonal loading of **shrinkage** times its mean variance.

The target spectra come from a CSV file (**target**): a header row, then the wavelength in nm in the first column and one reflectance column per target. Every target is convolved with the Gaussian response of each cube band (FWHM from the cube metadata). With several targets, the score map holds the best score over the targets and a second map `<output>_<method>_target` tells which target gave it.

## SCORING AGAINST TRUE FOOTPRINTS

With **truth**, a vector of target footprints (areas, for example the vehicles written by *i.land*), the footprints are rasterised ten times finer than the cube, which gives the share of each pixel that each footprint covers. Then, for each method:

- **pixel AUC**: area under the ROC curve between pixels covered at least **min_fraction** and pixels not touched by any footprint (pixels partly covered below **min_fraction** take no part);
- **detection threshold**: either given (**threshold**) or set so that the background pixels above it are **far** per km2;
- **per-target detection**: a footprint is detected when any pixel it touches scores at or above the threshold. The report lists every footprint with its attributes, its largest pixel share and its best score, and counts detections by pixel share (0-0.25, 0.25-0.5, 0.5-0.75, 0.75-1): this is the sub-pixel detection curve;
- **false alarms**: background pixels above the threshold, as pixels and as 8-connected clusters per km2.

**roc** writes, per method, the detection probability (per footprint and per pixel) against the false-alarm rate over a sweep of thresholds. `<output>_<method>_hits` marks the cells at or above the threshold whenever a threshold is known.

Nothing in the scoring uses the footprints to choose where to look: the detection is blind, which is what makes the false-alarm rate meaningful.

## NOTES

The detectors assume that the background is one population. Over a mixed scene (fields, woods, roads) a global covariance makes the matched filter and ACE weaker than with a local or class-wise background; **mask** restricts the background to one cover type.

Score maps are 2D rasters on the cube's grid; the computational region is set to the cube for the run and restored afterwards.

## EXAMPLES

### Vehicle paints in a simulated scene, at 10 false pixels per km2

<div class="code">

    i.hyper.targetdetect input=site_hyp target=paints.csv method=ace,mf,cem,sam \
      output=site_td truth=site_vehicles far=10 report=site_td.json roc=site_roc.csv

</div>

### Fixed thresholds, no truth

<div class="code">

    i.hyper.targetdetect input=scene target=tarp.csv method=ace,mf output=tarp \
      threshold=0.5,0.6

</div>

### Background from grassland only

<div class="code">

    r.mapcalc "grass_mask = if(landcover == 5, 1, null())"
    i.hyper.targetdetect input=scene target=paints.csv output=td mask=grass_mask

</div>

## SEE ALSO

*[i.hyper.import](i.hyper.import.html), [i.hyper.sensorsim](i.hyper.sensorsim.html), [i.hyper.speclookup](i.hyper.speclookup.html), [i.land](i.land.html)*

## REFERENCES

- Manolakis, D., Shaw, G. (2002). Detection algorithms for hyperspectral imaging applications. *IEEE Signal Processing Magazine* 19(1), 29-43.
- Kraut, S., Scharf, L. L., McWhorter, L. T. (2001). Adaptive subspace detectors. *IEEE Transactions on Signal Processing* 49(1), 1-16.
- Harsanyi, J. C. (1993). *Detection and classification of subpixel spectral signatures in hyperspectral image sequences*. PhD thesis, University of Maryland Baltimore County.
- Kruse, F. A. et al. (1993). The spectral image processing system (SIPS). *Remote Sensing of Environment* 44, 145-163.

## AUTHORS

Yann Chemin

<!-- source: i.hyper.targetdetect.md -->

## DESCRIPTION

*i.hyper.targetdetect* searches a hyperspectral cube for known target
spectra (paints, fabrics, materials) without knowing where the targets
are, and, when their true footprints are given, measures how many it
finds against how many false alarms it raises.

Four detectors are available (**method**):

- **ace**: adaptive coherence estimator, the squared cosine between
  pixel and target after whitening by the background covariance, signed
  by the matched filter. It lies between -1 and 1 and does not depend on
  the pixel's brightness.
- **mf**: matched filter, scaled so that a pixel equal to the target
  scores 1 and the background mean 0. For a target filling a share f of a
  pixel over a typical background it scores about f.
- **cem**: constrained energy minimisation, unit gain on the target with
  the least output energy over the scene (correlation matrix, not
  centred).
- **sam**: cosine of the spectral angle, with no background model, for
  comparison.

The background mean and covariance come from the whole cube, or from the
cells of **mask**. A second pass drops the share **exclude** of pixels
that look most like any target (matched filter), so that targets do not
inflate the background statistics. The covariance gets a diagonal
loading of **shrinkage** times its mean variance.

The target spectra come from a CSV file (**target**): a header row, then
the wavelength in nm in the first column and one reflectance column per
target. Every target is convolved with the Gaussian response of each
cube band (FWHM from the cube metadata). With several targets, the score
map holds the best score over the targets and a second map
`<output>_<method>_target` tells which target gave it.

## SCORING AGAINST TRUE FOOTPRINTS

With **truth**, a vector of target footprints (areas, for example the
vehicles written by *i.land*), the footprints are rasterised ten times
finer than the cube, which gives the share of each pixel that each
footprint covers. Then, for each method:

- **pixel AUC**: area under the ROC curve between pixels covered at
  least **min_fraction** and pixels not touched by any footprint
  (pixels partly covered below **min_fraction** take no part);
- **detection threshold**: either given (**threshold**) or set so that
  the background pixels above it are **far** per km2;
- **per-target detection**: a footprint is detected when any pixel it
  touches scores at or above the threshold. The report lists every
  footprint with its attributes, its largest pixel share and its best
  score, and counts detections by pixel share (0-0.25, 0.25-0.5,
  0.5-0.75, 0.75-1): this is the sub-pixel detection curve;
- **false alarms**: background pixels above the threshold, as pixels and
  as 8-connected clusters per km2.

**roc** writes, per method, the detection probability (per footprint and
per pixel) against the false-alarm rate over a sweep of thresholds.
`<output>_<method>_hits` marks the cells at or above the threshold
whenever a threshold is known.

Nothing in the scoring uses the footprints to choose where to look: the
detection is blind, which is what makes the false-alarm rate
meaningful.

## NOTES

The detectors assume that the background is one population. Over a
mixed scene (fields, woods, roads) a global covariance makes the
matched filter and ACE weaker than with a local or class-wise
background; **mask** restricts the background to one cover type.

Score maps are 2D rasters on the cube's grid; the computational region
is set to the cube for the run and restored afterwards.

## EXAMPLES

### Vehicle paints in a simulated scene, at 10 false pixels per km2

```sh
i.hyper.targetdetect input=site_hyp target=paints.csv method=ace,mf,cem,sam \
  output=site_td truth=site_vehicles far=10 report=site_td.json roc=site_roc.csv
```

### Fixed thresholds, no truth

```sh
i.hyper.targetdetect input=scene target=tarp.csv method=ace,mf output=tarp \
  threshold=0.5,0.6
```

### Background from grassland only

```sh
r.mapcalc "grass_mask = if(landcover == 5, 1, null())"
i.hyper.targetdetect input=scene target=paints.csv output=td mask=grass_mask
```

## SEE ALSO

*[i.hyper.import](i.hyper.import.md),
[i.hyper.sensorsim](i.hyper.sensorsim.md),
[i.hyper.speclookup](i.hyper.speclookup.md),
[i.land](i.land.md)*

## REFERENCES

- Manolakis, D., Shaw, G. (2002). Detection algorithms for hyperspectral
  imaging applications. *IEEE Signal Processing Magazine* 19(1), 29-43.
- Kraut, S., Scharf, L. L., McWhorter, L. T. (2001). Adaptive subspace
  detectors. *IEEE Transactions on Signal Processing* 49(1), 1-16.
- Harsanyi, J. C. (1993). *Detection and classification of subpixel
  spectral signatures in hyperspectral image sequences*. PhD thesis,
  University of Maryland Baltimore County.
- Kruse, F. A. et al. (1993). The spectral image processing system
  (SIPS). *Remote Sensing of Environment* 44, 145-163.

## AUTHORS

Yann Chemin

