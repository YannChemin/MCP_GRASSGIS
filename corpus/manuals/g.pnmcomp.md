<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.pnmcomp*** - Overlays multiple PPM image files.

## KEYWORDS

[general](general.html), [display](topic_display.html)

## SYNOPSIS

<div id="name">

**g.pnmcomp**  

</div>

**g.pnmcomp --help**  

<div id="synopsis">

**g.pnmcomp** **input**=*name*\[,*name*,...\] \[**mask**=*name*\[,*name*,...\]\] \[**opacity**=*float*\[,*float*,...\]\] **output**=*name* \[**output_mask**=*name*\] **width**=*integer* **height**=*integer* \[**bgcolor**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*name\[,*name*,...\]* **\[required\]**  
Name of input file(s)

**mask**=*name\[,*name*,...\]*  
Name of input mask file(s)

**opacity**=*float\[,*float*,...\]*  
Layer opacities

**output**=*name* **\[required\]**  
Name for output file

**output_mask**=*name*  
Name for output mask file

**width**=*integer* **\[required\]**  
Image width

**height**=*integer* **\[required\]**  
Image height

**bgcolor**=*name*  
Background color

Either a standard color name or R:G:B triplet

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*g.pnmcomp* isn't meant for end users. It's an internal tool for use by *[wxGUI](wxGUI.html)*.

In essence, *g.pnmcomp* generates a PPM image by overlaying a series of PPM/PGM pairs (PPM = RGB image, PGM = alpha channel).

## <span id="notes">NOTES</span>

The intention is that *d.\** modules will emit PPM/PGM pairs (by way of the PNG-driver code being integrated into Display Library). The GUI will manage a set of layers; each layer consists of the data necessary to generate a PPM/PGM pair. Whenever the layer "stack" changes (by adding, removing, hiding, showing or re-ordering layers), the GUI will render any layers for which it doesn't already have the PPM/PGM pair, then re-run *g.pnmcomp* to generate the final image (just redoing the composition is a lot faster than redrawing everything).

A C/C++ GUI would either have *g.pnmcomp's* functionality (image composition) built-in, or would use the system's graphics API to perform composition (for translucent layers, you would need OpenGL or the Render extension, or something else which supports translucent rendering).

Tk doesn't support transparent (masked) true-colour images (it does support transparent GIFs, but that's limited to 256 colours), and an image composition routine in Tcl would be unacceptably slow, hence the existence of *g.pnmcomp*.

## <span id="see-also">SEE ALSO</span>

*[g.cairocomp](g.cairocomp.html)*

## <span id="author">AUTHOR</span>

Glynn Clements

## SOURCE CODE

Available at: [g.pnmcomp source code](https://github.com/OSGeo/grass/tree/main/general/g.pnmcomp) ([history](https://github.com/OSGeo/grass/commits/main/general/g.pnmcomp))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
