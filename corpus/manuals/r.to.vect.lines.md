<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.to.vect.lines*** - Convert raster rows to vector lines.

## KEYWORDS

[raster](raster.html), [conversion](topic_conversion.html), [wiggles](keywords.html#wiggles)

## SYNOPSIS

<div id="name">

**r.to.vect.lines**  

</div>

**r.to.vect.lines --help**  

<div id="synopsis">

**r.to.vect.lines** \[-**v**\] **input**=*name* **output**=*name* \[**skip**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-v**  
Sample vertically (default is to sample horizontally)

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
Name for output vector map

**skip**=*integer*  
Sample every Nth grid row

Options: *1-100000*

Default: *10*

</div>

<div class="toc">

#### Table of contents

- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="notes">NOTES</span>

Extracts rows from a raster map as 3D vector lines.

Reads a raster map, writes to a vector map.

Doesn't check if output map already exists. (fixme)

The category given to the line refers to the row number. (starting with category 0!)

Nulls within a row are skipped, so holes will be filled by a straight line. (fixme) Nulls at the ends of lines are not included in the output line.

Nulls are not handled very well and may sneak through as very negative numbers. (fixme)

## <span id="example">EXAMPLE</span>

Display a wiggle plot in NVIZ:  
(Spearfish dataset)

<div class="code">

    g.region raster=elevation.dem
    r.to.vect.lines.py in=elevation.dem out=wiggle_lines
    eval `v.info -g wiggle_lines`
    r.mapcalc "floor = $bottom"
    nviz elev=floor vector=wiggle_lines

    # alternative
    m.nviz.image elevation_map=floor vline=wiggle_lines resolution_fine=1 \
      zexag=20 out=wiggle.png perspective=5

</div>

![r.to.vect.lines example](r_to_vect_lines_example.png)

## <span id="see-also">SEE ALSO</span>

*[r.to.vect](https://grass.osgeo.org/grass-stable/manuals/r.to.vect.html), [v.in.lines](https://grass.osgeo.org/grass-stable/manuals/v.in.lines.html)*

## <span id="author">AUTHOR</span>

Hamish Bowman  
*Dept. of Geology  
University of Otago  
Dunedin, New Zealand*

## SOURCE CODE

Available at: [r.to.vect.lines source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.to.vect.lines) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.to.vect.lines))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
