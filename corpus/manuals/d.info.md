<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.info*** - Displays information about the active display monitor.  
Display monitors are maintained by d.mon.

## KEYWORDS

[display](display.html), [graphics](topic_graphics.html), [monitors](keywords.html#monitors)

## SYNOPSIS

<div id="name">

**d.info**  

</div>

**d.info --help**  

<div id="synopsis">

**d.info** \[-**rdfebg**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Display screen rectangle (left, right, top, bottom)

**-d**  
Display screen dimensions (width, height)

**-f**  
Display active frame rectangle

**-e**  
Display frame dimensions (width, height)

**-b**  
Display screen rectangle of current region

**-g**  
Display geographic coordinates and resolution of entire frame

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

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*d.info* displays information about the active display monitor. Display monitors are maintained by *[d.mon](d.mon.html)*.

## <span id="examples">EXAMPLES</span>

<div class="code">

    d.mon start=cairo

    d.info -r
    rectangle: 0.000000 640.000000 0.000000 480.000000

</div>

## <span id="notes">NOTES</span>

Units are screen pixels (except for **-g** flag where map units are used).  
Where two numbers are given the format is: width, height.  
Where four numbers are given the format is: left, right, top, bottom.

Note: GRASS display pixel coordinates are measured from the top left.

## <span id="see-also">SEE ALSO</span>

*[d.mon](d.mon.html), [d.vect](d.vect.html), [d.rast](d.rast.html)*

## <span id="author">AUTHOR</span>

Glynn Clements

## SOURCE CODE

Available at: [d.info source code](https://github.com/OSGeo/grass/tree/main/display/d.info) ([history](https://github.com/OSGeo/grass/commits/main/display/d.info))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
