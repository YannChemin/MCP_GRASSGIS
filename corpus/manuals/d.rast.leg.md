<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.rast.leg*** - Displays a raster map and its legend on a graphics window

## KEYWORDS

[display](display.html), [cartography](topic_cartography.html), [legend](keywords.html#legend)

## SYNOPSIS

<div id="name">

**d.rast.leg**  

</div>

**d.rast.leg --help**  

<div id="synopsis">

**d.rast.leg** \[-**fns**\] **map**=*name* \[**lines**=*integer*\] \[**raster**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-f**  
Flip legend

**-n**  
Omit entries with missing label

**-s**  
Draw smooth gradient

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
Name of raster map to display

**lines**=*integer*  
Number of lines to appear in the legend

**raster**=*name*  
Name of input raster map to generate legend from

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

*d.rast.leg* shows a raster map along with its legend. It first clears the entire screen, then divides it into a main (left) and a minor (right) frames, and displays a raster map in the main frame and the map legend in the minor frame. The main frame remains active when the program finishes.

## <span id="notes">NOTES</span>

The legend may be flipped with the **-f** flag.

If the **lines** parameter is not given then the legend frame will display as many lines as number of categories in the map, otherwise, it will display the first **lines** minus 1 categories with the rest being truncated.

The user may adjust the **lines** parameter or the size of graphics window to get an appropriate result.

The user may specify a second raster map with the **raster** parameter from which the legend is generated. This is useful to visualize (time) series of raster maps with a common static legend instead of the default dynamic legend.

To remove all frames when clearing the display, use `d.erase -f`.

## <span id="example">EXAMPLE</span>

In this example, the polar diagram of the 'aspect' angle map in the North Carolina sample dataset is generated:

<div class="code">

    g.region raster=landclass96 -p
    d.rast.leg landclass96

</div>

## <span id="see-also">SEE ALSO</span>

*[d.legend](d.legend.html), [d.erase](d.erase.html), [d.rast](d.rast.html)*

## <span id="authors">AUTHORS</span>

Jianping Xu, Scott Madry, Rutgers University  
Markus Neteler

## SOURCE CODE

Available at: [d.rast.leg source code](https://github.com/OSGeo/grass/tree/main/scripts/d.rast.leg) ([history](https://github.com/OSGeo/grass/commits/main/scripts/d.rast.leg))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
