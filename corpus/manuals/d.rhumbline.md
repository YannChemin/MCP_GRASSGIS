<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.rhumbline*** - Displays the rhumbline joining two longitude/latitude coordinates.

## KEYWORDS

[display](display.html), [distance](topic_distance.html), [rhumbline](keywords.html#rhumbline)

## SYNOPSIS

<div id="name">

**d.rhumbline**  

</div>

**d.rhumbline --help**  

<div id="synopsis">

**d.rhumbline** **coordinates**=*lon1,lat1,lon2,lat2* \[**line_color**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

A rhumbline (loxodrome) is a line following a constant angle of the compass (i.e., a line of constant direction). It crosses all meridians at the same angle, i.e. a path of constant bearing. *d.rhumbline* displays the rhumbline joining any two user-specified points in the active frame on the user's graphics monitor. The named coordinate locations must fall within the boundaries of the user's current geographic region.

The user has to specify the starting and ending longitude/latitude coordinates of the rhumbline and (optionally) the color in which the rhumbline will be displayed; in this case, the program will run non-interactively.

## <span id="example">EXAMPLE</span>

A geodesic line if shown over the political map of the world (demolocation dataset):

<div class="code">

    g.region vector=country_boundaries -p
    d.mon wx0
    d.vect country_boundaries type=area
    d.rhumbline coordinates=55:58W,33:18S,26:43E,60:37N \
      line_color=yellow
    # show additionally 10 degree grid
    d.grid 10

</div>

<img src="d_rhumbline.png" data-border="1" />  
*Rhumbline (loxodrome)*

## <span id="notes">NOTES</span>

This program works only with longitude/latitude coordinate system.

## <span id="see-also">SEE ALSO</span>

*[d.geodesic](d.geodesic.html), [d.grid](d.grid.html), [m.measure](m.measure.html)*

## <span id="author">AUTHOR</span>

Michael Shapiro, U.S. Army Construction Engineering Research Laboratory

## SOURCE CODE

Available at: [d.rhumbline source code](https://github.com/OSGeo/grass/tree/main/display/d.rhumbline) ([history](https://github.com/OSGeo/grass/commits/main/display/d.rhumbline))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
