<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.pi.enn.pr*** - Patch relevance for Euclidean Nearest Neighbor patches.

## KEYWORDS

[raster](raster.html), [landscape structure analysis](topic_landscape_structure_analysis.html), [patch index](keywords.html#patch%20index)

## SYNOPSIS

<div id="name">

**r.pi.enn.pr**  

</div>

**r.pi.enn.pr --help**  

<div id="synopsis">

**r.pi.enn.pr** \[-**a**\] **input**=*name* **output**=*name* **keyval**=*integer* **method**=*string* **statmethod**=*string* \[**title**=*"phrase"*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-a**  
Set for 8 cell-neighbors. 4 cell-neighbors are default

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
Name of input raster map

**output**=*name* **\[required\]**  
Name for output raster map

**keyval**=*integer* **\[required\]**  
Key value of patches in the input file

**method**=*string* **\[required\]**  
Aspect of the nearest patch to use.

Options: *distance, area*

**statmethod**=*string* **\[required\]**  
Statistical method to perform on differences.

Options: *sum, average*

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

Patch relevance for Euclidean Nearest Neighbor patches.

*r.pi.enn.pr* computes distance and area differences for the first NN after removal of patch i.

## <span id="notes">NOTES</span>

The *keyval* operator determines which category value is taken for the Patch Index analysis.

The *method* operators determine what measure is applied on the nth NN (area or distance).

Differences of distance/area after removal of patch i are provided as output as well as the amount of patches to be affected by its removal (percent) (PP) and the amount of area in these patches (PA - Percent Area)

## <span id="example">EXAMPLE</span>

An example for the North Carolina sample dataset:

Analysing the differences (average) in distance when patch i of class 5 is removed:

<div class="code">

    r.pi.enn.pr input=landclass96 output=dist_iter keyval=5 method=distance statmethod=average

</div>

## <span id="see-also">SEE ALSO</span>

*[r.pi.index](r.pi.index.html), [r.pi.enn](r.pi.enn.html), [r.pi.fnn](r.pi.fnn.html), [r.pi.searchtime.pr](r.pi.searchtime.pr.html), [r.pi](r.pi.html)*

## <span id="authors">AUTHORS</span>

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

## SOURCE CODE

Available at: [r.pi.enn.pr source code](https://github.com/OSGeo/grass-addons/tree/raster/r.pi/r.pi.enn.pr) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.pi/r.pi.enn.pr))

Latest change: Thursday Feb 20 13:02:26 2025 in commit: 53de8196a10ba5a8a9121898ce87861d227137e3

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
