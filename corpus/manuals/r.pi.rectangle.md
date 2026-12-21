<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.pi.rectangle*** - Generates a rectangle based on a corner coordinate.

## KEYWORDS

[raster](raster.html), [landscape structure analysis](topic_landscape_structure_analysis.html), [study area](keywords.html#study%20area)

## SYNOPSIS

<div id="name">

**r.pi.rectangle**  

</div>

**r.pi.rectangle --help**  

<div id="synopsis">

**r.pi.rectangle** **input**=*name* **output**=*name* **keyval**=*integer* **x**=*integer* **y**=*integer* **alignment**=*string* \[**title**=*"phrase"*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Raster map with single pixels representing sampling points

**output**=*name* **\[required\]**  
Name for output raster map

**keyval**=*integer* **\[required\]**  
Pixel value in the input raster to be used

**x**=*integer* **\[required\]**  
Extent of generated area on the x axis (width) in pixel

**y**=*integer* **\[required\]**  
Extent of generated area on the y axis (height) in pixel

**alignment**=*string* **\[required\]**  
Alignment of the rectangle relative to the input pixel. options: center, top-left, top-right, bottom

Options: *center, top-left, top-right, bottom-left, bottom-right*

**title**=*"phrase"*  
Title for resultant raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.pi.rectangle* converts sampling points (e.g. GPS coordinates) of the corner of a sampling site into an area by generating a defined rectangle. Generates a rectangle based on a corner coordinate.

This modules aims at generating sampling areas which are only known by the coordinate of one corner. The input are single points, while the output are areas representing the corresponding area for each of the single points/coordinates.

## <span id="notes">NOTES</span>

The areas can only be generated horizontally, not diagonal. This can be added as wish and might be implemented in the future.

## <span id="example">EXAMPLE</span>

An example for the North Carolina sample dataset:

<div class="code">

    g.region -d
    ...

</div>

## <span id="see-also">SEE ALSO</span>

*[r.pi.corearea](r.pi.corearea.html), [r.pi.corr.mw](r.pi.corr.mw.html), [r.pi.csr.mw](r.pi.csr.mw.html), [r.pi.export](r.pi.export.html), [r.pi.graph](r.pi.graph.html), [r.pi.graph.dec](r.pi.graph.dec.html), [r.pi.graph.pr](r.pi.graph.pr.html), [r.pi.graph.red](r.pi.graph.red.html), [r.pi.grow](r.pi.grow.html), [r.pi.import](r.pi.import.html), [r.pi.index](r.pi.index.html), [r.pi.lm](r.pi.lm.html), [r.pi.odc](r.pi.odc.html), [r.pi.prob.mw](r.pi.prob.mw.html), [r.pi](r.pi.html)*

## <span id="authors">AUTHORS</span>

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

## SOURCE CODE

Available at: [r.pi.rectangle source code](https://github.com/OSGeo/grass-addons/tree/raster/r.pi/r.pi.rectangle) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.pi/r.pi.rectangle))

Latest change: Thursday Feb 20 13:02:26 2025 in commit: 53de8196a10ba5a8a9121898ce87861d227137e3

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
