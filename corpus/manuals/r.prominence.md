<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.prominence*** - Calculates Llobera's prominence index

## KEYWORDS

## SYNOPSIS

<div id="name">

**r.prominence**  

</div>

**r.prominence --help**  

<div id="synopsis">

**r.prominence** \[-**algrq**\] **input**=*name* **output**=*name* **radius**=*integer* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-a**  
Calculate absolute differences

**-l**  
Local data normalisation

**-g**  
Global data normalisation

**-r**  
Use quadratic neighbourhood

**-q**  
Disable on-screen progress display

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
FP raster map for which to calculate index

**output**=*name* **\[required\]**  
FP raster to store output

**radius**=*integer* **\[required\]**  
Radius of neighbourhood in map cells

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.prominence* calculates the average difference between a central cell and its neighbors. It approximated the terrain 'ruggedness' by looking at average differences in elev_lid792_1m within a given neighborhood The *radius* is specified in number of map rows/columns.

## <span id="example">EXAMPLE</span>

North Carolina sample region:

<div class="code">

    g.region raster=elev_lid792_1m

    # get region rows/columns
    g.region -g

    # calculate prominence (radius of 50 map rows)
    r.prominence input=elev_lid792_1m output=prominence radius=50

    # visualize over shaded DEM
    r.relief input=elev_lid792_1m output=elev_lid792_1m_shaded

    d.mon wx0
    d.shade shade=elev_lid792_1m_shaded color=prominence

</div>

## <span id="author">AUTHOR</span>

Benjamin Ducke (benjamin.ducke - oxfordarch.co.uk)  
Update to GRASS GIS 7: Markus Neteler - [mundialis](https://www.mundialis.de/)

## SOURCE CODE

Available at: [r.prominence source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.prominence) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.prominence))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
