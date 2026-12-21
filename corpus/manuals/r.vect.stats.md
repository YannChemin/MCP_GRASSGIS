<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.vect.stats*** - Bins vector points into a raster map.

## KEYWORDS

[raster](raster.html), [vector](topic_vector.html), [points](keywords.html#points), [binning](keywords.html#binning)

## SYNOPSIS

<div id="name">

**r.vect.stats**  

</div>

**r.vect.stats --help**  

<div id="synopsis">

**r.vect.stats** **input**=*name* **output**=*name* \[**column**=*name*\] \[**method**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of input vector map

Or data source for direct OGR access

**output**=*name* **\[required\]**  
Name for output raster map

**column**=*name*  
Name of attribute column for statistics

**method**=*string*  
Statistic to use for raster values

Options: *n, min, max, range, sum, mean, stddev, variance, coeff_var, median, percentile, skewness, trimmean*

Default: *mean*

**n**: Number of points in cell

**min**: Minimum value of point values in cell

**max**: Maximum value of point values in cell

**range**: Range of point values in cell

**sum**: Sum of point values in cell

**mean**: Mean (average) value of point values in cell

**stddev**: Standard deviation of point values in cell

**variance**: Variance of point values in cell

**coeff_var**: Coefficient of variance of point values in cell

**median**: Median value of point values in cell

**percentile**: Pth (nth) percentile of point values in cell

**skewness**: Skewness of point values in cell

**trimmean**: Trimmed mean of point values in cell

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.vect.stats* bins points from a vector map into a raster map.

Use *[g.region](https://grass.osgeo.org/grass-stable/manuals/g.region.html)* to set the extent and resolution of the resulting raster.

## <span id="examples">EXAMPLES</span>

Calculate number of schools in grid of spatial resolution 1km:

<div class="code">

    g.region res=1000 vector=schools_wake
    r.vect.stats input=schools_wake output=schools_count

</div>

Calculate sum of atribute column CAPACITYTO:

<div class="code">

    r.vect.stats input=schools_wake output=schools_capacity_sum column=CAPACITYTO method=sum

</div>

<img src="r_to_vect_schools_count.png" data-border="0" alt="Number of schools in grid of spatial resolution 1km" /> <img src="r_to_vect_schools_sum.png" data-border="0" alt="Sum of atribute column CAPACITYTO in grid of spatial resolution 1km" />  
*Figure: Number of schools (left part) and sum of CAPACITYTO attribute column (right part) in grid of spatial resolution 1km.*

## <span id="see-also">SEE ALSO</span>

*[g.region](https://grass.osgeo.org/grass-stable/manuals/g.region.html), [v.out.ascii](https://grass.osgeo.org/grass-stable/manuals/v.out.ascii.html), [r.in.xyz](https://grass.osgeo.org/grass-stable/manuals/r.in.xyz.html), [r.in.lidar](https://grass.osgeo.org/grass-stable/manuals/r.in.lidar.html)*

## <span id="authors">AUTHORS</span>

Vaclav Petras, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)  
Column and method parameters added by Martin Landa, [CTU GeoForAll Lab](https://geomatics.fsv.cvut.cz/research/geoforall/)

## SOURCE CODE

Available at: [r.vect.stats source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.vect.stats) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.vect.stats))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
