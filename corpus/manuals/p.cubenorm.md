<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.cubenorm*** - Column/row normalisation for planetary pushbroom images.  
Divides each column (or row with -r flag) by its mean or median, then multiplies by the global mean to preserve overall brightness. Removes systematic detector-sensitivity variations.

## KEYWORDS

[Planetary](Planetary.html), [Noise & Calibration](topic_Noise_&_Calibration.html), [normalisation](keywords.html#normalisation), [pushbroom](keywords.html#pushbroom), [calibration](keywords.html#calibration)

## SYNOPSIS

<div id="name">

**p.cubenorm**  

</div>

**p.cubenorm --help**  

<div id="synopsis">

**p.cubenorm** \[-**r**\] **input**=*name* **output**=*name* \[**statistic**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Normalise by row instead of column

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
Name of input raster map

**output**=*name* **\[required\]**  
Name for output raster map

**statistic**=*string*  
Statistic to normalise by

Options: *mean, median*

Default: *mean*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*p.cubenorm* normalises a raster by dividing each line (or sample) by its statistical summary (mean or median) and multiplying by the overall image mean. This removes cross-track or along-track sensitivity variations caused by detector-to-detector differences that survive flat-field calibration.

Normalisation direction: **lines** (per-line normalisation, removes along-track variations) or **samples** (per-sample, removes cross-track variations).

## <span id="notes">NOTES</span>

For multi-band data, apply *p.cubenorm* independently to each band of the imagery group or use the **group** input option to process all bands at once.

## <span id="examples">EXAMPLES</span>

Normalise CRISM bands per-sample to remove across-track brightness gradients:

<div class="code">

    p.cubenorm input=crism_band73 direction=samples \
        estimator=median output=crism_band73_norm

</div>

## <span id="references">REFERENCES</span>

- Eliason, E. M. (1992). "Production of digital image models using the ISIS system." *Lunar and Planetary Science Conference*, 23, 331-332.
- Becker, K. J., Anderson, J. A., Sides, S. H., et al. (2013). "Cassini ISS Geometric Calibration of the Wide Angle Camera." *Lunar and Planetary Science Conference*, 44, Abstract \#2845.
- Sides, S. H., Becker, T. L., Becker, K. J., et al. (2017). "The USGS Integrated Software for Imagers and Spectrometers (ISIS3) Instrument Support, New Capabilities, and Releases." *Lunar and Planetary Science Conference*, 48, Abstract \#2739.
- USGS Astrogeology Science Center. "ISIS3 cubenorm Application." <https://isis.astrogeology.usgs.gov/Application/presentation/Tabbed/cubenorm/cubenorm.html>

## <span id="see-also">SEE ALSO</span>

*[p.dstripe](p.dstripe.html), [p.bandnorm](p.bandnorm.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.cubenorm source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.cubenorm) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.cubenorm))

Latest change: Wednesday Jun 10 16:04:42 2026 in commit: b1a0e1bb2af44a90ca4cb419a7e5a8776cd07058

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
