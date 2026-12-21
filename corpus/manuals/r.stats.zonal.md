<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.stats.zonal*** - Calculates category or object oriented statistics (accumulator-based statistics).

## KEYWORDS

[raster](raster.html), [statistics](topic_statistics.html), [zonal statistics](keywords.html#zonal%20statistics)

## SYNOPSIS

<div id="name">

**r.stats.zonal**  

</div>

**r.stats.zonal --help**  

<div id="synopsis">

**r.stats.zonal** \[-**cr**\] **base**=*name* **cover**=*name* **method**=*string* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Cover values extracted from the category labels of the cover map

**-r**  
Create reclass map with statistics as category labels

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

Options: *count, sum, min, max, range, average, avedev, variance, stddev, skewness, kurtosis, variance2, stddev2, skewness2, kurtosis2*

**count**: Count of values in specified objects

**sum**: Sum of values in specified objects

**min**: Minimum of values in specified objects

**max**: Maximum of values in specified objects

**range**: Range of values (max - min) in specified objects

**average**: Average of values in specified objects

**avedev**: Average deviation of values in specified objects

**variance**: Variance of values in specified objects

**stddev**: Standard deviation of values in specified objects

**skewness**: Skewness of values in specified objects

**kurtosis**: Kurtosis of values in specified objects

**variance2**: (2-pass) Variance of values in specified objects

**stddev2**: (2-pass) Standard deviation of values in specified objects

**skewness2**: (2-pass) Skewness of values in specified objects

**kurtosis2**: (2-pass) Kurtosis of values in specified objects

**output**=*name* **\[required\]**  
Resultant raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.stats.zonal* is a tool to analyse exploratory statistics of a floating-point "cover layer" according to how it intersects with objects in a "base layer". A variety of standard statistical measures are possible. This type of analysis is often called *zonal statistics*. The zones are specified as the **base** raster map and the statistics are computed from cells in the **cover** raster map. Notably, the output of this module is spatial: The resulting values are recorded as cell values in the **output** raster map.

## <span id="notes">NOTES</span>

*r.stats.zonal* is intended to be a partial replacement for *[r.statistics](r.statistics.html)*, with support for floating-point cover maps at the expense of not supporting quantiles. For this, see *[r.stats.quantile](r.stats.quantile.html)*.

## <span id="example">EXAMPLE</span>

In this example, the raster polygon map `zipcodes` in the North Carolina sample dataset is used to calculate zonal raster statistics using the `elevation` raster map:

<div class="code">

    g.region raster=zipcodes -p

    # pixel count in zipcode areas
    r.stats.zonal base=zipcodes cover=elevation method=count output=zipcodes_elev_count
    r.colors zipcodes_elev_count color=gyr -g

    # average elevation in zipcode areas
    r.stats.zonal base=zipcodes cover=elevation method=average output=zipcodes_elev_avg
    r.colors zipcodes_elev_avg color=elevation -g

</div>

<div align="center" style="margin: 10px">

[<img src="r_stats.zonal.png" data-border="0" alt="Zonal (average) elevation statistics" />](r_stats.zonal.png)  
  
*Figure: ZIP code map on the left shows ZIP code areas, elevation map the respective values per pixel, zonal statistics map on the right shows the average elevation per zone (all maps: spatial subset).*

</div>

## <span id="see-also">SEE ALSO</span>

- *[r.stats.quantile](r.stats.quantile.html)* for computing quantiles in zones (objects in base raster map),
- *[r.quantile](r.quantile.html)* for computing quantiles of a whole raster map,
- *[r.statistics](r.statistics.html)* for categorical (integer) zonal statistics,
- *[r.univar](r.univar.html)* for zonal statistics with textual (non-spatial) output,
- *[v.vect.stats](v.vect.stats.html)* for statistics of vector points in vector areas.

## <span id="author">AUTHOR</span>

Glynn Clements

## SOURCE CODE

Available at: [r.stats.zonal source code](https://github.com/OSGeo/grass/tree/main/raster/r.stats.zonal) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.stats.zonal))

Latest change: Wednesday Sep 16 22:07:42 2026 in commit: e8fd76f1e2baf4128da36c04e038643f45ddf6a3

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
