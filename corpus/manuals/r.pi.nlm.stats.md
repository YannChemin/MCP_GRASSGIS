<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.pi.nlm.stats*** - Neutral Landscape Generator - index statistics

## KEYWORDS

[raster](raster.html), [landscape structure analysis](topic_landscape_structure_analysis.html), [neutral landscapes](keywords.html#neutral%20landscapes)

## SYNOPSIS

<div id="name">

**r.pi.nlm.stats**  

</div>

**r.pi.nlm.stats --help**  

<div id="synopsis">

**r.pi.nlm.stats** \[-**a**\] \[**input1**=*name*\] **output**=*string* \[**keyval**=*integer*\] \[**nullval**=*integer*\[,*integer*,...\]\] \[**landcover**=*float*\] \[**sharpness**=*float*\] **n**=*integer* **method**=*string*\[,*string*,...\] **statmethod**=*string*\[,*string*,...\] \[**seed**=*integer*\] \[**title**=*"phrase"*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-a**  
Set for 8 cell-neighbors. 4 cell-neighbors are default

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

**input1**=*name*  
Name of input raster map

**output**=*string* **\[required\]**  
Name for output ASCII-file (use out=- for stdout)

**keyval**=*integer*  
Value of a category from the input file to measure desired landcover

**nullval**=*integer\[,*integer*,...\]*  
Values marking areas from the input file, which are to be NULL in the resulting map

**landcover**=*float*  
Landcover in percent

**sharpness**=*float*  
Small values produce smooth structures, great values produce sharp, edgy structures - Range \[0-1\]

**n**=*integer* **\[required\]**  
Number of maps to generate

**method**=*string\[,*string*,...\]* **\[required\]**  
Operation to perform on fragments

Options: *distance, area, perimeter, shapeindex, fractal*

**statmethod**=*string\[,*string*,...\]* **\[required\]**  
Statistical method to perform on the values

Options: *average, mode, median, variance, min, max*

**seed**=*integer*  
Seed for random number generator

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

Neutral Landscape Generator - index statistics

## <span id="notes">NOTES</span>

...

## <span id="example">EXAMPLE</span>

An example for the North Carolina sample dataset:

<div class="code">

    g.region -d
    ...

</div>

## <span id="see-also">SEE ALSO</span>

*[r.pi.nlm](r.pi.nlm.html), [r.pi](r.pi.html)*

## <span id="authors">AUTHORS</span>

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

## SOURCE CODE

Available at: [r.pi.nlm.stats source code](https://github.com/OSGeo/grass-addons/tree/raster/r.pi/r.pi.nlm.stats) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.pi/r.pi.nlm.stats))

Latest change: Thursday Feb 20 13:02:26 2025 in commit: 53de8196a10ba5a8a9121898ce87861d227137e3

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
