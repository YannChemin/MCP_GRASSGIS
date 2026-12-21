<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.water.outlet*** - Creates watershed basins from a drainage direction map.

## KEYWORDS

[raster](raster.html), [hydrology](topic_hydrology.html), [watershed](keywords.html#watershed)

## SYNOPSIS

<div id="name">

**r.water.outlet**  

</div>

**r.water.outlet --help**  

<div id="synopsis">

**r.water.outlet** **input**=*name* **output**=*name* **coordinates**=*east,north* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of input drainage direction map

**output**=*name* **\[required\]**  
Name for output watershed basin map

**coordinates**=*east,north* **\[required\]**  
Coordinates of outlet point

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

*r.water.outlet* generates a watershed basin from a drainage direction map and a set of coordinates representing the outlet point of the watershed.

Input drainage direction map indicates the "aspect" for each cell. Multiplying positive values by 45 will give the direction in degrees that the surface runoff will travel from that cell. The value -1 indicates that the cell is a depression area. Other negative values indicate that surface runoff is leaving the boundaries of the current geographic region. The absolute value of these negative cells indicates the direction of flow. This raster map is generated from *[r.watershed](r.watershed.html)*.

Output raster map values of one (1) indicate the watershed basin. Values of zero (0) are not in the watershed basin.

## <span id="notes">NOTES</span>

In the context of this program, a watershed basin is the region upstream of an outlet point. Thus, if the user chooses an outlet point on a hill slope, the resulting map will be a thin sliver of land representing the overland slope uphill of the point.

## <span id="example">EXAMPLE</span>

A watershed in the [North Carolina sample dataset](https://grass.osgeo.org/download/data/) region:

<div class="code">

    g.region raster=elev_lid792_1m -p
    # the watershed outlet position should be placed on a stream (from
    # accumulation map):
    r.watershed elev_lid792_1m threshold=5000 accumulation=accum_5K drainage=draindir_5K basin=basin_5K
    r.water.outlet input=draindir_5K output=basin_A30 coordinates=638740.423248,220271.519225

    d.mon wx0
    d.rast map=accum_5K
    d.rast map=basin_A30

    # overlay with transparency
    r.colors map=basin_A30 color=grey
    d.his h=accum_5K i=basin_A30

    # report outlet size in ha
    r.report map=basin_A30 units=h

</div>

<img src="r_water_outlet.png" data-border="0" />  
*Figure: Watershed draped over flow accumulation*

## <span id="see-also">SEE ALSO</span>

*[r.wateroutlet.lessmem](https://grass.osgeo.org/grass8/manuals/addons/r.wateroutlet.lessmem.html) (addon), [d.where](d.where.html), [r.basins.fill](r.basins.fill.html), [r.watershed](r.watershed.html), [r.topidx](r.topidx.html)*

## <span id="author">AUTHOR</span>

Charles Ehlschlaeger, U.S. Army Construction Engineering Research Laboratory

## SOURCE CODE

Available at: [r.water.outlet source code](https://github.com/OSGeo/grass/tree/main/raster/r.water.outlet) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.water.outlet))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
