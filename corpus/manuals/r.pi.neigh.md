<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.pi.neigh*** - Neighbourhood analysis - value of patches within a defined range.

## KEYWORDS

[raster](raster.html), [landscape structure analysis](topic_landscape_structure_analysis.html), [neighbourhood analysis](keywords.html#neighbourhood%20analysis)

## SYNOPSIS

<div id="name">

**r.pi.neigh**  

</div>

**r.pi.neigh --help**  

<div id="synopsis">

**r.pi.neigh** \[-**a**\] **input1**=*name* **input2**=*name* **output**=*name* **keyval**=*integer* **method**=*string* \[**min**=*integer*\] \[**max**=*integer*\] \[**title**=*"phrase"*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input1**=*name* **\[required\]**  
Name of input raster map

**input2**=*name* **\[required\]**  
Raster file with values of patches to use

**output**=*name* **\[required\]**  
Name for output raster map

**keyval**=*integer* **\[required\]**  
Key value

**method**=*string* **\[required\]**  
Operation to perform on fragments

Options: *min, max, average, var*

**min**=*integer*  
Minimum range for the operation measured by pixels, default 0

**max**=*integer*  
Maximum Range for the operation measured by pixels, default complete map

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

Neighbourhood analysis - value of patches within a defined range.

## <span id="notes">NOTES</span>

...

## <span id="example">EXAMPLE</span>

An example for the North Carolina sample dataset:

<div class="code">

    g.region -d
    ...

</div>

## <span id="see-also">SEE ALSO</span>

*[r.fragment](r.pi.index.html), [r.fragment.dist](r.pi.prox.html), [r.pi](r.pi.html)*

## <span id="authors">AUTHORS</span>

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

## SOURCE CODE

Available at: [r.pi.neigh source code](https://github.com/OSGeo/grass-addons/tree/raster/r.pi/r.pi.neigh) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.pi/r.pi.neigh))

Latest change: Sunday Oct 05 18:32:57 2025 in commit: fc9ae6835e9e88967d0ece26ac89b2c78d91e8db

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
