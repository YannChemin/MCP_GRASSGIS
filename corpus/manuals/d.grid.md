<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.grid*** - Overlays a user-specified grid in the active display frame on the graphics monitor.

## KEYWORDS

[display](display.html), [cartography](topic_cartography.html), [graticule](keywords.html#graticule), [grid](keywords.html#grid)

## SYNOPSIS

<div id="name">

**d.grid**  

</div>

**d.grid --help**  

<div id="synopsis">

**d.grid** \[-**agwcdfnbt**\] **size**=*value* \[**origin**=*east,north*\] \[**direction**=*string*\] \[**width**=*float*\] \[**color**=*name*\] \[**border_color**=*name*\] \[**text_color**=*name*\] \[**bgcolor**=*name*\] \[**fontsize**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-a**  
Align the origin to the east-north corner of the current region

**-g**  
Draw geographic grid (referenced to current ellipsoid)

**-w**  
Draw geographic grid (referenced to WGS84 ellipsoid)

**-c**  
Draw '+' marks instead of grid lines

**-d**  
Draw '.' marks instead of grid lines

**-f**  
Draw fiducial marks instead of grid lines

**-n**  
Disable grid drawing

**-b**  
Disable border drawing

**-t**  
Disable text drawing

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

**size**=*value* **\[required\]**  
Size of grid to be drawn (in map units)

0 for north-south resolution of the current region. In map units or DDD:MM:SS format. Example: "1000" or "0:10"

**origin**=*east,north*  
Lines of the grid pass through this coordinate

Default: *0,0*

**direction**=*string*  
Draw only east-west lines, north-south lines, or both

Options: *both, east-west, north-south*

Default: *both*

**width**=*float*  
Grid line width

**color**=*name*  
Grid color

Either a standard color name or R:G:B triplet

Default: *gray*

**border_color**=*name*  
Border color

Either a standard color name or R:G:B triplet

Default: *black*

**text_color**=*name*  
Text color

Either a standard color name or R:G:B triplet

Default: *gray*

**bgcolor**=*name*  
Background color

Either a standard color name, R:G:B triplet, or "none"

Default: *none*

**fontsize**=*integer*  
Font size for gridline coordinate labels

Options: *1-72*

Default: *9*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*d.grid* overlays a grid of user-defined size and color in the active display frame on the graphics monitor. The grid can be created as a standard rectangular grid or a geographic grid.

If the user provides a **-g** flag a geographic (projected) grid will be drawn. With the **-g** flag the **size** argument accepts both decimal degrees and colon separated ddd:mm:ss coordinates (eg. `00:30:00` for half of a degree). A geographic grid cannot be drawn for a *latitude/longitude* or *XY* projection.

Colors may be standard named GRASS colors (red, green, aqua, etc.) or a numerical R:G:B triplet, where component values range from 0-255. Grid color can be set with option **color**. Options **text_color** and **bgcolor** set the color of the text and its background.

The grid drawing may be turned off by using the **-n** flag.  
The border drawing may be turned off by using the **-b** flag.  
The coordinate text may be turned off by using the **-t** flag.  

To draw grid lines at different intervals, e.g. at high latitudes, you can run the module twice, once with **direction**=*east-west* at one interval **size**, and again with **direction**=*north-south* at another interval **size**.

## <span id="examples">EXAMPLES</span>

To draw a red geographic grid with 30 minute grid spacing, run one of the following commands:

<div class="code">

    d.grid -g size=00:30:00 color=red

</div>

or

<div class="code">

    d.grid -g size=0.5 color=255:0:0

</div>

<div style="margin: 10px" align="center">

<img src="d_grid_red_grid.png" data-border="0" alt="d.grid red grid example" />  
*Figure: Showing a geographic grid in red line color*

</div>

To draw a blue standard rectangular grid at a 500 (meter) spacing run the following:

<div class="code">

    d.grid size=500 color=blue

</div>

<div style="margin: 10px" align="center">

<img src="d_grid_blue_grid.png" data-border="0" alt="d.grid blue grid example" />  
*Figure: Showing a rectangular grid in blue line color*

</div>

## <span id="see-also">SEE ALSO</span>

*[d.barscale](d.barscale.html), [d.legend](d.legend.html), [d.geodesic](d.geodesic.html), [d.rhumbline](d.rhumbline.html), [d.erase](d.erase.html), [d.frame](d.frame.html), [d.rast](d.rast.html), [v.mkgrid](v.mkgrid.html)*

## <span id="authors">AUTHORS</span>

James Westervelt, U.S. Army Construction Engineering Research Laboratory  
Geogrid support: Bob Covill  
Border support: Markus Neteler  
Text and RGB support: Hamish Bowman  
Background color implemented as part of GSoC 2016 by Adam Laza, CTU in Prague

## SOURCE CODE

Available at: [d.grid source code](https://github.com/OSGeo/grass/tree/main/display/d.grid) ([history](https://github.com/OSGeo/grass/commits/main/display/d.grid))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
