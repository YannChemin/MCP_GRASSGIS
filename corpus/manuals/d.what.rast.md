<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.what.rast*** - Allows the user to interactively query raster map layers at user-selected locations.

## KEYWORDS

[display](display.html), [vector](topic_vector.html)

## SYNOPSIS

<div id="name">

**d.what.rast**  

</div>

**d.what.rast --help**  

<div id="synopsis">

**d.what.rast** **map**=*name*\[,*name*,...\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**map**=*name\[,*name*,...\]* **\[required\]**  
Name of input raster map(s)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*d.what.rast* outputs the category value(s) associated with user-specified location(s) in user-specified raster map layer(s). The active monitor can be selected with *d.mon*.

## <span id="see-also">SEE ALSO</span>

*[d.what.vect](d.what.vect.html), [d.redraw](d.redraw.html), [d.erase](d.erase.html), [d.rast](d.rast.html), [d.vect](d.vect.html), [d.mon](d.mon.html)*

## <span id="author">AUTHOR</span>

Anna Petrasova, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)

## SOURCE CODE

Available at: [d.what.rast source code](https://github.com/OSGeo/grass/tree/main/scripts/d.what.rast) ([history](https://github.com/OSGeo/grass/commits/main/scripts/d.what.rast))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
