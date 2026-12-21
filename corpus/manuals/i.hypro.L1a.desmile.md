<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hypro.L1a.desmile*** - Corrects the smile of a radiance cube: resamples every detector column onto the nominal wavelengths.

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [smile](keywords.html#smile), [L1a](keywords.html#L1a)

## SYNOPSIS

<div id="name">

**i.hypro.L1a.desmile**  

</div>

**i.hypro.L1a.desmile --help**  

<div id="synopsis">

**i.hypro.L1a.desmile** \[-**z**\] **input**=*name* **smile**=*name* **output**=*name* \[**memory**=*memory in MB*\] \[**nprocs**=*integer*\] \[**precision**=*bits*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-z**  
Set negative radiance to zero, as HyPro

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
Radiance cube of one camera (i.hypro.L1a.radiance)

**smile**=*name* **\[required\]**  
Smile table: measured centre wavelength of every band and detector column (i.hypro.L1a.smile, or HyPro \_SmileEffect)

**output**=*name* **\[required\]**  
Radiance on the nominal wavelengths

**memory**=*memory in MB*  
Maximum memory to be used (in MB)

Cache size for raster rows

Default: *300*

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

**precision**=*bits*  
Mantissa bits kept in the output cube (0-23, or max for lossless)

Default: *14*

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

*i.hypro.L1a.desmile* corrects the smile of a radiance cube (from *i.hypro.L1a.radiance*). The smile is the variation of a band's centre wavelength across the detector: a pushbroom camera measures band *b* at a slightly different wavelength in every detector column. The smile table (**smile**, from *i.hypro.L1a.smile* or HyPro's `_SmileEffect`) gives the measured centre of every band in every column; the spectrum of every pixel is interpolated linearly from its column's centres onto the nominal wavelengths of the cube.

The correction must be applied to each camera before the two are merged, while the detector columns are still the image columns.

Values outside the measured range of their column (at the ends of the spectrum) are null, and null values in the input (bad detector pixels) are left out of the interpolation. Negative radiance is kept; **-z** sets it to zero, as HyPro does.

The smile table is an ENVI file, float32, band-sequential, with the bands as lines and the detector columns as samples; its first band is the centre wavelength (nm), its second the band width.

The output cube keeps **precision** mantissa bits of each value (14 by default; **precision**=max for lossless): the other bits are zeroed, a change of less than 2\<sup\>-14\</sup\> (6.1e-5) of the value, far below the sensor noise, and the lossless tile compression then stores the cube in about two thirds of the space (Hourtin SWIR radiance: 1.9 instead of 2.8 GB). Fewer bits save a little more (12 bits: 2.4e-4, 1.8 GB). Nulls are unchanged.

## <span id="notes">NOTES</span>

The interpolation is that of HyPro `Radiometry.resample_rdn` (scipy `interp1d`, linear, on float32 data). With **-z**, the radiance of the Hourtin S620 image and HyPro's own smile table give HyPro's `_ResampledRdn` bit for bit, over all 916 million values.

The i.hypro plan mentioned a cubic interpolation; HyPro interpolates linearly, and so does this module.

## <span id="examples">EXAMPLES</span>

<div class="code">

    i.hypro.L1a.desmile input=hourtin_d2f4_02_swir_rdn \
        smile=hourtin_d2f4_02_swir_smile output=hourtin_d2f4_02_swir_rdn_ds

</div>

## <span id="see-also">SEE ALSO</span>

*[i.hypro](i.hypro.html), [i.hypro.L1a.radiance](i.hypro.L1a.radiance.html), [i.hypro.L1a.smile](i.hypro.L1a.smile.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.hypro.L1a.desmile source code](https://github.com/OSGeo/grass-addons/tree/dev/i.hypro/i.hypro.L1a.desmile) ([history](https://github.com/OSGeo/grass-addons/commits/dev/i.hypro/i.hypro.L1a.desmile))

Latest change: Tuesday Sep 29 20:06:23 2026 in commit: d65d1ec098649a443c0dddf9bc6c5c5461e30fe5

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
