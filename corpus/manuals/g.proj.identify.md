<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.proj.identify*** - Autoidentifies EPSG code from WKT CRS definition.

## KEYWORDS

[general](general.html), [projection](topic_projection.html), [EPSG](keywords.html#EPSG), [WKT](keywords.html#WKT), [.prj](keywords.html#.prj)

## SYNOPSIS

<div id="name">

**g.proj.identify**  

</div>

**g.proj.identify --help**  

<div id="synopsis">

**g.proj.identify** \[-**pws**\] \[**wkt**=*name*\] \[**epsg**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-p**  
Print projection info in Proj4 format

**-w**  
Print projection info in WKT format

**-s**  
Save as default EPSG in the current location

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

**wkt**=*name*  
Name of input file with WKT definition

**epsg**=*integer*  
Input EPSG code

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*g.proj.identify* allows to automaticaly identify the EPSG code from a given Well-Know Text (WKT) projection string stored in a file. The user can also print the EPSG code of the current location. The conversion from a given EPSG code to WKT and proj4 is supported.

## <span id="example">EXAMPLE</span>

<div class="code">

    # print EPSG code of current Location - use without parameters
    g.proj.identify

    # identify EPSG code from WKT definition stored in file 'myproj.wkt'
    g.proj.identify wkt=myproj.wkt

    # print WKT and proj4 for given EPSG code, independent from current location
    g.proj.identify -p -w epsg=4326

</div>

## <span id="see-also">SEE ALSO</span>

*[g.proj](https://grass.osgeo.org/grass-stable/manuals/g.proj.html), [m.proj](https://grass.osgeo.org/grass-stable/manuals/m.proj.html), [r.proj](https://grass.osgeo.org/grass-stable/manuals/r.proj.html), [v.proj](https://grass.osgeo.org/grass-stable/manuals/v.proj.html)*

## <span id="authors">AUTHORS</span>

Matej Krejci, [OSGeoREL](https://geo.fsv.cvut.cz/gwiki/osgeorel) at the Czech Technical University in Prague, developed during [Google Summer of Code 2015](https://trac.osgeo.org/grass/wiki/GSoC/2014/MetadataForGRASS) (mentor: Martin Landa)

## SOURCE CODE

Available at: [g.proj.identify source code](https://github.com/OSGeo/grass-addons/tree/src/general/g.proj.identify) ([history](https://github.com/OSGeo/grass-addons/commits/src/general/g.proj.identify))

Latest change: Saturday Feb 28 09:16:42 2026 in commit: 911fb31e84a75ec9192a43f6e7118295636f5bdc

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
