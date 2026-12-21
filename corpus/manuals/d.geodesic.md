<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.geodesic*** - Displays a geodesic line, tracing the shortest distance between two geographic points along a great circle, in a longitude/latitude data set.

## KEYWORDS

[display](display.html), [distance](topic_distance.html), [great circle](keywords.html#great%20circle), [shortest path](keywords.html#shortest%20path)

## SYNOPSIS

<div id="name">

**d.geodesic**  

</div>

**d.geodesic --help**  

<div id="synopsis">

**d.geodesic** **coordinates**=*lon1,lat1,lon2,lat2* \[**line_color**=*name*\] \[**text_color**=*name*\] \[**units**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**coordinates**=*lon1,lat1,lon2,lat2* **\[required\]**  
Starting and ending coordinates

**line_color**=*name*  
Line color

Either a standard color name or R:G:B triplet

Default: *black*

**text_color**=*name*  
Text color

Either a standard color name or R:G:B triplet

**units**=*string*  
Units

Units

Options: *meters, kilometers, feet, miles*

Default: *meters*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#options" class="toc">OPTIONS</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*d.geodesic* displays a geodesic line in the active frame on the user's graphics monitor. This is also known as the great circle line and traces the shortest distance between two user-specified points on the curved surface of a longitude/latitude data set. The two coordinate locations named must fall within the boundaries of the user's current geographic region.

## <span id="options">OPTIONS</span>

By default black line color and red text color will be used.

By indicating the starting and ending coordinates of the geodesic, the line and its length (by default in meters) are displayed to the graphical output. If the text color is set to *none*, the great circle distance is not displayed.

## <span id="example">EXAMPLE</span>

A geodesic line if shown over the political map of the world (demolocation dataset):

<div class="code">

    g.region vector=country_boundaries -p
    d.mon wx0
    d.vect country_boundaries type=area
    # show additionally a 20 degree grid
    d.grid 20

    d.geodesic coordinates=55:58W,33:18S,26:43E,60:37N \
      line_color=yellow text_color=red units=kilometers

</div>

<img src="d_geodesic.png" data-border="1" alt="Geodesic line (great circle line)" />  
*Geodesic line (great circle line)*

## <span id="notes">NOTES</span>

This program works only with longitude/latitude coordinate system.

## <span id="see-also">SEE ALSO</span>

*[d.rhumbline](d.rhumbline.html), [d.grid](d.grid.html), [m.measure](m.measure.html)*

## <span id="author">AUTHOR</span>

Michael Shapiro, U.S. Army Construction Engineering Research Laboratory

## SOURCE CODE

Available at: [d.geodesic source code](https://github.com/OSGeo/grass/tree/main/display/d.geodesic) ([history](https://github.com/OSGeo/grass/commits/main/display/d.geodesic))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
