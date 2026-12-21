<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hyper.specresamp*** - Spectral resampling of hyperspectral imagery.

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [resampling](keywords.html#resampling)

## SYNOPSIS

<div id="name">

**i.hyper.specresamp**  

</div>

**i.hyper.specresamp --help**  

<div id="synopsis">

**i.hyper.specresamp** \[-**iv**\] **input**=*name* \[**reference**=*name*\] **output**=*name* \[**method**=*string*\] \[**wavelengths**=*string*\] \[**fwhm**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-i**  
Print resampling plan and exit (info mode)

**-v**  
Use only valid bands from input metadata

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
Input hyperspectral 3D raster map

**reference**=*name*  
Reference 3D raster map (reads target wavelengths from its metadata)

**output**=*name* **\[required\]**  
Output resampled 3D raster map

**method**=*string*  
Resampling method

Options: *gaussian, linear, nearest*

Default: *gaussian*

**wavelengths**=*string*  
Output wavelength ranges (e.g. 400-700,700-2500) or explicit comma-separated values

**fwhm**=*string*  
FWHM (nm) per range for Gaussian (e.g. 8.3,11.5). Also sets band spacing within range.

</div>

<div class="toc">

#### Table of contents

<a href="#description" class="toc">DESCRIPTION</a>

<a href="#methods" class="toc">METHODS</a>

- <a href="#gaussian-convolution-(default)" class="toc">Gaussian convolution (default)</a>
- <a href="#linear-interpolation" class="toc">Linear interpolation</a>
- <a href="#nearest-neighbour" class="toc">Nearest neighbour</a>

<a href="#notes" class="toc">NOTES</a>

<a href="#examples" class="toc">EXAMPLES</a>

- <a href="#resample-prisma-to-enmap-spectral-configuration-using-a-reference-raster" class="toc">Resample PRISMA to EnMAP spectral configuration using a reference raster</a>
- <a href="#resample-using-custom-uniform-wavelength-ranges" class="toc">Resample using custom uniform wavelength ranges</a>
- <a href="#print-resampling-plan-without-executing" class="toc">Print resampling plan without executing</a>
- <a href="#linear-interpolation" class="toc">Linear interpolation</a>
- <a href="#nearest-neighbour" class="toc">Nearest neighbour</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.hyper.specresamp* performs spectral resampling of a hyperspectral 3D raster map (`raster_3d`). The module takes a hyperspectral cube imported with [i.hyper.import](i.hyper.import.html) and produces a new 3D raster whose spectral bands are arranged on a user-defined wavelength grid.

This is useful when harmonizing data from different sensors with different spectral sampling, or when simulating a multispectral sensor from hyperspectral data.

## <span id="methods">METHODS</span>

Three resampling methods are available:

### <span id="gaussian-convolution-(default)">Gaussian convolution (default)</span>

Each output band is computed as a weighted average of input bands based on a Gaussian spectral response function (SRF) centered on the target wavelength. The width of the Gaussian is controlled by the FWHM parameter (Schlapfer et al. 1999). This approach is physically motivated and best suited for sensor simulation or when spectral response fidelity is important.

### <span id="linear-interpolation">Linear interpolation</span>

A fast method where each output band is linearly interpolated between the two nearest input bands. This produces a smooth spectral curve and is appropriate when speed is preferred over exact response function matching.

### <span id="nearest-neighbour">Nearest neighbour</span>

Each output band takes the value of the input band whose center wavelength is closest to the target. Useful for quick band thinning or band selection without any spectral mixing.

## <span id="notes">NOTES</span>

- **No extrapolation:** Output wavelengths are strictly limited to the spectral range of the input raster. Any target wavelength outside the input range is silently omitted. To resample to a wider spectral range, ensure the input raster covers the desired output range.
- For example, when resampling EnMAP (418.4-2445.3 nm) to PRISMA (407.0-2497.1 nm), PRISMA bands below 418.4 nm or above 2445.3 nm will be omitted from the output.
- When using the `-v` flag, bands marked as invalid in the input metadata (e.g., strong water vapor absorption or sensor artifacts) are excluded from the resampling.
- The `-i` flag prints a resampling plan showing input/output band counts, spectral ranges, method, and FWHM parameters without executing the resampling.

## <span id="examples">EXAMPLES</span>

### <span id="resample-prisma-to-enmap-spectral-configuration-using-a-reference-raster">Resample PRISMA to EnMAP spectral configuration using a reference raster</span>

    i.hyper.specresamp input=prisma@PERMANENT reference=enmap@PERMANENT \
        output=prisma_enmap_gauss method=gaussian -v

### <span id="resample-using-custom-uniform-wavelength-ranges">Resample using custom uniform wavelength ranges</span>

    i.hyper.specresamp input=prisma output=prisma_resampled \
        wavelengths=400-700,700-2500 fwhm=8.3,11.5 method=gaussian

This generates bands on a uniform grid with step = FWHM per range (e.g., 400-700 nm with 8.3 nm spacing, 700-2500 nm with 11.5 nm spacing). These FWHM values are typical of the EnMAP sensor (VNIR ~8.3 nm, SWIR ~11.5 nm).

### <span id="print-resampling-plan-without-executing">Print resampling plan without executing</span>

    i.hyper.specresamp input=prisma reference=enmap -i -v

### <span id="linear-interpolation">Linear interpolation</span>

    i.hyper.specresamp input=prisma reference=enmap \
        output=prisma_enmap_linear method=linear

### <span id="nearest-neighbour">Nearest neighbour</span>

    i.hyper.specresamp input=prisma reference=enmap \
        output=prisma_enmap_near method=nearest

## SOURCE CODE

Available at: [i.hyper.specresamp source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/i.hyper.specresamp) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/i.hyper.specresamp))

Latest change: Saturday Oct 31 08:49:46 2026 in commit: bb9a0fbf5151e5d3e16501f7b33df15576f31870

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
