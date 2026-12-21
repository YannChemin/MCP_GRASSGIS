<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.where*** - Identifies the geographic coordinates associated with point locations given in display coordinates.

## KEYWORDS

[display](display.html), [sampling](topic_sampling.html), [position](keywords.html#position), [querying](keywords.html#querying)

## SYNOPSIS

<div id="name">

**d.where**  

</div>

**d.where --help**  

<div id="synopsis">

**d.where** \[-**dlwf**\] \[**at**=*x,y*\[,*x,y*,...\]\] \[**input**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-d**  
Output lat/long in decimal degree

**-l**  
Output lat/long referenced to current ellipsoid

**-w**  
Output lat/long referenced to WGS84 ellipsoid using datum transformation parameters defined in current location (if available)

**-f**  
Output frame coordinates of current display monitor (percentage)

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

**at**=*x,y\[,*x,y*,...\]*  
Display coordinates to convert

**input**=*name*  
File from which to read coordinates ("-" to read from stdin)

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

*d.where* is an *interactive* program that allows the user, using the pointing device (mouse), to identify the geographic coordinates associated with point locations within the current geographic region in the active display frame on the graphics monitor.

Each mouse click will output the easting and northing of the point currently located beneath the mouse pointer. A mouse-button menu is presented so the user knows which mouse buttons to use. The output is always printed to the terminal screen; if the output is redirected into a file, it will be written to the file as well.

Mouse buttons:

<div class="code">

         Left:   where am i
         Middle: draw to/from here
         Right:  quit this

</div>

The left mouse button prints the coordinates at the selected point, the middle mouse button allows you to query two points (they are connected by a line for convenience). Use the right mouse button to exit the module.

## <span id="notes">NOTES</span>

This program uses the current geographic region setting and active frame. It is not necessary, although useful, to have displayed a map in the current frame before running *d.where*. The **-d** flag allows the user to optionally output latitude/longitude coordinates pair(s) in decimal degree rather than DD:MM:SS format. The **-w** flag is only valid if a datum is defined for the current project's coordinate reference system. If the **-f** flag is given the x,y frame coordinates of the active display monitor will be returned (as a percentage, 0,0 is bottom left).

## <span id="example">EXAMPLE</span>

Query position in map (North Carolina sample dataset):

<div class="code">

    d.rast elevation
    d.where

</div>

## <span id="see-also">SEE ALSO</span>

*[d.what.rast](d.what.rast.html), [d.what.vect](d.what.vect.html), [g.region](g.region.html), [v.what.rast](v.what.rast.html), [v.what.vect](v.what.vect.html)*

## <span id="authors">AUTHORS</span>

James Westervelt,  
Michael Shapiro,  
U.S. Army Construction Engineering Research Laboratory

## SOURCE CODE

Available at: [d.where source code](https://github.com/OSGeo/grass/tree/main/display/d.where) ([history](https://github.com/OSGeo/grass/commits/main/display/d.where))

Latest change: Wednesday Sep 30 02:07:26 2026 in commit: 373ece55af0ada334a5d16ef0ec116b0c288641f

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
