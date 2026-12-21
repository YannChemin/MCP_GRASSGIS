<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.circle*** - Creates a raster map containing concentric rings around a given point.

## KEYWORDS

[raster](raster.html), [buffer](topic_buffer.html), [geometry](keywords.html#geometry), [circle](keywords.html#circle)

## SYNOPSIS

<div id="name">

**r.circle**  

</div>

**r.circle --help**  

<div id="synopsis">

**r.circle** \[-**b**\] **output**=*name* **coordinates**=*east,north* \[**min**=*float*\] \[**max**=*float*\] \[**multiplier**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-b**  
Generate binary raster map

Generate binary pattern only (useful for creating mask)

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

**coordinates**=*east,north* **\[required\]**  
The coordinate of the center (east,north)

**min**=*float*  
Minimum radius for ring/circle map (in meters)

**max**=*float*  
Maximum radius for ring/circle map (in meters)

**multiplier**=*float*  
Data value multiplier

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.circle* creates an output raster map centered on the *x,y* values specified with the *coordinate* parameter, out to the edge of the current region. The output cell values increase linearly from the specified center. The *min* and *max* parameters control the inner and outer output raster map radii, respectively.

The *mult* parameter can be used to multiply the output raster cells by a common factor. Note that this parameter does not affect the output raster position or size; only the z-values are changed with this parameter.

Binary-output raster maps (solid circles of one value) can be created with the **-b** flag. Raster maps so created can be used to create binary filters for use in *i.ifft* (inverse Fourier transformations; apply filter with *r.mask*).

## <span id="examples">EXAMPLES</span>

Generate a raster circle at current map center with a radius of 300m and outwardly increasing raster values:

<div class="code">

    EASTCENTER=`g.region -c |  awk ' /center easting:/ { print $3 }'`
    NORTHCENTER=`g.region -c | awk ' /center northing:/ { print $3 }'`
    r.circle output=circle coordinate=${EASTCENTER},${NORTHCENTER} max=300

</div>

Generate a binary raster ring around current map center with an inner radius of 500m and an outer radius of 1000m:

<div class="code">

    EASTCENTER=`g.region -c |  awk ' /center easting:/ { print $3 }'`
    NORTHCENTER=`g.region -c | awk ' /center northing:/ { print $3 }'`
    r.circle -b output=circle coordinate=${EASTCENTER},${NORTHCENTER} min=500 max=1000

</div>

## <span id="see-also">SEE ALSO</span>

*[g.region](g.region.html), [g.remove](g.remove.html), [g.rename](g.rename.html), [i.fft](i.fft.html), [i.ifft](i.ifft.html), [r.mask](r.mask.html)*

## <span id="authors">AUTHORS</span>

Bill Brown, U.S. Army Construction Engineering Research Laboratory  
Additional flag/min/max parameter by Markus Neteler, University of Hannover

## SOURCE CODE

Available at: [r.circle source code](https://github.com/OSGeo/grass/tree/main/raster/r.circle) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.circle))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
