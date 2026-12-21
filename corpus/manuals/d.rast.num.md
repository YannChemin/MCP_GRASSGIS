<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.rast.num*** - Overlays cell category values on a raster map displayed in the active graphics frame.

## KEYWORDS

[display](display.html), [map annotations](topic_map_annotations.html), [raster](keywords.html#raster)

## SYNOPSIS

<div id="name">

**d.rast.num**  

</div>

**d.rast.num --help**  

<div id="synopsis">

**d.rast.num** \[-**af**\] **map**=*name* \[**text_color**=*name*\] \[**grid_color**=*name*\] \[**precision**=*integer*\] \[**font**=*string*\] \[**path**=*name*\] \[**charset**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-a**  
Align grids with raster cells

**-f**  
Get text color from cell color value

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

**map**=*name* **\[required\]**  
Name of raster map

**text_color**=*name*  
Text color

Either a standard color name or R:G:B triplet

Default: *black*

**grid_color**=*name*  
Grid color

Either a standard color name, R:G:B triplet, or "none"

Default: *gray*

**precision**=*integer*  
Number of significant digits (floating point only)

Options: *0, 1, 2, 3, 4, 5, 6, 7, 8, 9*

Default: *1*

**font**=*string*  
Font name

**path**=*name*  
Path to font file

**charset**=*string*  
Text encoding (only applicable to TrueType fonts)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*d.rast.num* overlays cell category values onto a raster map layer displayed on the user's graphics monitor. Category values will be displayed in the text color given and scaled to fit within a single cell. A grid outlining each map cell will also be overlain in a user-specified color, unless it has been set to "none".

If no grid color is given the default will be used. If no map layer is specified, the program will use whatever raster map layer is currently displayed in the active frame on the graphics monitor.

If the **-f** flag is given the displayed number will take on the color of the base map in that cell.

## <span id="notes">NOTES</span>

The user is advised to set the current region to a relatively small area (i.e., less than 100 rows by 100 columns); otherwise, the individual cells being displayed will be small and the category value associated with each will be difficult to see. No data cells are indicated with "Null".

## <span id="example">EXAMPLE</span>

Distance from the streams network (North Carolina sample dataset):

<div class="code">

    g.region raster=streams_derived -p
    r.grow.distance input=streams_derived distance=dist_from_streams
    d.rast.num dist_from_streams -a

</div>

<div align="center" style="margin: 10px">

<img src="d_rast_num_zoom.png" data-border="0" alt="Euclidean distance from the streams network in meters" />  
*Euclidean distance from the streams network in meters (detail, numbers shown with d.rast.num)*

</div>

## <span id="see-also">SEE ALSO</span>

*[d.frame](d.frame.html), [d.grid](d.grid.html), [d.rast](d.rast.html), [d.rast.arrow](d.rast.arrow.html), [d.rast.edit](d.rast.edit.html), [g.region](g.region.html), [r.slope.aspect](r.slope.aspect.html)*

## <span id="authors">AUTHORS</span>

Raghavan Srinivasan, and Chris Rewerts,  
Agricultural Engineering, Purdue University

## SOURCE CODE

Available at: [d.rast.num source code](https://github.com/OSGeo/grass/tree/main/display/d.rast.num) ([history](https://github.com/OSGeo/grass/commits/main/display/d.rast.num))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
