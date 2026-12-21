<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.in.ogc.coverages*** - Downloads and imports data from OGC API Coverages server.

## KEYWORDS

[raster](raster.html), [import](topic_import.html), [ogc](keywords.html#ogc), [coverages](keywords.html#coverages)

## SYNOPSIS

<div id="name">

**r.in.ogc.coverages**  

</div>

**r.in.ogc.coverages --help**  

<div id="synopsis">

**r.in.ogc.coverages** \[-**l**\] **url**=*string* \[**layer**=*string*\] \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-l**  
Get layers from the server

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
URL of OGC API Coverages server

**layer**=*string*  
Layer to request from server

**output**=*name*  
Name for output raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.in.ogc.coverages* is able to import data from an OGC API Coverages Service.

## <span id="examples">EXAMPLES</span>

<div class="code">

    r.in.ogc.coverages url=https://test.cubewerx.com/cubewerx/cubeserv/demo/ogcapi/Daraa -l

    r.in.ogc.coverages url=https://test.cubewerx.com/cubewerx/cubeserv/demo/ogcapi/Daraa layer=Daraa_DTED output=Daraa_DTED

</div>

## <span id="see-also">SEE ALSO</span>

More info about <a href="https://ogcapi.ogc.org/coverages/" target="blank">OGC API Coverages</a>. *[r.in.ogc](r.in.ogc.html), [v.in.ogc](v.in.ogc.html)*

## <span id="author">AUTHOR</span>

Luca Delucchi, Fondazione Edmund Mach, during Joint OGC OSGeo ASF Code Sprint 2021.

## SOURCE CODE

Available at: [r.in.ogc.coverages source code](https://github.com/OSGeo/grass-addons/tree/raster/r.in.ogc/r.in.ogc.coverages) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.in.ogc/r.in.ogc.coverages))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
