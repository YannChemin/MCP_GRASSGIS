<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.desmear*** - Correct frame-transfer readout smear in planetary framing cameras.  
Removes the smear signal accumulated during frame-transfer readout (common in Viking, Galileo SSI, Voyager images). The smear contribution per row is proportional to the image mean and the ratio of exposure time to readout time.

## KEYWORDS

[Planetary](Planetary.html), [Noise & Calibration](topic_Noise_&_Calibration.html), [smear](keywords.html#smear), [framing camera](keywords.html#framing%20camera), [calibration](keywords.html#calibration)

## SYNOPSIS

<div id="name">

**p.desmear**  

</div>

**p.desmear --help**  

<div id="synopsis">

**p.desmear** **input**=*name* **output**=*name* **exposure_time**=*float* **readout_time**=*float* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of input raster map

**output**=*name* **\[required\]**  
Name for output raster map

**exposure_time**=*float* **\[required\]**  
Image exposure time \[ms\]

**readout_time**=*float* **\[required\]**  
Frame readout time \[ms\]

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

*p.desmear* corrects image smear caused by sensor readout during spacecraft motion. In push-broom or TDI (time-delay integration) cameras, finite readout time combined with spacecraft motion causes each pixel to accumulate signal over a range of ground positions, producing a motion blur (smear) in the along-track direction.

The correction models smear as a convolution with a rectangular (boxcar) kernel of length **smear_lines** in the along-track direction and deconvolves using a recursive filter. The smear length in pixels depends on the frame rate, line time, and spacecraft velocity.

## <span id="notes">NOTES</span>

Desmearing is most critical for MESSENGER MDIS (frame camera) and HiRISE (TDI line scanner) products near spacecraft manoeuvres.

## <span id="examples">EXAMPLES</span>

Desmear a MESSENGER MDIS frame image (smear length ≈ 3 pixels):

<div class="code">

    p.desmear input=mdis_nac_raw smear_lines=3 direction=line \
        output=mdis_nac_desmeared

</div>

## <span id="references">REFERENCES</span>

- Bannister, R.A. et al. (2016). Desmearing of TDI imager data. *Proc. SPIE* 9977:997713. doi:[10.1117/12.2236952](https://doi.org/10.1117/12.2236952)

## <span id="see-also">SEE ALSO</span>

*[p.dstripe](p.dstripe.html), [p.cubenorm](p.cubenorm.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.desmear source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.desmear) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.desmear))

Latest change: Wednesday Jun 10 16:04:42 2026 in commit: b1a0e1bb2af44a90ca4cb419a7e5a8776cd07058

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
