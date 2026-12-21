<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.flip*** - Flips an image.  
Flips an image.

## KEYWORDS

[imagery](imagery.html), [flip](topic_flip.html)

## SYNOPSIS

<div id="name">

**r.flip**  

</div>

**r.flip --help**  

<div id="synopsis">

**r.flip** \[-**wb**\] **input**=*name* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-w**  
East-West flip

**-b**  
Both N-S and E-W flip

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

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.flip*Flips an image North-South. Initial need was for TRMM images.

## <span id="notes">NOTES</span>

Added flags for East-West flip (w) and both N-S and E-W (b).

## <span id="see-also">SEE ALSO</span>

*[i.atcorr](https://grass.osgeo.org/grass-stable/manuals/i.atcorr.html)*

## <span id="author">AUTHOR</span>

Yann Chemin, International Water Management Institute, Sri Lanka

## SOURCE CODE

Available at: [r.flip source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.flip) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.flip))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
