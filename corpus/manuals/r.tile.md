<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.tile*** - Splits a raster map into tiles.

## KEYWORDS

[raster](raster.html), [tiling](topic_tiling.html)

## SYNOPSIS

<div id="name">

**r.tile**  

</div>

**r.tile --help**  

<div id="synopsis">

**r.tile** **input**=*name* **output**=*string* **width**=*integer* **height**=*integer* \[**overlap**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*name* **\[required\]**  
Name of input raster map

**output**=*string* **\[required\]**  
Output base name

**width**=*integer* **\[required\]**  
Width of tiles (columns)

**height**=*integer* **\[required\]**  
Height of tiles (rows)

**overlap**=*integer*  
Overlap of tiles

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.tile* retiles an existing raster map with user defined x and y tile size.

## <span id="notes">NOTES</span>

*r.tile* generates a separate raster for each tile. This is equivalent to running *g.region* along with *r.resample* in a double loop.

The module can be used to split a large raster map into smaller tiles, e.g. for further parallelized analysis on a cluster computing system.

The overlap is defined in rows/columns.

## <span id="example">EXAMPLE</span>

Retiling example for the North Carolina DEM:

<div class="code">

    g.region raster=elevation -p
    # rows:       1350
    # cols:       1500

    # generating 2 x 2 = 4 tiles (width=1500/2, height=rows/2)
    r.tile input=elevation output=elev_tile width=750 height=675

</div>

creates 4 tiles with the prefix *elev_tile* (named: elev_tile-000-000, elev_tile-000-001, elev_tile-001-000, ...).

## <span id="see-also">SEE ALSO</span>

*[g.region](g.region.html), [r3.retile](r3.retile.html)*

## <span id="author">AUTHOR</span>

Glynn Clements

## SOURCE CODE

Available at: [r.tile source code](https://github.com/OSGeo/grass/tree/main/raster/r.tile) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.tile))

Latest change: Thursday Sep 03 22:11:51 2026 in commit: 985dd2421bb43d3805b709cd98cc06ee2ebae31a

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
