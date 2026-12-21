<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.specpix*** - Classify pixels into ISIS3 special pixel categories.  
Maps pixel DN values into ISIS3/PDS special pixel classes: NULL (missing), LRS (low repr. sat.), LIS (low instr. sat.), HIS (high instr. sat.), HRS (high repr. sat.). Output: 0=valid, 1=NULL, 2=LRS, 3=LIS, 4=HIS, 5=HRS.

## KEYWORDS

[Planetary](Planetary.html), [Spectral & Mineral Mapping](topic_Spectral_&_Mineral_Mapping.html), [special pixels](keywords.html#special%20pixels), [ISIS3](keywords.html#ISIS3), [spectral](keywords.html#spectral)

## SYNOPSIS

<div id="name">

**p.specpix**  

</div>

**p.specpix --help**  

<div id="synopsis">

**p.specpix** **input**=*name* **output**=*name* \[**null_min**=*float*\] \[**null_max**=*float*\] \[**lrs_min**=*float*\] \[**lrs_max**=*float*\] \[**lis_min**=*float*\] \[**lis_max**=*float*\] \[**his_min**=*float*\] \[**his_max**=*float*\] \[**hrs_min**=*float*\] \[**hrs_max**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**null_min**=*float*  
NULL minimum DN

Default: *0*

**null_max**=*float*  
NULL maximum DN

Default: *0*

**lrs_min**=*float*  
LRS minimum DN

Default: *1*

**lrs_max**=*float*  
LRS maximum DN

Default: *1*

**lis_min**=*float*  
LIS minimum DN

Default: *2*

**lis_max**=*float*  
LIS maximum DN

Default: *2*

**his_min**=*float*  
HIS minimum DN

Default: *65534*

**his_max**=*float*  
HIS maximum DN

Default: *65534*

**hrs_min**=*float*  
HRS minimum DN

Default: *65535*

**hrs_max**=*float*  
HRS maximum DN

Default: *65535*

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

*p.specpix* identifies and replaces special pixel values in a calibrated planetary raster. ISIS3-derived products may contain reserved DN values that encode instrument/processing status rather than physical measurements. These values must be removed before scientific analysis.

Special pixel types handled:

| Type | ISIS3 name                     | Typical DN (uint16) |
|------|--------------------------------|---------------------|
| NULL | Isis::Null                     | 0                   |
| LRS  | Low Representation Saturation  | 1                   |
| LIS  | Low Instrument Saturation      | 2                   |
| HRS  | High Representation Saturation | 65534               |
| HIS  | High Instrument Saturation     | 65535               |

Replacement options: GRASS NULL (default), local neighbourhood mean, or a fixed user-specified DN.

## <span id="examples">EXAMPLES</span>

Replace all special pixels with GRASS NULL:

<div class="code">

    p.specpix input=crism_raw output=crism_clean

</div>

Replace with neighbourhood mean (3×3 window):

<div class="code">

    p.specpix input=crism_raw output=crism_clean method=mean size=3

</div>

## <span id="references">REFERENCES</span>

- ISIS3 Special Pixels. USGS Astrogeology Science Center. <https://isis.astrogeology.usgs.gov/Object/Developer/class_isis_1_1_special_pixel.html>

## <span id="notes">NOTES</span>

Special-pixel DN thresholds are read from the map's history metadata when populated by *p.in.isis*, and otherwise default to the ISIS3 standard values for uint16 data. For float-valued calibrated products (post-radiometric correction) only the NULL mask is relevant; LRS/LIS/HRS/HIS encoding does not survive the float conversion.

## <span id="see-also">SEE ALSO</span>

*[p.in.isis](p.in.isis.html), [r.null](https://grass.osgeo.org/grass-stable/manuals/r.null.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.specpix source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.specpix) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.specpix))

Latest change: Wednesday Jun 10 16:04:42 2026 in commit: b1a0e1bb2af44a90ca4cb419a7e5a8776cd07058

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
