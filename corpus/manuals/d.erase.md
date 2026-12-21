<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.erase*** - Erases the contents of the active graphics display frame with user defined color.

## KEYWORDS

[display](display.html), [graphics](topic_graphics.html), [monitors](keywords.html#monitors)

## SYNOPSIS

<div id="name">

**d.erase**  

</div>

**d.erase --help**  

<div id="synopsis">

**d.erase** \[-**f**\] \[**bgcolor**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-f**  
Remove all frames and erase the screen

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

**bgcolor**=*name*  
Background color

Either a standard color name or R:G:B triplet

Default: *white*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*d.erase* erases the contents of the active graphics frame, and replaces it with the color black (by default) or by whatever color is specified by the user.

## <span id="see-also">SEE ALSO</span>

*[d.mon](d.mon.html), [d.redraw](d.redraw.html), [d.rast](d.rast.html), [d.vect](d.vect.html)*

## <span id="author">AUTHOR</span>

James Westervelt, U.S. Army Construction Engineering Research Laboratory

## SOURCE CODE

Available at: [d.erase source code](https://github.com/OSGeo/grass/tree/main/display/d.erase) ([history](https://github.com/OSGeo/grass/commits/main/display/d.erase))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
