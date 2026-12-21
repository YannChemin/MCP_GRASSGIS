<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.dstripe*** - Remove detector-stripe noise from a planetary pushbroom image.  
Corrects column (or row, with -r flag) stripe noise inherent in pushbroom-sensor data. Method 'subtract': removes per-column mean; Method 'divide': divides by per-column mean (flat-field). The global mean is preserved after correction.

## KEYWORDS

[Planetary](Planetary.html), [Noise & Calibration](topic_Noise_&_Calibration.html), [noise removal](keywords.html#noise%20removal), [pushbroom](keywords.html#pushbroom), [stripes](keywords.html#stripes)

## SYNOPSIS

<div id="name">

**p.dstripe**  

</div>

**p.dstripe --help**  

<div id="synopsis">

**p.dstripe** \[-**r**\] **input**=*name* **output**=*name* \[**method**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Remove row stripes instead of column stripes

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

**method**=*string*  
Destriping method

Options: *subtract, divide*

Default: *subtract*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*p.dstripe* removes detector stripe noise from a planetary raster. Striping arises from detector-to-detector gain and offset differences in line-scan or push-broom sensors. The algorithm estimates the stripe pattern as the column-wise (or row-wise) mean or median across all lines, then subtracts it from each line.

A low-pass filter can be applied to the estimated stripe profile before subtraction to preserve large-scale brightness gradients while still removing the high-frequency periodic noise.

Destriping direction: **columns** (along-track striping, default) or **rows** (across-track striping).

## <span id="examples">EXAMPLES</span>

Destripe a THEMIS VIS image (column striping):

<div class="code">

    p.dstripe input=themis_vis_raw direction=columns \
        estimator=median output=themis_vis_destriped

</div>

## <span id="references">REFERENCES</span>

- Crisp, D. et al. (1991). The dark side of Venus: Near-infrared images from the Anglo-Australian Observatory. *Science* 253:1263–1266. doi:[10.1126/science.253.5025.1263](https://doi.org/10.1126/science.253.5025.1263)

- Wegener, M. (1991). Destriping multisensor imagery. *International Journal of Remote Sensing* 12(7):1601–1603.

## <span id="notes">NOTES</span>

The stripe profile is estimated from the median (or mean) column statistics before subtraction. For images with strong large-scale brightness gradients, set `sigma` to at least twice the expected stripe-free gradient wavelength to avoid subtracting real signal. Apply *p.cubenorm* for gain-and-offset correction of multi-band cubes before running *p.dstripe*.

## <span id="see-also">SEE ALSO</span>

*[p.desmear](p.desmear.html), [p.cubenorm](p.cubenorm.html), [r.neighbors](https://grass.osgeo.org/grass-stable/manuals/r.neighbors.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.dstripe source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.dstripe) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.dstripe))

Latest change: Wednesday Jun 10 16:04:42 2026 in commit: b1a0e1bb2af44a90ca4cb419a7e5a8776cd07058

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
