<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hyper.targetdetect*** - Detects known target spectra in a hyperspectral cube (matched filter, ACE, CEM, SAM) and scores detection against false alarms from true footprints.

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [target detection](keywords.html#target%20detection), [matched filter](keywords.html#matched%20filter), [ROC](keywords.html#ROC)

## SYNOPSIS

<div id="name">

**i.hyper.targetdetect**  

</div>

**i.hyper.targetdetect --help**  

<div id="synopsis">

**i.hyper.targetdetect** **input**=*name* **target**=*name* \[**targets**=*string*\[,*string*,...\]\] \[**method**=*string*\[,*string*,...\]\] **output**=*string* \[**mask**=*name*\] \[**exclude**=*float*\] \[**shrinkage**=*float*\] \[**wavelengths**=*string*\] \[**truth**=*name*\] \[**min_fraction**=*float*\] \[**far**=*float*\] \[**threshold**=*float*\[,*float*,...\]\] \[**report**=*name*\] \[**roc**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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
Reflectance 3D raster with wavelength metadata (i.hyper.import compatible)

**target**=*name* **\[required\]**  
CSV of target spectra: wavelength (nm) then one column per target, with a header row

**targets**=*string\[,*string*,...\]*  
Target columns to use (default: all)

**method**=*string\[,*string*,...\]*  
Detectors to run

Options: *ace, mf, cem, sam*

Default: *ace,mf*

**ace**: Adaptive coherence (cosine) estimator

**mf**: Matched filter, unit gain on the full target

**cem**: Constrained energy minimisation

**sam**: Spectral angle (cosine of the angle, no background model)

**output**=*string* **\[required\]**  
Base name for score maps \<output\>\_\<method\> (and \<output\>\_\<method\>\_target with several targets)

**mask**=*name*  
Raster whose non-null, non-zero cells form the background sample (default: whole cube)

**exclude**=*float*  
Share of the highest matched-filter scores dropped from the background in a second pass

Options: *0.0-0.5*

Default: *0.01*

**shrinkage**=*float*  
Diagonal loading of the background covariance, as a share of its mean variance

Default: *0.001*

**wavelengths**=*string*  
Wavelength window used for detection (nm), e.g. 420-1350,1450-1700

**truth**=*name*  
Name of input vector map

True target footprints (areas) for scoring

**min_fraction**=*float*  
Footprint share above which a pixel counts as a target pixel in pixel scoring

Options: *0.0-1.0*

Default: *0.25*

**far**=*float*  
False-alarm rate (false pixels per km2) that sets the detection threshold per method

**threshold**=*float\[,*float*,...\]*  
Detection threshold, one value or one per method (instead of far=)

**report**=*name*  
JSON report (scores, thresholds, per-target detection, detection by footprint share)

**roc**=*name*  
CSV of detection probability against false-alarm rate, per method

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#scoring-against-true-footprints" class="toc">SCORING AGAINST TRUE FOOTPRINTS</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#vehicle-paints-in-a-simulated-scene,-at-10-false-pixels-per-km2" class="toc">Vehicle paints in a simulated scene, at 10 false pixels per km2</a>
  - <a href="#fixed-thresholds,-no-truth" class="toc">Fixed thresholds, no truth</a>
  - <a href="#background-from-grassland-only" class="toc">Background from grassland only</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.hyper.targetdetect* searches a hyperspectral cube for known target spectra (paints, fabrics, materials) without knowing where the targets are, and, when their true footprints are given, measures how many it finds against how many false alarms it raises.

Four detectors are available (**method**):

- **ace**: adaptive coherence estimator, the squared cosine between pixel and target after whitening by the background covariance, signed by the matched filter. It lies between -1 and 1 and does not depend on the pixel's brightness.
- **mf**: matched filter, scaled so that a pixel equal to the target scores 1 and the background mean 0. For a target filling a share f of a pixel over a typical background it scores about f.
- **cem**: constrained energy minimisation, unit gain on the target with the least output energy over the scene (correlation matrix, not centred).
- **sam**: cosine of the spectral angle, with no background model, for comparison.

The background mean and covariance come from the whole cube, or from the cells of **mask**. A second pass drops the share **exclude** of pixels that look most like any target (matched filter), so that targets do not inflate the background statistics. The covariance gets a diagonal loading of **shrinkage** times its mean variance.

The target spectra come from a CSV file (**target**): a header row, then the wavelength in nm in the first column and one reflectance column per target. Every target is convolved with the Gaussian response of each cube band (FWHM from the cube metadata). With several targets, the score map holds the best score over the targets and a second map `<output>_<method>_target` tells which target gave it.

## <span id="scoring-against-true-footprints">SCORING AGAINST TRUE FOOTPRINTS</span>

With **truth**, a vector of target footprints (areas, for example the vehicles written by *i.land*), the footprints are rasterised ten times finer than the cube, which gives the share of each pixel that each footprint covers. Then, for each method:

- **pixel AUC**: area under the ROC curve between pixels covered at least **min_fraction** and pixels not touched by any footprint (pixels partly covered below **min_fraction** take no part);
- **detection threshold**: either given (**threshold**) or set so that the background pixels above it are **far** per km2;
- **per-target detection**: a footprint is detected when any pixel it touches scores at or above the threshold. The report lists every footprint with its attributes, its largest pixel share and its best score, and counts detections by pixel share (0-0.25, 0.25-0.5, 0.5-0.75, 0.75-1): this is the sub-pixel detection curve;
- **false alarms**: background pixels above the threshold, as pixels and as 8-connected clusters per km2.

**roc** writes, per method, the detection probability (per footprint and per pixel) against the false-alarm rate over a sweep of thresholds. `<output>_<method>_hits` marks the cells at or above the threshold whenever a threshold is known.

Nothing in the scoring uses the footprints to choose where to look: the detection is blind, which is what makes the false-alarm rate meaningful.

## <span id="notes">NOTES</span>

The detectors assume that the background is one population. Over a mixed scene (fields, woods, roads) a global covariance makes the matched filter and ACE weaker than with a local or class-wise background; **mask** restricts the background to one cover type.

Score maps are 2D rasters on the cube's grid; the computational region is set to the cube for the run and restored afterwards.

## <span id="examples">EXAMPLES</span>

### <span id="vehicle-paints-in-a-simulated-scene,-at-10-false-pixels-per-km2">Vehicle paints in a simulated scene, at 10 false pixels per km2</span>

<div class="code">

    i.hyper.targetdetect input=site_hyp target=paints.csv method=ace,mf,cem,sam \
      output=site_td truth=site_vehicles far=10 report=site_td.json roc=site_roc.csv

</div>

### <span id="fixed-thresholds,-no-truth">Fixed thresholds, no truth</span>

<div class="code">

    i.hyper.targetdetect input=scene target=tarp.csv method=ace,mf output=tarp \
      threshold=0.5,0.6

</div>

### <span id="background-from-grassland-only">Background from grassland only</span>

<div class="code">

    r.mapcalc "grass_mask = if(landcover == 5, 1, null())"
    i.hyper.targetdetect input=scene target=paints.csv output=td mask=grass_mask

</div>

## <span id="see-also">SEE ALSO</span>

*[i.hyper.import](i.hyper.import.html), [i.hyper.sensorsim](i.hyper.sensorsim.html), [i.hyper.speclookup](i.hyper.speclookup.html), [i.land](i.land.html)*

## <span id="references">REFERENCES</span>

- Manolakis, D., Shaw, G. (2002). Detection algorithms for hyperspectral imaging applications. *IEEE Signal Processing Magazine* 19(1), 29-43.
- Kraut, S., Scharf, L. L., McWhorter, L. T. (2001). Adaptive subspace detectors. *IEEE Transactions on Signal Processing* 49(1), 1-16.
- Harsanyi, J. C. (1993). *Detection and classification of subpixel spectral signatures in hyperspectral image sequences*. PhD thesis, University of Maryland Baltimore County.
- Kruse, F. A. et al. (1993). The spectral image processing system (SIPS). *Remote Sensing of Environment* 44, 145-163.

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.hyper.targetdetect source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/i.hyper.targetdetect) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/i.hyper.targetdetect))

Accessed: Wednesday Dec 02 18:26:10 2026

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
