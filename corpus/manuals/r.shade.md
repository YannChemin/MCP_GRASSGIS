<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.shade*** - Drapes a color raster over an shaded relief or aspect map.

## KEYWORDS

[raster](raster.html), [elevation](topic_elevation.html), [relief](keywords.html#relief), [hillshade](keywords.html#hillshade), [visualization](keywords.html#visualization)

## SYNOPSIS

<div id="name">

**r.shade**  

</div>

**r.shade --help**  

<div id="synopsis">

**r.shade** \[-**c**\] **shade**=*name* **color**=*name* **output**=*name* \[**brighten**=*integer*\] \[**bgcolor**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Use colors from color tables for NULL values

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

**shade**=*name* **\[required\]**  
Name of shaded relief or aspect raster map

**color**=*name* **\[required\]**  
Name of raster to drape over relief raster map

Typically, this raster is elevation or other colorful raster

**output**=*name* **\[required\]**  
Name of shaded raster map

**brighten**=*integer*  
Percent to brighten

Options: *-99-99*

Default: *0*

**bgcolor**=*name*  
Color to use instead of NULL values

Either a standard color name, R:G:B triplet, or "none"

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.shade* will drape a color raster map over a shaded relief map. In place of shaded relief, any raster map can be used including aspect or slope. The color raster map is usually an elevation raster map with colorful color table (as opposed to gray scale color table). However, any raster map can be used including categorical raster maps. The result is a raster map created from elevation and the shade raster.

Comparing to creating shaded relief as semi-transparent overlay on the color raster map, this module gives result with more saturated colors.

The input for this module can be created for example using *[r.slope.aspect](r.slope.aspect.html)* or *[r.relief](r.relief.html)*.

NULL values are propagated by default, so if any of the two input rasters contains NULL cell NULL will be also in the output. If **-c** flag is used and cell in **color** raster is NULL, just **shade** color is used. If cell in **shade** raster is NULL, shading effect is not applied and original colors are used. If **bgcolor** option is used, NULL value in any input raster will be in the output replaced by the given color.

## <span id="notes">NOTES</span>

Refer to the *[r.his](r.his.html)* help page for more details; *r.shade* is a frontend to that module with addition of brightness support similar to one provided by *[d.shade](d.shade.html)*. However, note that the brightness is not implemenented in the same way as for *[d.shade](d.shade.html)* and the results might be different. *r.shade* is using method described in *[r.his](r.his.html)* manual page.

## <span id="examples">EXAMPLES</span>

In this example, the `aspect` map in the North Carolina sample dataset is used to hillshade the `elevation` map:

<div class="code">

    g.region raster=aspect -p
    r.shade shade=aspect color=elevation output=elevation_aspect_shaded

    d.mon wx0
    d.rast elevation_aspect_shaded

</div>

In this next example, a shaded relief raster map is created and used to create a colorized hillshade raster map for later use:

<div class="code">

    g.region raster=elevation
    r.relief input=elevation output=elevation_shaded_relief

    r.shade shade=elevation_shaded_relief color=elevation \
        output=elevation_relief_shaded

    d.mon wx1
    d.rast elevation_relief_shaded

</div>

Interesting visualizations can be created using different color tables for elevation raster map, for example using `haxby` color table.

![Elevation with shaded relief (hillshade)](rshade.png)

Figure: A detail of raster created by applying shading effect of shaded relief (hillshade) to elevation raster map from North Carolina dataset elevation map

## <span id="see-also">SEE ALSO</span>

*[r.his](r.his.html), [d.his](d.his.html), [d.shade](d.shade.html), [g.pnmcomp](g.pnmcomp.html), [r.slope.aspect](r.slope.aspect.html), [r.relief](r.relief.html)*

## <span id="authors">AUTHORS</span>

Hamish Bowman  
Vaclav Petras, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)  
Inspired by *[d.shade](d.shade.html)* and manual for *[r.his](r.his.html)*.

## SOURCE CODE

Available at: [r.shade source code](https://github.com/OSGeo/grass/tree/main/scripts/r.shade) ([history](https://github.com/OSGeo/grass/commits/main/scripts/r.shade))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
