<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.pi.prox*** - Calculates correlation of two raster maps by calculating correlation function of two corresponding rectangular areas for each raster point and writing the result into a new raster map.

## KEYWORDS

[raster](raster.html), [landscape structure analysis](topic_landscape_structure_analysis.html), [proximity analysis](keywords.html#proximity%20analysis)

## SYNOPSIS

<div id="name">

**r.pi.prox**  

</div>

**r.pi.prox --help**  

<div id="synopsis">

**r.pi.prox** \[-**a**\] **input**=*name* **output**=*name* **keyval**=*integer* **method**=*string* \[**min**=*integer*\] \[**max**=*integer*\] \[**title**=*"phrase"*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Key value

**method**=*string* **\[required\]**  
Operation to perform on fragments

Options: *proximity index, modified proximity index, neighborhood index*

**min**=*integer*  
Minimum range for the operation measured by pixels, default 0

**max**=*integer*  
Maximum Range for the operation measured by pixels, default copmlete map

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

Calculates different proximity indices using defined buffer areas.

## <span id="notes">NOTES</span>

...

## <span id="example">EXAMPLE</span>

An example for the North Carolina sample dataset:

<div class="code">

    g.region -d
    ...

</div>

## <span id="see-also">SEE ALSO</span>

*[pi.index](r.pi.index.html), [r.pi.neigh](r.pi.neigh.html), [r.pi](r.pi.html)*

## <span id="authors">AUTHORS</span>

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

## SOURCE CODE

Available at: [r.pi.prox source code](https://github.com/OSGeo/grass-addons/tree/raster/r.pi/r.pi.prox) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.pi/r.pi.prox))

Latest change: Sunday Oct 05 18:32:57 2025 in commit: fc9ae6835e9e88967d0ece26ac89b2c78d91e8db

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
