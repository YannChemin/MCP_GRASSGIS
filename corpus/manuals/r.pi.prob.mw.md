<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.pi.prob.mw*** - Probability analysis of 2 random points being in the same patch.

## KEYWORDS

[raster](raster.html), [landscape structure analysis](topic_landscape_structure_analysis.html), [proximity analysis](keywords.html#proximity%20analysis)

## SYNOPSIS

<div id="name">

**r.pi.prob.mw**  

</div>

**r.pi.prob.mw --help**  

<div id="synopsis">

**r.pi.prob.mw** \[-**p**\] **input**=*name* **output**=*name* \[**mask**=*string*\] **keyval**=*integer* **n**=*integer* \[**size**=*integer*\] \[**distance**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-p**  
Patch only flag. When set only places test-points in patches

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
Number of tests

**size**=*integer*  
Size of the output matrix

**distance**=*integer*  
Maximum distance at which two patches are seen as one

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

Probability analysis of 2 random points being in the same patch.

## <span id="notes">NOTES</span>

...

## <span id="example">EXAMPLE</span>

An example for the North Carolina sample dataset:

<div class="code">

    g.region -d
    ...

</div>

## <span id="see-also">SEE ALSO</span>

*[r.pi.corearea](r.pi.corearea.html), [r.pi.corr.mw](r.pi.corr.mw.html), [r.pi.csr.mw](r.pi.csr.mw.html), [r.pi.export](r.pi.export.html), [r.pi.graph](r.pi.graph.html), [r.pi.graph.dec](r.pi.graph.dec.html), [r.pi.graph.pr](r.pi.graph.pr.html), [r.pi.graph.red](r.pi.graph.red.html), [r.pi.grow](r.pi.grow.html), [r.pi.import](r.pi.import.html), [r.pi.index](r.pi.index.html), [r.pi.lm](r.pi.lm.html), [r.pi.odc](r.pi.odc.html), [r.pi.rectangle](r.pi.rectangle.html), [r.pi](r.pi.html)*

## <span id="authors">AUTHORS</span>

Programming: Elshad Shirinov  
Scientific concept: Dr. Martin Wegmann  
Department of Remote Sensing  
Remote Sensing and Biodiversity Unit  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

## SOURCE CODE

Available at: [r.pi.prob.mw source code](https://github.com/OSGeo/grass-addons/tree/raster/r.pi/r.pi.prob.mw) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.pi/r.pi.prob.mw))

Latest change: Friday Nov 20 16:39:26 2026 in commit: c4ff6550e8171802398bb098e4ef81fda014cc18

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
