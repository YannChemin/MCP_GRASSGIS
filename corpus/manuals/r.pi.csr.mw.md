<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.pi.csr.mw*** - Complete Spatial Randomness analysis on moving window.

## KEYWORDS

[raster](raster.html), [landscape structure analysis](topic_landscape_structure_analysis.html), [complete spatial randomness](keywords.html#complete%20spatial%20randomness)

## SYNOPSIS

<div id="name">

**r.pi.csr.mw**  

</div>

**r.pi.csr.mw --help**  

<div id="synopsis">

**r.pi.csr.mw** **input**=*name* **output**=*name* \[**mask**=*string*\] **keyval**=*integer* **n**=*integer* **method**=*string* \[**size**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of input raster map

**output**=*name* **\[required\]**  
Name for output raster map

**mask**=*string*  
Name of the mask raster file

**keyval**=*integer* **\[required\]**  
Category value of the patches

**n**=*integer* **\[required\]**  
Number of repetitions to calculate reference value

**method**=*string* **\[required\]**  
Method to calculate resulting index

Options: *clark_evans, donnelly*

**size**=*integer*  
Size of the output matrix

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

Complete Spatial Randomness (CSR) analysis based on a moving window. This function uses either the Clark and Evans (1954) or Donnelly (1978) aggregation index for testing of clustering of point patterns.

## <span id="notes">NOTES</span>

...

## <span id="example">EXAMPLE</span>

An example for the North Carolina sample dataset: Compute the CSR for the whole landscape of *landclass96* using class 5 (1000 iteration) using the Clark Evans method:  

<div class="code">

    v.random output=randompoints n=100 zmin=0.0 zmax=0.0
    v.to.rast input=randompoints output=randompoints  use=val val=1
    r.pi.csr.mw input=randompoints keyval=1 n=1000 method=clark_evans output=csr1

</div>

The results for the whole landscape is prompted to the console. Compute the CSR for a defined moving window size of *landclass96* using class 5 (1000 iteration, Clark Evans method):  

<div class="code">

    r.pi.csr.mw input=randompoints keyval=5 n=1000 method=clark_evans size=7 output=csr1

</div>

## <span id="see-also">SEE ALSO</span>

*[r.pi.corearea](r.pi.corearea.html), [r.pi.corr.mw](r.pi.corr.mw.html), [r.pi.export](r.pi.export.html), [r.pi.graph](r.pi.graph.html), [r.pi.graph.dec](r.pi.graph.dec.html), [r.pi.graph.pr](r.pi.graph.pr.html), [r.pi.graph.red](r.pi.graph.red.html), [r.pi.grow](r.pi.grow.html), [r.pi.import](r.pi.import.html), [r.pi.index](r.pi.index.html), [r.pi.lm](r.pi.lm.html), [r.pi.odc](r.pi.odc.html), [r.pi.prob.mw](r.pi.prob.mw.html), [r.pi.rectangle](r.pi.rectangle.html), [r.pi](r.pi.html)*

## <span id="authors">AUTHORS</span>

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

## SOURCE CODE

Available at: [r.pi.csr.mw source code](https://github.com/OSGeo/grass-addons/tree/raster/r.pi/r.pi.csr.mw) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.pi/r.pi.csr.mw))

Latest change: Thursday Feb 20 13:02:26 2025 in commit: 53de8196a10ba5a8a9121898ce87861d227137e3

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
