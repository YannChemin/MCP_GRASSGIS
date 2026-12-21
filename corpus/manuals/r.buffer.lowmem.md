<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.buffer.lowmem*** - Creates a raster map showing buffer zones surrounding cells that contain non-NULL category values.  
This is the low-memory alternative to the classic r.buffer module.

## KEYWORDS

[raster](raster.html), [buffer](topic_buffer.html)

## SYNOPSIS

<div id="name">

**r.buffer.lowmem**  

</div>

**r.buffer.lowmem --help**  

<div id="synopsis">

**r.buffer.lowmem** \[-**z**\] **input**=*name* **output**=*name* **distances**=*float*\[,*float*,...\] \[**units**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-z**  
Ignore zero (0) data cells instead of NULL cells

**--overwrite**  
Allow output files to overwrite existing files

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

**output**=*name* **\[required\]**  
Name for output raster map

**distances**=*float\[,*float*,...\]* **\[required\]**  
Distance zone(s)

**units**=*string*  
Units of distance

Options: *meters, kilometers, feet, miles, nautmiles*

Default: *meters*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.buffer.lowmem* creates a new raster map showing buffer (a.k.a. "distance" or "proximity") zones around all cells that contain non-NULL category values in an existing raster map. The distances of buffer zones from cells with non-zero category values are user-chosen.

This is the low-memory alternative to the classic *[r.buffer](r.buffer.html)* module. It is much slower than the classic version, but will run on massive raster maps without using a lot of RAM. If your raster map is larger than 32000x32000 cells on a system with 1 GB of RAM, or larger than 90000x90000 cells on a system with 8 GB of RAM, consider using this module.

For more info see manual of *[r.buffer](r.buffer.html)*.

## <span id="example">EXAMPLE</span>

In the following example, the buffer zones would be (in the default units of meters): 0-100, 101-200, 201-300, 301-400 and 401-500.

<div class="code">

    r.buffer.lowmem input=roads output=roads.buf distances=100,200,300,400,500

</div>

Result:

<div class="code">

    r.category input=roads.buf

          1       distances calculated from these locations
          2       0-100 meters
          3       100-200 meters
          4       200-300 meters
          5       300-400 meters
          6       400-500 meters

</div>

## <span id="see-also">SEE ALSO</span>

*[g.region](g.region.html), [r.buffer](r.buffer.html), [r.cost](r.cost.html), [r.grow.distance](r.grow.distance.html), [r.mapcalc](r.mapcalc.html), [r.reclass](r.reclass.html), [v.buffer](v.buffer.html)*

## <span id="authors">AUTHORS</span>

Michael Shapiro, U.S. Army Construction Engineering Research Laboratory  
James Westervelt, U.S. Army Construction Engineering Research Laboratory  
Low-memory Python version by Glynn Clements

## SOURCE CODE

Available at: [r.buffer.lowmem source code](https://github.com/OSGeo/grass/tree/main/scripts/r.buffer.lowmem) ([history](https://github.com/OSGeo/grass/commits/main/scripts/r.buffer.lowmem))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
