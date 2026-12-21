<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.soils.texture*** - Define soil texture from sand and clay grid.

## KEYWORDS

[raster](raster.html), [soil](topic_soil.html), [texture](keywords.html#texture)

## SYNOPSIS

<div id="name">

**r.soils.texture**  

</div>

**r.soils.texture --help**  

<div id="synopsis">

**r.soils.texture** **sand**=*name* **clay**=*name* **scheme**=*name* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**sand**=*name* **\[required\]**  
Name of input sand map \[0-100\]

**clay**=*name* **\[required\]**  
Name of input clay map \[0-100\]

**scheme**=*name* **\[required\]**  
Text file with texture scheme

**output**=*name* **\[required\]**  
Name for output raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.soils.texture* define soils texture from sand and clay distribution grid and a texture scheme definition.  
Sand and clay grid are simple grid theme; scheme file is text ASCII file with \*.dat extention like USDA.dat, FAO.dat and nternational.dat supplied with source code module in scheme directory. You can download \*.dat files from the [GRASS GIS addons repository](https://github.com/OSGeo/grass-addons/tree/grass8/src/raster/r.soils.texture/scheme)

## <span id="see-also">SEE ALSO </span>

*[GRASS 8 Programmer's Manual](https://grass.osgeo.org/programming8/)*

## <span id="references">REFERENCES</span>

Bourke P., 1987 Determining if a point lies on the interior of a polygon. Downloaded printed

Neteler M. and H. Mitasova 2004 Open Source GIS: A GRASS GIS Approach - Kluwer Academic Publisher/Springer, Boston, -Second edition ISBN: 1-4020-8064-6

Sanesi G., 2000 - Elementi di pedologia - Edagricole, Bologna

Texture AutoLookup (TAL) ver 4.2, 2002

Van Rossum G. - 2005 - Manuale di riferimento di python - Ed. Italiana, Fred L. Drake, Jr., editor

WATTON J. D., 1997 - Comparing C, Fortran, Lisp, java, python, perl, scheme (guile), and tcl using a floating point numerical test - point inside polygon. Applied mathematics and computer technology center alcoa technical center. Distribution documents.

## <span id="author">AUTHOR</span>

Gianluca Massei (g_massa@libero.it)

## SOURCE CODE

Available at: [r.soils.texture source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.soils.texture) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.soils.texture))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
