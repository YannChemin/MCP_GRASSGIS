<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.pi.corr.mw*** - Moving window correlation analysis.

## KEYWORDS

[raster](raster.html), [landscape structure analysis](topic_landscape_structure_analysis.html), [correlation analysis](keywords.html#correlation%20analysis)

## SYNOPSIS

<div id="name">

**r.pi.corr.mw**  

</div>

**r.pi.corr.mw --help**  

<div id="synopsis">

**r.pi.corr.mw** **input1**=*name* **input2**=*name* **output**=*name* **size**=*integer* **max**=*integer* \[**title**=*"phrase"*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input1**=*name* **\[required\]**  
Name of input raster map

**input2**=*name* **\[required\]**  
Name of input raster map

**output**=*name* **\[required\]**  
Name for output raster map

**size**=*integer* **\[required\]**  
Neighborhood size

Options: *1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25*

**max**=*integer* **\[required\]**  
In order to receive more information of the decimal places, set it to e.g. 1000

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

*r.pi.corr.mw* provides information concerning the correlation of pixels inside a moving window between two raster files.

It calculates correlation of two raster maps by calculating correlation function of two corresponding rectangular areas for each raster point and writing the result into a new raster map.

## <span id="notes">NOTES</span>

This module computes the correlation between two raster files but unlike *r.pi.lm* for moving windows of a specific size. This module is partly based on *r.neighbors* and *r.covar*.

## <span id="example">EXAMPLE</span>

An example for the North Carolina sample dataset: Correlation of all pixels within a 7x7 sized window of two rasters (elevation and slope). The output is multiplied by 10000 for higher precision

<div class="code">

    g.region rast=elevation -p
    r.pi.corr.mw input1=slope input2=elevation output=corrwin1 size=7 max=10000
    r.colors corrwin1 col=bgyr

</div>

## <span id="see-also">SEE ALSO</span>

*[r.pi.index](r.pi.index.html), [r.pi.lm](r.pi.lm.html), [r.pi](r.pi.html)*

## <span id="authors">AUTHORS</span>

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

## SOURCE CODE

Available at: [r.pi.corr.mw source code](https://github.com/OSGeo/grass-addons/tree/raster/r.pi/r.pi.corr.mw) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.pi/r.pi.corr.mw))

Latest change: Thursday Feb 20 13:02:26 2025 in commit: 53de8196a10ba5a8a9121898ce87861d227137e3

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
