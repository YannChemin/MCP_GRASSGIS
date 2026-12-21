<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.stats.quantile*** - Compute category quantiles using two passes.

## KEYWORDS

[raster](raster.html), [statistics](topic_statistics.html), [zonal statistics](keywords.html#zonal%20statistics), [percentile](keywords.html#percentile), [quantile](keywords.html#quantile)

## SYNOPSIS

<div id="name">

**r.stats.quantile**  

</div>

**r.stats.quantile --help**  

<div id="synopsis">

**r.stats.quantile** \[-**rpt**\] **base**=*name* **cover**=*name* \[**quantiles**=*integer*\] \[**percentiles**=*float*\[,*float*,...\]\] \[**bins**=*integer*\] \[**output**=*name*\[,*name*,...\]\] \[**file**=*name*\] \[**separator**=*character*\] **format**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Create reclass map with statistics as category labels

**-p**  
Do not create output maps; just print statistics

**-t**  
Print statistics in table format \[deprecated\]

This flag is deprecated and will be removed in a future release. Use format=csv instead.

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

**base**=*name* **\[required\]**  
Name of base raster map

**cover**=*name* **\[required\]**  
Name of cover raster map

**quantiles**=*integer*  
Number of quantiles

**percentiles**=*float\[,*float*,...\]*  
List of percentiles

Default: *50*

**bins**=*integer*  
Number of bins to use

Default: *1000*

**output**=*name\[,*name*,...\]*  
Resultant raster map(s)

**file**=*name*  
Name for output file (if omitted or "-" output to stdout)

**separator**=*character*  
Field separator

Special characters: pipe, comma, space, tab, newline

**format**=*name* **\[required\]**  
Output format

Options: *plain, csv, json*

Default: *plain*

**plain**: Human readable text output

**csv**: CSV (Comma Separated Values)

**json**: JSON (JavaScript Object Notation)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.stats.quantile* is a tool to analyse exploratory statistics of a floating-point "cover layer" according to how it intersects with objects in a "base layer". It provides quantile calculations as selected "zonal statistics".

## <span id="notes">NOTES</span>

*r.stats.quantile* is intended to be a partial replacement for *[r.statistics](r.statistics.html)*, with support for floating-point cover maps. It provides quantile calculations, which are absent from *[r.stats.zonal](r.stats.zonal.html)*.

Quantiles are calculated following algorithm 7 from Hyndman and Fan (1996), which is also the default in R and numpy.

## <span id="example">EXAMPLE</span>

In this example, the raster polygon map `zipcodes` in the North Carolina sample dataset is used to calculate quantile raster statistics using the `elevation` raster map:

<div class="code">

    g.region raster=zipcodes -p

    # print quantiles
    r.stats.quantile base=zipcodes cover=elevation quantiles=3 -p
    27511:0:33.333333:134.717392
    27511:1:66.666667:143.985723
    27513:0:33.333333:140.669993
    27513:1:66.666667:146.279449
    27518:0:33.333333:115.140101
    27518:1:66.666667:129.893723
    [...]

    # write out percentile raster maps
    r.stats.quantile base=zipcodes cover=elevation percentiles=25,50,75 \
      output=zipcodes_elev_q25,zipcodes_elev_q50,zipcodes_elev_q75

</div>

## <span id="references">REFERENCES</span>

- Hyndman and Fan (1996) *Sample Quantiles in Statistical Packages*, **American Statistician**. American Statistical Association. 50 (4): 361-365. DOI: [10.2307/2684934](https://doi.org/10.2307/2684934%3E10.2307/2684934)
- [*Engineering Statistics Handbook: Percentile*](https://www.itl.nist.gov/div898/handbook/prc/section2/prc262.htm), NIST

## <span id="see-also">SEE ALSO</span>

*[r.quantile](r.quantile.html), [r.stats.zonal](r.stats.zonal.html), [r.statistics](r.statistics.html)*

## <span id="authors">AUTHORS</span>

Glynn Clements  
Markus Metz

## SOURCE CODE

Available at: [r.stats.quantile source code](https://github.com/OSGeo/grass/tree/main/raster/r.stats.quantile) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.stats.quantile))

Latest change: Saturday Oct 11 04:38:40 2025 in commit: 3dd71f5fab83b72a2db2da959fe075c5b3b52200

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
