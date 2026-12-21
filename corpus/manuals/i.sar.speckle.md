<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.sar.speckle*** - Remove speckle from SAR image

## KEYWORDS

[imagery](imagery.html), [speckle](topic_speckle.html), [sar](keywords.html#sar), [radar](keywords.html#radar)

## SYNOPSIS

<div id="name">

**i.sar.speckle**  

</div>

**i.sar.speckle --help**  

<div id="synopsis">

**i.sar.speckle** **input**=*name* **output**=*name* **method**=*string* **size**=*integer* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of input image

**output**=*name* **\[required\]**  
Name of output image

**method**=*string* **\[required\]**  
Method for speckle removal

Options: *lee*

Default: *lee*

**size**=*integer* **\[required\]**  
Size of neighborhood

Default: *11*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

A simple procedure to reduce speckle noise in SAR images.

So far, the only algorithm implemented is the Lee filter. So, the *method* parameter is set to *lee* by default.

The *size* parameter is the one used in [r.neighbors](https://grass.osgeo.org/grass-stable/manuals/r.neighbors.html) and is used to calculate local mean and local square mean. It must be odd.

## <span id="references">REFERENCES</span>

Lee, J. S. (1986). Speckle suppression and analysis for synthetic aperture radar images. Optical engineering, 25(5), 255636.

## <span id="see-also">SEE ALSO</span>

[r.neighbors](https://grass.osgeo.org/grass-stable/manuals/r.neighbors.html)

## <span id="author">AUTHOR</span>

Margherita Di Leo

## SOURCE CODE

Available at: [i.sar.speckle source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.sar.speckle) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.sar.speckle))

Latest change: Thursday Mar 05 14:47:35 2026 in commit: 4c42dd04e997b9d499eadc436b12d18c1083a461

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
