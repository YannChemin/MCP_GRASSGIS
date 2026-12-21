<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.quantile.ref*** - Determines quantile for input value from reference raster map layers.

## KEYWORDS

[raster](raster.html), [aggregation](topic_aggregation.html), [series](keywords.html#series), [statistics](keywords.html#statistics), [quantile](keywords.html#quantile)

## SYNOPSIS

<div id="name">

**r.quantile.ref**  

</div>

**r.quantile.ref --help**  

<div id="synopsis">

**r.quantile.ref** \[-**z**\] **input**=*name* \[**reference**=*name*\[,*name*,...\]\] \[**file**=*name*\] **output**=*name* \[**range**=*lo,hi*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-z**  
Do not keep files open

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

**reference**=*name\[,*name*,...\]*  
List ofreference raster maps

**file**=*name*  
Input file with one reference raster map name per line

**output**=*name* **\[required\]**  
Name for output raster map

**range**=*lo,hi*  
Ignore values outside this range

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.quantile.ref* computes for each pixel the quantile ranking of the input value against the reference maps: values of 0, 0.5 and 1.0 respectively indicate that the input value corresponds with the minimum, median or maximum of the reference values. A value of -1 is assigned if the input value is smaller than the minimum and a value of 2 is assigned if the input value is larger than the maximum.

*r.quantile.ref* can be regarded as the inverse of *r.series method=quantile*: while *r.series* calculates the value for a given quantile, *r.quantile.ref* calculates the quantile for a given value. This is useful to compare e.g. current environmental conditions to a time series of historical environmental conditions.

## <span id="example">EXAMPLE</span>

Create some reference rasters:

<div class="code">

    r.mapcalc "ref1 = 1"
    r.mapcalc "ref2 = 2"
    r.mapcalc "ref3 = 3"
    r.mapcalc "ref4 = 5"
    r.mapcalc "ref5 = 5"
    r.mapcalc "ref6 = 5"

</div>

Create a test raster with cell value 4.5:

<div class="code">

    r.mapcalc "test = 4.5"

</div>

Get the quantile of the test raster for the reference maps:

<div class="code">

    r.quantile.ref input=test reference=ref1,ref2,ref3,ref4,ref5,ref6 output=test_quant

</div>

The quantile corresponding to the value 4.5 is 0.55. Create a test raster with cell value 5:

<div class="code">

    r.mapcalc "test = 5"

</div>

Get the quantile of the test raster for the reference maps:

<div class="code">

    r.quantile.ref input=test reference=ref1,ref2,ref3,ref4,ref5,ref6 output=test_quant

</div>

The quantile corresponding to the value 5 is 0.8.

## <span id="see-also">SEE ALSO</span>

*[r.quantile](https://grass.osgeo.org/grass-stable/manuals/r.quantile.html), [r.series](https://grass.osgeo.org/grass-stable/manuals/r.series.html)*

## <span id="author">AUTHOR</span>

Markus Metz

## SOURCE CODE

Available at: [r.quantile.ref source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.quantile.ref) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.quantile.ref))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
