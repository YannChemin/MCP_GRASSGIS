<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.info.iso*** - Lists information about space time datasets and maps.

## KEYWORDS

[temporal](temporal.html), [metadata](topic_metadata.html), [extent](keywords.html#extent)

## SYNOPSIS

<div id="name">

**t.info.iso**  

</div>

**t.info.iso --help**  

<div id="synopsis">

**t.info.iso** **input**=*name* \[**type**=*name*\] \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of an existing space time dataset or map

**type**=*name*  
Type of the input space time dataset

Options: *strds, str3ds, stvds, raster, raster_3d, vector*

Default: *strds*

**output**=*name*  
Name for output file

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*t.info.iso* creates metadata of temporal maps according to [ISO 19115](https://www.iso.org/standard/26020.html).

The module also allows conversion of metadata from native GRASS format to ISO-based format.

## <span id="see-also">SEE ALSO</span>

*[t.info](https://grass.osgeo.org/grass-stable/manuals/t.info.html), [r.info.iso](r.info.iso.html), [v.info.iso](v.info.iso.html), [g.gui.metadata](g.gui.metadata.html)*

See also related [wiki page](https://grasswiki.osgeo.org/wiki/ISO/INSPIRE_Metadata_Support).

## <span id="authors">AUTHORS</span>

Matej Krejci, [OSGeoREL](https://geo.fsv.cvut.cz/gwiki/osgeorel) at the Czech Technical University in Prague, developed during [Google Summer of Code 2014](https://trac.osgeo.org/grass/wiki/GSoC/2014/MetadataForGRASS) (mentors: Margherita Di Leo, Martin Landa)

## SOURCE CODE

Available at: [t.info.iso source code](https://github.com/OSGeo/grass-addons/tree/wxpython/wx.metadata/t.info.iso) ([history](https://github.com/OSGeo/grass-addons/commits/wxpython/wx.metadata/t.info.iso))

Latest change: Tuesday Jan 06 21:39:11 2026 in commit: 22f101f1686a37f902e9631c79a905d905c66bf2

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
