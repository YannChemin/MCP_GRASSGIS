<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.background*** - Fills the graphics display frame with user defined color.

## KEYWORDS

[display](display.html), [graphics](topic_graphics.html), [background](keywords.html#background), [fill](keywords.html#fill), [erase](keywords.html#erase)

## SYNOPSIS

<div id="name">

**d.background**  

</div>

**d.background --help**  

<div id="synopsis">

**d.background** **color**=*name* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**color**=*name* **\[required\]**  
Background color

Either a standard color name or R:G:B triplet

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*d.background* will fill the image (or generally display monitor) with a single color specified by the **color** option.

## <span id="notes">NOTES</span>

*d.background* is a frontend to *d.erase* and shares its limitations. Namely, it does not work with the wx monitors such as `d.mon wx0`.

## <span id="examples">EXAMPLES</span>

In this example, the *streets_wake* map from the North Carolina sample dataset is displayed with custom background color (specified using HTML hex color code) using *cairo* display monitor (creates file called *map.png*):

<div class="code">

    g.region vector=streets_wake
    d.mon cairo
    d.background color=#ADEFD1
    d.vect map=streets_wake color=#00203F legend_label="Streets"
    d.legend.vect -b at=70,30 title="Wake County"

</div>

![Street network with legend and background color](d_background.png)

Figure: Wake County street network with custom background color (North Carolina sample dataset)

## <span id="see-also">SEE ALSO</span>

*[d.erase](d.erase.html)*

## <span id="author">AUTHOR</span>

Vaclav Petras, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)

## SOURCE CODE

Available at: [d.background source code](https://github.com/OSGeo/grass/tree/main/scripts/d.background) ([history](https://github.com/OSGeo/grass/commits/main/scripts/d.background))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
