<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.segment.hierarchical*** - Hierarchical segmentation

## KEYWORDS

[imagery](imagery.html), [segment](topic_segment.html), [parallel](keywords.html#parallel)

## SYNOPSIS

<div id="name">

**i.segment.hierarchical**  

</div>

**i.segment.hierarchical --help**  

<div id="synopsis">

**i.segment.hierarchical** **group**=*name* **thresholds**=*float*\[,*float*,...\] **output**=*name* \[**outputs_prefix**=*string*\] \[**method**=*string*\] \[**similarity**=*string*\] \[**minsizes**=*integer*\[,*integer*,...\]\] \[**memory**=*integer*\] \[**iterations**=*integer*\] \[**seeds**=*name*\] \[**bounds**=*name*\] \[**width**=*integer*\] \[**height**=*integer*\] \[**overlap**=*integer*\] \[**processes**=*integer*\] \[**move**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**group**=*name* **\[required\]**  
Name of input imagery group

**thresholds**=*float\[,*float*,...\]* **\[required\]**  
Segment thresholds

Default: *0.02,0.05*

**output**=*name* **\[required\]**  
Name of output segment raster map

**outputs_prefix**=*string*  
Name for output raster maps from segment

Default: *seg\_\_%.2f*

**method**=*string*  
Segmentation method

Default: *region_growing*

**similarity**=*string*  
Similarity calculation method

Default: *euclidean*

**minsizes**=*integer\[,*integer*,...\]*  
Minimum number of cells in a segment

**memory**=*integer*  
Memory in MB

Default: *300*

**iterations**=*integer*  
Maximum number of iterations

Default: *20*

**seeds**=*name*  
Name for input raster map with starting seeds

**bounds**=*name*  
Name of input bounding/constraining raster map

**width**=*integer*  
Tile width in pixels

**height**=*integer*  
Tile height in pixels

**overlap**=*integer*  
Tile overlap in pixels

Default: *0*

**processes**=*integer*  
Number of concurrent processes

**move**=*string*  
Path where move and copy the mapset

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.segment.hierarchical* performs a hierarchical segmentation on a image (group). The module uses *i.segment*.

## <span id="example">EXAMPLE</span>

TODO

## <span id="see-also">SEE ALSO</span>

*[i.segment](https://grass.osgeo.org/grass-stable/manuals/i.segment.html)*

## <span id="author">AUTHOR</span>

Pietro Zambelli (University of Trento)

## SOURCE CODE

Available at: [i.segment.hierarchical source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.segment.hierarchical) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.segment.hierarchical))

Latest change: Thursday Mar 05 14:47:35 2026 in commit: 4c42dd04e997b9d499eadc436b12d18c1083a461

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
