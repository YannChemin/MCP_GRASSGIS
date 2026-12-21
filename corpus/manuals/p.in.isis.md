<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.in.isis*** - Import an ISIS3 cube into GRASS raster map(s).  
Reads an ISIS3 .cub file using GDAL's built-in ISIS3 driver. Equivalent to 'r.in.gdal' with additional ISIS3 metadata extraction (target body, band wavelengths, spiceinit status) stored in the raster history.

## KEYWORDS

[Planetary](Planetary.html), [Import & Export](topic_Import_&_Export.html), [import](keywords.html#import), [raster](keywords.html#raster), [ISIS3](keywords.html#ISIS3), [ISIS](keywords.html#ISIS)

## SYNOPSIS

<div id="name">

**p.in.isis**  

</div>

**p.in.isis --help**  

<div id="synopsis">

**p.in.isis** \[-**jeg**\] **input**=*string* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-j**  
Set the GRASS projection from the ISIS3 cube's map projection

**-e**  
Extend region to fit the imported map

**-g**  
Register output maps in a GRASS imagery group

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

**input**=*string* **\[required\]**  
Path to the ISIS3 cube file (.cub)

**output**=*name* **\[required\]**  
Name for output raster map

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

*p.in.isis* imports an ISIS3 cube file (`.cub`) into one or more GRASS raster maps. ISIS3 cubes store a 512-byte (or multiple thereof) PVL label block followed by pixel data in BSQ, BIL, or BIP organisation. All ISIS3 pixel types are supported: UnsignedByte, SignedWord, UnsignedWord, SignedInteger, Real (32-bit float), Double (64-bit float).

The five ISIS3 special pixel values are mapped to GRASS NULL:

| ISIS3 special | Meaning                        |
|---------------|--------------------------------|
| NULL          | Missing or invalid DN          |
| LRS           | Low representation saturation  |
| LIS           | Low instrument saturation      |
| HRS           | High representation saturation |
| HIS           | High instrument saturation     |

Multi-band cubes produce maps named **output.1**, **output.2**, etc. The **-g** flag registers them in a GRASS imagery group.

## <span id="notes">NOTES</span>

SPICE-attached cube geometry (CameraStatistics, Mapping groups in the ISIS3 label) is extracted and stored in the output raster's metadata when available.

## <span id="examples">EXAMPLES</span>

Import an ISIS3 HiRISE RED cube:

<div class="code">

    p.in.isis input=PSP_001777_1650_RED.cub output=hirise_red
    r.info hirise_red

</div>

Import a CTX cube and set the region to match:

<div class="code">

    p.in.isis input=ctx_edr.cub output=ctx_image
    g.region raster=ctx_image

</div>

## <span id="references">REFERENCES</span>

- ISIS3 Cube Format. USGS Astrogeology Science Center. <https://isis.astrogeology.usgs.gov/Object/Developer/class_isis_1_1_cube.html>

- Sides, S.C. et al. (2017). The USGS Integrated Software for Imagers and Spectrometers (ISIS 3). *Lunar and Planetary Science Conference* 48, abstract 2739.

## <span id="see-also">SEE ALSO</span>

*[p.in.pds3](p.in.pds3.html), [p.out.isis](p.out.isis.html), [p.spiceinit](p.spiceinit.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.in.isis source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.in.isis) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.in.isis))

Latest change: Saturday Jun 13 17:04:44 2026 in commit: 3a6599987904297998606f4d5095b58b112ed0e0

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
