<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.shade*** - Drapes a color raster over an shaded relief or aspect map.

## KEYWORDS

[display](display.html), [elevation](topic_elevation.html), [relief](keywords.html#relief), [hillshade](keywords.html#hillshade), [visualization](keywords.html#visualization)

## SYNOPSIS

<div id="name">

**d.shade**  

</div>

**d.shade --help**  

<div id="synopsis">

**d.shade** \[-**n**\] **shade**=*name* **color**=*name* \[**brighten**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-n**  
Respect NULL values while drawing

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

**brighten**=*integer*  
Percent to brighten

Options: *-99-99*

Default: *0*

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

*d.shade* will drape a color raster map over a shaded relief map. In place of shaded relief, any raster map can be used including aspect or slope. The color raster map is usually an elevation raster map with colorful color table (as opposed to gray scale color table). However, any raster map can be used including categorical raster maps.

The advantage of this module is that it allows visualizing the shaded map without a need to create a new raster which would combine both. Comparing to creating shaded relief as semi-transparent overlay on the color raster map, this module gives result with more saturated colors.

The input for this module can be created for example using [r.slope.aspect](r.slope.aspect.html) or [r.relief](r.relief.html)  
.

## <span id="notes">NOTES</span>

Refer to the *[d.his](d.his.html)* help page for more details; *d.shade* is simply a frontend to that module.

## <span id="examples">EXAMPLES</span>

In this example, the `aspect` map in the North Carolina sample dataset is used to hillshade the `elevation` map:

<div class="code">

    g.region raster=aspect -p
    d.mon wx0
    d.shade shade=aspect color=elevation

</div>

![Elevation with aspect shades](dshade.png)

Figure: A detail of raster created by applying shading effect of aspect to elevation raster map from North Carolina dataset elevation map

In this next example, a shaded relief raster map is created and used to create a colorized hillshade:

<div class="code">

    g.region raster=elevation
    r.relief input=elevation output=elevation_shaded_relief

    d.mon wx1
    d.shade shade=elevation_shaded_relief color=elevation

</div>

Interesting visualizations can be created using different color tables for elevation raster map, for example using `haxby` color table.

## <span id="see-also">SEE ALSO</span>

*[d.his](d.his.html), [g.pnmcomp](g.pnmcomp.html), [r.shade](r.shade.html), [r.slope.aspect](r.slope.aspect.html), [r.relief](r.relief.html)  
[wxGUI 3D viewer (NVIZ)](wxGUI.nviz.html)*

## <span id="authors">AUTHORS</span>

Unknown; updated to GRASS 5.7 by Michael Barton

## SOURCE CODE

Available at: [d.shade source code](https://github.com/OSGeo/grass/tree/main/scripts/d.shade) ([history](https://github.com/OSGeo/grass/commits/main/scripts/d.shade))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
