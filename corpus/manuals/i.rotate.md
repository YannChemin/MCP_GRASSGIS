<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.rotate*** - Rotates the image around the centre of the computational window

## KEYWORDS

[imagery](imagery.html), [rotation](topic_rotation.html), [computation window centre](keywords.html#computation%20window%20centre)

## SYNOPSIS

<div id="name">

**i.rotate**  

</div>

**i.rotate --help**  

<div id="synopsis">

**i.rotate** **input**=*name* **output**=*name* **angle**=*degrees* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*name* **\[required\]**  
Name of input raster map

**output**=*name* **\[required\]**  
Name for output raster map

**angle**=*degrees* **\[required\]**  
Rotation angle

Default: *20.0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#todo" class="toc">TODO</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.rotate* rotates an input raster by a clockwise angle.

## <span id="notes">NOTES</span>

## <span id="todo">TODO</span>

Checking if all pixels in the output raster are populated; if not, apply an NN algorithm.

## <span id="see-also">SEE ALSO</span>

*[r.flip](r.flip.html)*

## AUTHOR

Yann Chemin, CGIAR, Sri Lanka

## SOURCE CODE

Available at: [i.rotate source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.rotate) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.rotate))

Latest change: Thursday Mar 05 14:47:35 2026 in commit: 4c42dd04e997b9d499eadc436b12d18c1083a461

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
