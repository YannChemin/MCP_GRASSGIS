<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.destripe*** - Destripes regularly, about vertical, striped image using Fourier.

## KEYWORDS

[imagery](imagery.html), [destripe](topic_destripe.html), [Fourier](keywords.html#Fourier)

## SYNOPSIS

<div id="name">

**i.destripe**  

</div>

**i.destripe --help**  

<div id="synopsis">

**i.destripe** **input**=*name* **harmonic**=*integer* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**harmonic**=*integer* **\[required\]**  
Number of harmonics to use (less is smoother output)

Default: *8*

**output**=*name* **\[required\]**  
Name for output raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#todo" class="toc">TODO</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.destripe* Destripes in a row-based Fourier smoothing way. Requires a near vertical striping. Input:

- Number of harmonics to use for reconstruction (less is smoother output).

## <span id="notes">NOTES</span>

## <span id="todo">TODO</span>

## <span id="see-also">SEE ALSO</span>

*[i.rotate](i.rotate.html)*

## <span id="references">REFERENCES</span>

## <span id="author">AUTHOR</span>

Yann Chemin, International Water Management Institute, Sri Lanka.

## SOURCE CODE

Available at: [i.destripe source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.destripe) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.destripe))

Latest change: Thursday Mar 05 14:47:35 2026 in commit: 4c42dd04e997b9d499eadc436b12d18c1083a461

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
