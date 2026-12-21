<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.rast*** - Displays user-specified raster map in the active graphics frame.

## KEYWORDS

[display](display.html), [graphics](topic_graphics.html), [raster](keywords.html#raster)

## SYNOPSIS

<div id="name">

**d.rast**  

</div>

**d.rast --help**  

<div id="synopsis">

**d.rast** \[-**ni**\] **map**=*name* \[**values**=*value\[-value\]*\[,*value\[-value\]*,...\]\] \[**bgcolor**=*color*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-n**  
Make null cells opaque

**-i**  
Invert value list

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
Name of raster map to be displayed

**values**=*value\[-value\]\[,*value\[-value\]*,...\]*  
List of categories or values to be displayed

**bgcolor**=*color*  
Background color (for null)

Either a standard color name or R:G:B triplet

Default: *white*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*d.rast* displays the specified raster map in the active display frame on the graphics monitor.

## <span id="example">EXAMPLE</span>

Display raster map "elevation":

<div class="code">

    d.rast map=elevation

</div>

<div align="center" style="margin: 10px">

<img src="d_rast_elevation.png" data-border="0" alt="d.rast elevation" />  
*Figure: elevation raster map visualization*

</div>

Display raster map "elevation" but only the raster cells with values between 75 and 80 meters:

<div class="code">

    d.rast map=elevation values=75-80

</div>

<div align="center" style="margin: 10px">

<img src="d_rast_elevation_values.png" data-border="0" alt="d.rast elevation with values" />  
*Figure: elevation raster map showing values between 75 and 80 meters*

</div>

Display raster map "landuse96_28m" but only categories 1 and 2:

<div class="code">

    d.rast landuse96_28m values=1,2

</div>

<div align="center" style="margin: 10px">

<img src="d_rast_landuse.png" data-border="0" alt="d.rast landuse" />  
*Figure: landuse raster map showing categories 1 and 2*

</div>

## <span id="see-also">SEE ALSO</span>

*[d.rast.arrow](d.rast.arrow.html), [d.rast.num](d.rast.num.html), [d.rast.leg](d.rast.leg.html), [d.legend](d.legend.html), [d.mon](d.mon.html), [d.erase](d.erase.html), [d.vect](d.vect.html)*

*[wxGUI](wxGUI.html)*

## <span id="author">AUTHOR</span>

James Westervelt, U.S. Army Construction Engineering Research Laboratory

## SOURCE CODE

Available at: [d.rast source code](https://github.com/OSGeo/grass/tree/main/display/d.rast) ([history](https://github.com/OSGeo/grass/commits/main/display/d.rast))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
