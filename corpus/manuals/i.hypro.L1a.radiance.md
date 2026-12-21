<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hypro.L1a.radiance*** - Converts an L0 HySpex cube of digital numbers to at-sensor radiance.

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [radiometry](keywords.html#radiometry), [calibration](keywords.html#calibration), [L1a](keywords.html#L1a)

## SYNOPSIS

<div id="name">

**i.hypro.L1a.radiance**  

</div>

**i.hypro.L1a.radiance --help**  

<div id="synopsis">

**i.hypro.L1a.radiance** \[-**z**\] **input**=*name* **output**=*name* \[**correction**=*name*\] \[**bad_pixels**=*string*\] \[**memory**=*memory in MB*\] \[**nprocs**=*integer*\] \[**precision**=*bits*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
L0 cube of digital numbers (i.hypro.L0.import)

**output**=*name* **\[required\]**  
Radiance cube, mW/(cm^2 sr um)

**correction**=*name*  
Empirical per-band correction factors: rows of wavelength (nm) and factor

**bad_pixels**=*string*  
Detector pixels listed as bad in the header

Options: *null, keep*

Default: *null*

**null**: Null in every frame

**keep**: Converted like the others, as HyPro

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

*i.hypro.L1a.radiance* converts an L0 HySpex cube of digital numbers (from *i.hypro.L0.import*) to at-sensor radiance, in mW/(cm² sr µm), with the radiometric calibration of the camera's binary header, which *i.hypro.L0.import* keeps with the cube. For every frame, band and sample:

<div class="code">

    L = h c / (t A Ω) · 100 · ((DN − dark) / RE / (QE · SF)) / (Δλ · λ)

</div>

- *dark* is the dark frame. When the header holds a post-flight dark frame as well as the pre-flight one, *dark* drifts linearly from the first to the second over the flight (frame / number of frames).
- *RE* is the per-pixel response and *QE* the per-band quantum efficiency; *SF* is the scaling factor.
- *t* is the integration time, *A* the aperture area and *Ω* the pixel solid angle (pixel size across by along track).
- *λ* is the band wavelength and *Δλ* the spacing to the next band (the last band repeats the previous spacing).

**correction** gives empirical per-band factors: rows of wavelength (nm) and factor, `#` for comments. They are interpolated linearly at each band and held constant beyond the table, with a warning. The factors HyPro uses are in `calibration/radiometry/hypro_empirical_rad_correction.txt`.

**bad_pixels** handles the detector pixels the header lists as bad: `null` (default) makes them null in every frame; `keep` converts them like the others, as HyPro does. With **-z**, negative radiance (dark noise) is set to zero, as HyPro does; by default it is kept.

The output keeps the cube's geometry and bands. Its metadata records TOA radiance, product level L1a and the calibration choices (dark frame, empirical correction, negative values, bad pixels).

The output cube keeps **precision** mantissa bits of each value (14 by default; **precision**=max for lossless): the other bits are zeroed, a change of less than 2\<sup\>-14\</sup\> (6.1e-5) of the value, far below the sensor noise, and the lossless tile compression then stores the cube in about two thirds of the space (Hourtin SWIR radiance: 1.9 instead of 2.8 GB). Fewer bits save a little more (12 bits: 2.4e-4, 1.8 GB). Nulls are unchanged.

## <span id="notes">NOTES</span>

With **-z**, **bad_pixels**=keep and the HyPro correction table, the radiance equals HyPro `Radiometry.dn2rdn_Hyspex` bit for bit: on Hourtin, all 916 million values of the S620 image and 69 million values sampled across the V1240 image equal HyPro's `_RawRdn`.

Differences from HyPro by default:

- Bad pixels are null. The Mjolnir S620 SN7141 header lists 740 of them (0.25% of the detector); in flight their mean differs from their neighbours by a median of 12 times the usual spread, and each one is a stripe along the image in one band. The V1240 SN5106 header lists none.
- Negative radiance is kept: setting it to zero biases dark targets upwards. On Hourtin V1240, 0.2% of the values are negative, up to 3% in the first and last bands.

The HyPro correction table covers 411 to 2449 nm. The V1240 bands below 411 nm and the S620 bands above 2449 nm take the end factors (1.498 and 1.514).

On Hourtin, the V1240 cube (6121 frames x 1392 samples x 488 bands) takes 290 s and the S620 cube (3059 x 640 x 468) 70 s, most of it reading and writing the cubes.

## <span id="examples">EXAMPLES</span>

<div class="code">

    # Radiance with the i.hypro defaults.
    i.hypro.L1a.radiance input=hourtin_d2f4_02_vnir_L0 \
        output=hourtin_d2f4_02_vnir_rdn

    # As HyPro: empirical correction, negative values set to zero, bad
    # pixels kept.
    i.hypro.L1a.radiance -z input=hourtin_d2f4_02_swir_L0 \
        output=hourtin_d2f4_02_swir_rdn bad_pixels=keep \
        correction=calibration/radiometry/hypro_empirical_rad_correction.txt

</div>

## <span id="see-also">SEE ALSO</span>

*[i.hypro](i.hypro.html), [i.hypro.L0.import](i.hypro.L0.import.html), [i.hypro.L1b.ortho](i.hypro.L1b.ortho.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.hypro.L1a.radiance source code](https://github.com/OSGeo/grass-addons/tree/dev/i.hypro/i.hypro.L1a.radiance) ([history](https://github.com/OSGeo/grass-addons/commits/dev/i.hypro/i.hypro.L1a.radiance))

Latest change: Tuesday Sep 29 20:06:23 2026 in commit: d65d1ec098649a443c0dddf9bc6c5c5461e30fe5

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
