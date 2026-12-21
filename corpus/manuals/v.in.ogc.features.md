<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.in.ogc.features*** - Downloads and imports data from OGC API Features server.

## KEYWORDS

[vector](vector.html), [import](topic_import.html), [ogc](keywords.html#ogc), [features](keywords.html#features)

## SYNOPSIS

<div id="name">

**v.in.ogc.features**  

</div>

**v.in.ogc.features --help**  

<div id="synopsis">

**v.in.ogc.features** \[-**l**\] **url**=*string* \[**layer**=*string*\] \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
URL of OGC API Features server

**layer**=*string*  
Layer to request from server

**output**=*name*  
Name for output vector map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.in.ogc.features* in able to import data from an OGC API Features Service.

## <span id="examples">EXAMPLES</span>

<div class="code">

    v.in.ogc.features -l url=https://demo.pygeoapi.io/stable

    v.in.ogc.features url=https://demo.pygeoapi.io/stable layers=lakes output=large_lakes

</div>

## <span id="see-also">SEE ALSO</span>

More info about <a href="https://ogcapi.ogc.org/features/" target="blank">OGC API Features</a>. *[v.in.ogc.coverages](v.in.ogc.coverages.html), [r.in.ogc](r.in.ogc.html)*

## <span id="author">AUTHOR</span>

Luca Delucchi, Fondazione Edmund Mach, during Joint OGC OSGeo ASF Code Sprint 2021.

## SOURCE CODE

Available at: [v.in.ogc.features source code](https://github.com/OSGeo/grass-addons/tree/vector/v.in.ogc/v.in.ogc.features) ([history](https://github.com/OSGeo/grass-addons/commits/vector/v.in.ogc/v.in.ogc.features))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
