<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.in.pds4*** - Import a PDS4 planetary data product into GRASS raster map(s).  
Reads a PDS4 XML label and its referenced binary data file (Array_2D_Image or Array_3D_Image) and writes GRASS raster maps. Multi-band products create output.1, output.2, etc.

## KEYWORDS

[Planetary](Planetary.html), [Import & Export](topic_Import_&_Export.html), [import](keywords.html#import), [raster](keywords.html#raster), [PDS4](keywords.html#PDS4)

## SYNOPSIS

<div id="name">

**p.in.pds4**  

</div>

**p.in.pds4 --help**  

<div id="synopsis">

**p.in.pds4** \[-**g**\] **input**=*string* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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
Path to the PDS4 XML label file (.xml)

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

*p.in.pds4* imports Array_2D_Image and Array_3D_Image data objects from a PDS4 XML-labelled planetary product into GRASS raster maps. The XML label file (`.xml`) is parsed to locate the binary data file and the array axes (lines × samples × bands). Calibration via `offset` and `scaling_factor` XML attributes is applied:

<div class="code">

    physical = offset + DN × scaling_factor

</div>

Multi-band (Array_3D_Image) products produce maps named **output.1**, **output.2**, etc. The **-g** flag registers them in an imagery group.

## <span id="notes">NOTES</span>

PDS4 uses UTF-8 XML labels. The internal XML parser handles nested `File_Area_Observational` and `Array_2D_Image` / `Array_3D_Image` elements as defined in the PDS4 Information Model.

Byte order is taken from the `<Element_Array><data_type>` field; `IEEE754MSBSingle`, `IEEE754MSBDouble`, `SignedMSB2`, `UnsignedMSB2` etc. are supported.

## <span id="examples">EXAMPLES</span>

Import a MESSENGER MDIS NAC PDS4 product:

<div class="code">

    p.in.pds4 input=EW0211981.xml output=mdis_nac

</div>

Import a multi-band Europa Clipper EIS product:

<div class="code">

    p.in.pds4 -g input=eis_nac_20300101.xml output=eis_cube

</div>

## <span id="references">REFERENCES</span>

- PDS4 Standards Reference, Version 1.18. JPL D-96008 (2021). <https://pds.nasa.gov/datastandards/pds4/>

- PDS4 Information Model Specification. NASA. <https://pds.nasa.gov/pds4/pds/v1/>

## <span id="see-also">SEE ALSO</span>

*[p.in.pds3](p.in.pds3.html), [p.in.isis](p.in.isis.html), [r.in.gdal](https://grass.osgeo.org/grass-stable/manuals/r.in.gdal.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.in.pds4 source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.in.pds4) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.in.pds4))

Latest change: Saturday Jun 13 17:04:44 2026 in commit: 3a6599987904297998606f4d5095b58b112ed0e0

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
