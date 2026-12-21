<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.pi.nlm*** - Creates a random generated map with values 0 or 1by given landcover and fragment count.

## KEYWORDS

[raster](raster.html), [landscape structure analysis](topic_landscape_structure_analysis.html), [neutral landscapes](keywords.html#neutral%20landscapes)

## SYNOPSIS

<div id="name">

**r.pi.nlm**  

</div>

**r.pi.nlm --help**  

<div id="synopsis">

**r.pi.nlm** \[-**r**\] \[**input**=*name*\] **output**=*name* \[**keyval**=*integer*\] \[**nullval**=*integer*\[,*integer*,...\]\] \[**landcover**=*float*\] \[**sharpness**=*float*\] \[**seed**=*integer*\] \[**title**=*"phrase"*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Print report to stdout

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

**input**=*name*  
Name of input raster map

**output**=*name* **\[required\]**  
Name for output raster map

**keyval**=*integer*  
Value of a category from the input file to measure desired landcover

**nullval**=*integer\[,*integer*,...\]*  
Values marking areas from the input file, which are to be NULL in the resulting map

**landcover**=*float*  
Landcover in percent

**sharpness**=*float*  
Small values produce smooth structures, great values produce sharp, edgy structures - Range \[0-1\]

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

Creates a random generated map with values 0 or 1" "by given landcover and agglomeration value.

## <span id="notes">NOTES</span>

Related to r.pi.nlm.circ but using fractal landscapes instead of circular growth. Per default the size of the whole region is used for generating a random landscape, this can be constraint by assigning a class in a raster map with acts as mask for the generation of the random landscape (*nullval*). The landcover can be set manually, randomly or be taken from the input class coverage. The agglomeration level (*sharpness*) can be set manually or randomly. If similar random landscape with differing e.g. percentage coverage should be generated, then the *seed* can be set using any number and reused for any subsequent analysis.

## <span id="example">EXAMPLE</span>

An example for the North Carolina sample dataset: A random landscape with random percentage coverage and agglomeration factor:  

<div class="code">

    r.pi.nlm output=nlm.1 landcover=50

</div>

A random landscape is generated using the percentage coverage of class 5. The agglomeration factor is set randomly:  

<div class="code">

    r.pi.nlm input=landclass96 output=nlm.2 keyval=5

</div>

## <span id="see-also">SEE ALSO</span>

*[r.pi.nlm.circ](r.pi.nlm.circ.html), [r.pi.nlm.stats](r.pi.nlm.stats.html), [r.pi](r.pi.html)*

## <span id="authors">AUTHORS</span>

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

## SOURCE CODE

Available at: [r.pi.nlm source code](https://github.com/OSGeo/grass-addons/tree/raster/r.pi/r.pi.nlm) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.pi/r.pi.nlm))

Latest change: Thursday Feb 20 13:02:26 2025 in commit: 53de8196a10ba5a8a9121898ce87861d227137e3

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
