<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.euro.ecosystem*** - Sets colors and categories of European ecosystem raster data set

## KEYWORDS

[raster](raster.html), [color](topic_color.html), [category](keywords.html#category), [ecosystem](keywords.html#ecosystem)

## SYNOPSIS

<div id="name">

**r.euro.ecosystem**  

</div>

**r.euro.ecosystem --help**  

<div id="synopsis">

**r.euro.ecosystem** \[-**12**\] **input**=*name* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-1**  
level 1 data

**-2**  
level 2 data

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

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.euro.ecosystem* defines colors and raster category labels for [Ecosystem types of Europe](https://www.eea.europa.eu/en/datahub/datahubitem-view/573ff9d5-6889-407f-b3fc-cfe3f9e23941).

The data can be downloaded at [EEA](https://www.eea.europa.eu/en/datahub/datahubitem-view/573ff9d5-6889-407f-b3fc-cfe3f9e23941) for level 1 (based on [EUNIS](https://www.eea.europa.eu/en/datahub/datahubitem-view/ce3e4bf4-e929-404a-88c7-37f2c614fd1d%22) habitat classification level 1) and level 2 (based on EUNIS habitat classification level 2).

The dataset combines the Corine based MAES ecosystem classes with the non-spatial EUNIS habitat classification for a better biological characterization of ecosystems across Europe. As such it represents probabilities of EUNIS habitat presence for each MAES ecosystem type.

Data definition rules have to be defined by flags **-1** or **-2**.

Raster data definition rules are donated by EEA.

## <span id="example">EXAMPLE</span>

<div class="code">

      # link to ecosystem raster data level 1
      r.external input="es_l1_100m.tif" output=es_l1_100m
      # define colors and raster category labels
      r.euro.ecosystem -1 input=es_l1_100m

      # link to ecosystem raster data level 2
      r.external input="es_l2_100m.tif" output=es_l2_100m
      # define colors and raster category labels
      r.euro.ecosystem -2 input=es_l2_100m
     

</div>

## <span id="see-also">SEE ALSO</span>

*[r.colors](https://grass.osgeo.org/grass-stable/manuals/r.colors.html) [r.category](https://grass.osgeo.org/grass-stable/manuals/r.category.html)*

## <span id="author">AUTHOR</span>

Helmut Kudrnovsky

## SOURCE CODE

Available at: [r.euro.ecosystem source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.euro.ecosystem) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.euro.ecosystem))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
