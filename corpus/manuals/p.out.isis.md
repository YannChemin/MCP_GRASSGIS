<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.out.isis*** - Export a GRASS raster map to an ISIS3 cube file.  
Writes a GRASS raster to an ISIS3 .cub file using GDAL's ISIS3 driver, then appends mission metadata keywords to the PVL label (TargetName, InstrumentId, GRASS provenance).

## KEYWORDS

[Planetary](Planetary.html), [Import & Export](topic_Import_&_Export.html), [export](keywords.html#export), [raster](keywords.html#raster), [ISIS3](keywords.html#ISIS3)

## SYNOPSIS

<div id="name">

**p.out.isis**  

</div>

**p.out.isis --help**  

<div id="synopsis">

**p.out.isis** **input**=*name* **output**=*string* \[**type**=*string*\] \[**target**=*string*\] \[**instrument**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**output**=*string* **\[required\]**  
Output ISIS3 cube file path (.cub)

**type**=*string*  
Output data type (GDAL type name)

Options: *Byte, Int16, UInt16, Int32, Float32, Float64*

Default: *Float32*

**target**=*string*  
Target body name (e.g. Mars, Moon) added to ISIS3 label

**instrument**=*string*  
Instrument name added to ISIS3 label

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

*p.out.isis* exports one or more GRASS raster maps to an ISIS3 cube file (`.cub`). A minimal PVL label is written (512-byte block) followed by pixel data in BSQ organisation with the pixel type chosen to best preserve the GRASS DCELL value range without overflow.

When exporting a single raster the output cube is single-band. When exporting an imagery group (with the **group** option) the cube is multi-band with bands ordered by the group registration sequence.

The output cube is readable directly by ISIS3 applications such as *qview*, *catlab*, *spiceinit*, and *cam2map*.

## <span id="notes">NOTES</span>

Default output pixel type is 32-bit IEEE float (Real). Use **type=s16** for signed 16-bit integer output if the data range permits, which halves file size.

Scaling (`SCALING_FACTOR`, `OFFSET`) is written to the ISIS3 label when the input raster has non-unit calibration parameters.

## <span id="examples">EXAMPLES</span>

Export a photometrically corrected raster to ISIS3 cube:

<div class="code">

    p.out.isis input=photomet_result output=photomet.cub

</div>

Export a multi-band group to ISIS3 cube:

<div class="code">

    p.out.isis group=crism_corrected output=crism_out.cub

</div>

## <span id="references">REFERENCES</span>

- ISIS3 Cube Format. USGS Astrogeology Science Center. <https://isis.astrogeology.usgs.gov/>

## <span id="see-also">SEE ALSO</span>

*[p.in.isis](p.in.isis.html), [p.in.pds3](p.in.pds3.html), [r.out.gdal](https://grass.osgeo.org/grass-stable/manuals/r.out.gdal.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.out.isis source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.out.isis) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.out.isis))

Latest change: Wednesday Jun 10 16:04:42 2026 in commit: b1a0e1bb2af44a90ca4cb419a7e5a8776cd07058

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
