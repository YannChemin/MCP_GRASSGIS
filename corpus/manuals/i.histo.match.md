<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.histo.match*** - Calculate histogram matching of several images.

## KEYWORDS

[imagery](imagery.html), [histogram matching](topic_histogram_matching.html)

## SYNOPSIS

<div id="name">

**i.histo.match**  

</div>

**i.histo.match --help**  

<div id="synopsis">

**i.histo.match** **input**=*name*\[,*name*,...\] \[**suffix**=*string*\] \[**output**=*name*\] \[**database**=*name*\] \[**max**=*integer*\] \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*name\[,*name*,...\]* **\[required\]**  
Name of raster maps to be analyzed

**suffix**=*string*  
Suffix for output maps

Default: *match*

**output**=*name*  
Name for mosaic output map

**database**=*name*  
DEPRECATED, do not use

**max**=*integer*  
Number of the maximum value for raster maps

Default: *255*

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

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

*i.histo.match* performs histogram matching on the given input images.

## <span id="notes">NOTES</span>

The histogram matching method is based on the method Cumulative Distribution Function (CDF) of two or more histograms. Each value of original CDF is compared with the target histogram in order to obtain the target CDF value closest to the original value.

## <span id="example">EXAMPLE</span>

This example is based the [North Carolina GRASS sample data set](https://grass.osgeo.org/download/sample-data), \[complete GRASS location\].

<div>

``` code
# create the output with histogram matching
i.histo.match input=lsat5_1987_10,lsat7_2000_10

# set grey color to the new maps
r.colors map=lsat5_1987_10.match color=grey
r.colors map=lsat7_2000_10.match color=grey

# visualize and compare the results
```

</div>

##### Original data:

<img src="i_histo_match_original.png" data-border="1" />  

##### Matched data:

<img src="i_histo_match_matched.png" data-border="1" />  

## <span id="see-also">SEE ALSO</span>

*[i.ortho.photo](https://grass.osgeo.org/grass-stable/manuals/i.ortho.photo.html), [i.rectify](https://grass.osgeo.org/grass-stable/manuals/i.rectify.html)*

## <span id="authors">AUTHORS</span>

Laura Zampa 2004, student of Dipartimento di Informatica e Telecomunicazioni, Facolta' di Ingegneria, University of Trento and ITC-irst, Trento (Italy); original PERL code

Luca Delucchi, Fondazione E. Mach (Italy); implementation with Python / SQLite

Stefan Blumentrath (Norway); current, parallelized implementation with Numpy

## SOURCE CODE

Available at: [i.histo.match source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.histo.match) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.histo.match))

Latest change: Wednesday Jul 01 11:49:28 2026 in commit: 7caa290cf2572948dbcab33564ccf9a6844a8466

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
