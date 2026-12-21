<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.statistics*** - Calculates category or object oriented statistics.

## KEYWORDS

[raster](raster.html), [statistics](topic_statistics.html), [zonal statistics](keywords.html#zonal%20statistics)

## SYNOPSIS

<div id="name">

**r.statistics**  

</div>

**r.statistics --help**  

<div id="synopsis">

**r.statistics** \[-**c**\] **base**=*name* **cover**=*name* **method**=*string* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Cover values extracted from the category labels of the cover map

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

**method**=*string* **\[required\]**  
Method of object-based statistic

Options: *diversity, average, mode, median, avedev, stddev, variance, skewness, kurtosis, min, max, sum*

**diversity**: Diversity of values in specified objects in %%

**average**: Average of values in specified objects

**mode**: Mode of values in specified objects

**median**: Median of values in specified objects

**avedev**: Average deviation of values in specified objects

**stddev**: Standard deviation of values in specified objects

**variance**: Variance of values in specified objects

**skewness**: Skewnes of values in specified objects

**kurtosis**: Kurtosis of values in specified objects

**min**: Minimum of values in specified objects

**max**: Maximum of values in specified objects

**sum**: Sum of values in specified objects

**output**=*name* **\[required\]**  
Resultant raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.statistics* is a tool to analyse exploratory statistics of a categorical "cover layer" according to how it intersects with objects in a "base layer". A variety of standard statistical measures are possible (called "zonal statistics" in some GIS). All cells in the base layer are considered one object for the analysis. For some applications, one will first want to prepare the input data so that all areas of contiguous cell category values in the base layer are uniquely identified, which can be done with *r.clump*.  
The available methods are the following:

- average deviation
- average
- diversity
- kurtosis
- maximum
- median
- minimum
- mode
- skewness
- standard deviation
- sum
- variance

The calculations will be performed on each area of data of the cover layers which fall within each unique value, or category, of the base layer.

Setting the *-c* flag the category labels of the covering raster layer will be used. This is nice to avoid the GRASS limitation to integer in raster maps because using category values floating point numbers can be stored.

All calculations create an output layer. The output layer is a reclassified version of the base layer with identical category values, but modified category labels - the results of the calculations are stored in the category labels of the output layer.

## <span id="notes">NOTES</span>

For floating-point cover map support, see the alternative *[r.stats.zonal](r.stats.zonal.html)*. For quantile calculations with support for floating-point cover maps, see the alternative *[r.stats.quantile](r.stats.quantile.html)*.

## <span id="examples">EXAMPLES</span>

Calculation of average elevation of each field in the Spearfish region:

<div class="code">

    r.statistics base=fields cover=elevation.dem out=elevstats method=average
    r.category elevstats
    r.mapcalc "fieldelev = @elevstats"
    r.univar fieldelev

</div>

## <span id="see-also">SEE ALSO</span>

*[r.category](r.category.html), [r.clump](r.clump.html), [r.mode](r.mode.html), [r.mapcalc](r.mapcalc.html), [r.neighbors](r.neighbors.html), [r.stats.quantile](r.stats.quantile.html), [r.stats.zonal](r.stats.zonal.html), [r.univar](r.univar.html)*

## <span id="author">AUTHOR</span>

Martin Schroeder, Geographisches Institut Heidelberg, Germany

## SOURCE CODE

Available at: [r.statistics source code](https://github.com/OSGeo/grass/tree/main/raster/r.statistics) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.statistics))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
