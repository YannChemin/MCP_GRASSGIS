<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hypro.L0.import*** - Imports a raw HySpex image as an L0 hypercube of digital numbers in sensor geometry.

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [import](keywords.html#import), [HySpex](keywords.html#HySpex), [L0](keywords.html#L0)

## SYNOPSIS

<div id="name">

**i.hypro.L0.import**  

</div>

**i.hypro.L0.import --help**  

<div id="synopsis">

**i.hypro.L0.import** **input**=*name* **output**=*name* \[**format**=*string*\] \[**header**=*name*\] \[**settings**=*name*\] \[**precision**=*bits*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Raw HySpex image (.hyspex)

**output**=*name* **\[required\]**  
L0 hypercube: one row per frame, one column per sample, one depth per band

**format**=*string*  
Format of the raw image

Options: *hyspex*

Default: *hyspex*

**header**=*name*  
ENVI header of the raw image (default: input with .hdr instead of .hyspex, if present)

**settings**=*name*  
HySpex settings file (.set) used in flight; gives the band FWHM

**precision**=*bits*  
Mantissa bits kept in the output cube (0-23, or max for lossless)

Default: *max*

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

*i.hypro.L0.import* imports a raw HySpex image (`.hyspex`) as an L0 hypercube: the digital numbers exactly as recorded, in sensor geometry. The output 3D raster has one row per frame (scan line, the first frame being the northern row), one column per detector sample and one depth per band. Values are not altered: no dark-frame subtraction, no calibration, no resampling.

The binary header of the `.hyspex` file, which holds the calibration arrays (spectral calibration, QE, RE, dark frames, bad pixels and the Mjolnir smile, QE and keystone maps), is copied unchanged next to the cube as `grid3/<output>/hyspex_header.bin`. Later steps read their calibration from it.

Hyperspectral metadata (*hyper.json*) is created with the band wavelengths of the binary header, radiometric quantity `digital_number`, product level L0, sensor geometry, and the HySpex acquisition parameters under `extended_metadata.hyspex`.

The DN cube is lossless by default. **precision** keeps fewer mantissa bits of each value (the others zeroed), which the tile compression stores in less space; below 16 bits, DN above 2\<sup\>precision+1\</sup\> are no longer exact.

## <span id="notes">NOTES</span>

The module must run in an unprojected (XY) project: L0 data are in sensor geometry, not map geometry.

The ENVI header (**header**, by default the input name with `.hdr` instead of `.hyspex`) gives the acquisition date and start time, taken as UTC. Its size, data type, interleave and wavelengths must match the binary header.

The settings file (**settings**) gives the full width at half maximum of each band in detector pixels (1.5 on the Mjolnir V-1240 and S-620); the metadata records it in nm, that many times the local band spacing (the mean of the gaps to the neighbouring bands). It must be the file named in the image header, the one used in flight: for the Mjolnir S-620 this refuses a low-gain settings file for a high-gain image. Without **settings**, no FWHM is recorded; it is not estimated.

The import stops with an error when the file size does not match the number of frames in the header, or when the ENVI header or settings file describe another image or camera.

A VNIR Mjolnir V-1240 strip of 6121 frames (1392 samples, 488 bands) takes about 6 GB in the GRASS database with the default compression.

## <span id="examples">EXAMPLES</span>

<div class="code">

    # In an XY project for the sensor geometry of the flight
    i.hypro.L0.import \
        input=Hourtin_day_2_flight_4_02_Mjolnir_V1240_SN5106_raw.hyspex \
        settings=Mjolnir_V1240_SN5106_Plane_2025-06-02T104907.set \
        output=hourtin_d2f4_02_vnir_L0
    i.hyper.metadata map=hourtin_d2f4_02_vnir_L0

</div>

## <span id="see-also">SEE ALSO</span>

*[i.hyper.metadata](i.hyper.metadata.html), [i.hypro](i.hypro.html), [r3.info](r3.info.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.hypro.L0.import source code](https://github.com/OSGeo/grass-addons/tree/dev/i.hypro/i.hypro.L0.import) ([history](https://github.com/OSGeo/grass-addons/commits/dev/i.hypro/i.hypro.L0.import))

Latest change: Tuesday Sep 29 20:06:23 2026 in commit: d65d1ec098649a443c0dddf9bc6c5c5461e30fe5

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
