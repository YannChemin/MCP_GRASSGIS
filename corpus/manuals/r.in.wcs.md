<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.in.wcs*** - Downloads and imports coverage from WCS server.

## KEYWORDS

[raster](raster.html), [import](topic_import.html), [OGC web services](keywords.html#OGC%20web%20services)

## SYNOPSIS

<div id="name">

**r.in.wcs**  

</div>

**r.in.wcs --help**  

<div id="synopsis">

**r.in.wcs** \[-**cr**\] **url**=*string* \[**coverage**=*string*\] \[**urlparams**=*string*\] \[**username**=*string*\] \[**password**=*string*\] \[**output**=*string*\] \[**location**=*string*\] \[**region**=*string*\] \[**crs**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Get the server capabilities then exit

**-r**  
Reproject raster data using r.import if needed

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

**url**=*string* **\[required\]**  
Service URL (typically http://.../mapserv? )

Default: *http://...?*

**coverage**=*string*  
Coverage name to request

**urlparams**=*string*  
Additional query parameters to pass to the server

**username**=*string*  
Username for server connection

**password**=*string*  
Password for server connection

**output**=*string*  
Name for output raster map (default: coveragename)

**location**=*string*  
Name for new location to create

**region**=*string*  
Name for region instead of current region

**crs**=*string*  
A valid CRS string to pass at WCS request

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.in.wcs.py* downloads and imports coverage from WCS server.

## <span id="see-also">SEE ALSO</span>

*[r.in.wms](https://grass.osgeo.org/grass-stable/manuals/r.in.wms.html)*

## <span id="author">AUTHOR</span>

Martin Zbinden

## SOURCE CODE

Available at: [r.in.wcs source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.in.wcs) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.in.wcs))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
