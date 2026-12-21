<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.font*** - Selects the font in which text will be displayed on the user's graphics monitor.

## KEYWORDS

[display](display.html), [settings](topic_settings.html)

## SYNOPSIS

<div id="name">

**d.font**  

</div>

**d.font --help**  

<div id="synopsis">

**d.font** \[-**lv**\] \[**font**=*string*\] \[**path**=*name*\] \[**charset**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-l**  
List fonts

**-v**  
List fonts verbosely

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

**font**=*string*  
Choose new current font

Default: *romans*

**path**=*name*  
Path to Freetype-compatible font including file name

**charset**=*string*  
Character encoding

Default: *UTF-8*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*d.font* allows the user to select use of a specific text font for display of text on the graphics monitor. If the user does not specify a font when using other GRASS programs that display text, the font type *romans* is used by default.

The user can run this program either non-interactively or interactively. If the user specifies a font type name on the command line the program will run non-interactively. Alternately, the user can simply type **d.font** on the command line; in this case, the program will prompt the user for a display text font type.

**Parameter:**

**font=***name*  
Name of a font type, from among the font types italicized below.  
Default: *romans*  
Options: (italized)  
*cyrilc* Cyrillic  
*gothgbt* Gothic Great Britain triplex  
*gothgrt* Gothic German triplex  
*gothitt* Gothic Italian triplex  
*greekc* Greek complex  
*greekcs* Greek complex script  
*greekp* Greek plain  
*greeks* Greek simplex  
*italicc* Italian complex  
*italiccs* Italian complex small  
*italict* Italian triplex  
*romanc* Roman complex  
*romancs* Roman complex small  
*romand* Roman duplex  
*romanp* Roman plain  
*romans* Roman simplex  
*romant* Roman triplex  
*scriptc* Script complex  
*scripts* Script simplex

## <span id="notes">NOTES</span>

The font type *romans* is the fastest font type to display to the graphics monitor.

## <span id="see-also">SEE ALSO</span>

*[d.text](d.text.html)*  
*[d.title](d.title.html)*

## <span id="author">AUTHOR</span>

James Westervelt, U.S. Army Construction Engineering Research Laboratory

*d.font* uses the public domain version of the Hershey Fonts created by Dr. A.V. Hershey while working at the U.S. National Bureau of Standards.

## SOURCE CODE

Available at: [d.font source code](https://github.com/OSGeo/grass/tree/main/display/d.font) ([history](https://github.com/OSGeo/grass/commits/main/display/d.font))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
