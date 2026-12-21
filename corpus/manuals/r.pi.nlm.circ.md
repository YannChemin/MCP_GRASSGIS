<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.pi.nlm.circ*** - Creates a random landscape with defined attributes.

## KEYWORDS

[raster](raster.html), [landscape structure analysis](topic_landscape_structure_analysis.html), [neutral landscapes](keywords.html#neutral%20landscapes)

## SYNOPSIS

<div id="name">

**r.pi.nlm.circ**  

</div>

**r.pi.nlm.circ --help**  

<div id="synopsis">

**r.pi.nlm.circ** **output**=*name* **size**=*x,y* **landcover**=*float* **count**=*integer* \[**seed**=*integer*\] \[**title**=*"phrase"*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**output**=*name* **\[required\]**  
Name for output raster map

**size**=*x,y* **\[required\]**  
Size of the map

**landcover**=*float* **\[required\]**  
Landcover in percent

**count**=*integer* **\[required\]**  
Number of the patches to create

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

*r.pi.nlm.circ* is a random patch generator. It creates a random landscape with defined attributes.

## <span id="notes">NOTES</span>

The user must specify the names of the raster map layers to be used for *input* and *output*, the *landcover*, the *size*, the *count* used, the *keyval* of the class of interest of the input raster map.

**Input**  
The *Input* is potentially used for Landcover, size and count.

**keyval**  
The *keyval* is used to compute landcover and count if not declared.

**landcover**  
The *landcover* defines the amount of cover, if not declared, the landcover of keyval of input is used.

**count**  
The *count* defines the amount of patches in the landscape, if not defined, the amount of patches in the input is used, if 0 is inserted, random amount of patches are created. Values from 1-n can be defined for a fixed number of patches.

**size**  
The *size* defines the size of the artificial landscape. If not declared the size of the actual region is taken.

**seed**  
The *seed* defiens the seed of random points. If all settings and the seed is fixed, then the patches won't be random anymore, but fixed. The user will receive everytime the same landscape.

**xxx**  
The *xxx* ....

**xxx**  
The *xxx* ....

## <span id="example">EXAMPLE</span>

An example for the North Carolina sample dataset:

<div class="code">

    g.region -d
    ...

</div>

## <span id="see-also">SEE ALSO</span>

*[r.pi.nlm](r.pi.nlm.html), [r.pi.nlm.stats](r.pi.nlm.stats.html), [r.pi](r.pi.html)*

## <span id="authors">AUTHORS</span>

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

## SOURCE CODE

Available at: [r.pi.nlm.circ source code](https://github.com/OSGeo/grass-addons/tree/raster/r.pi/r.pi.nlm.circ) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.pi/r.pi.nlm.circ))

Latest change: Friday Feb 21 10:10:05 2025 in commit: 7d78fe34868674c3b6050ba1924e1c5675d155c9

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
