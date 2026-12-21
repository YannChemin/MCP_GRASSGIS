<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.labels*** - Displays text labels (created with v.label) to the active frame on the graphics monitor.

## KEYWORDS

[display](display.html), [paint labels](topic_paint_labels.html)

## SYNOPSIS

<div id="name">

**d.labels**  

</div>

**d.labels --help**  

<div id="synopsis">

**d.labels** \[-**i**\] **labels**=*string* \[**minreg**=*float*\] \[**maxreg**=*float*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-i**  
Ignore rotation setting and draw horizontally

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

**labels**=*string* **\[required\]**  
Name of label file

**minreg**=*float*  
Minimum region size (diagonal) when labels are displayed

**maxreg**=*float*  
Maximum region size (diagonal) when labels are displayed

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*d.labels* displays a *paint* label file in the active display frame on the graphics monitor. Each label has components which determine the text, the location of the text on the image, its size, and the background for the text. This file can be generated with the *[v.label](v.label.html)* program or simply created by the user as an ASCII file (using a text editor) and placed in the appropriate directory under the user's current mapset and project (i.e. `$MAPSET/paint/labels/`).

## <span id="notes">NOTES</span>

Some of the information stored in the label file is unused by *d.labels*. This extra information is used by such programs as *[ps.map](ps.map.html)*.

This module was formerly known as *d.paint.labels*. The old version of *d.labels* from GRASS 5, which provided interactive placement and modification of paint labels, still needs to have its functionality merged into this module.

## <span id="see-also">SEE ALSO</span>

*[d.font](d.font.html)*  
*[d.text](d.text.html)*  
*[d.title](d.title.html)*  
*[ps.map](ps.map.html)*  
*[v.label](v.label.html)*  

## <span id="author">AUTHOR</span>

James Westervelt, U.S. Army Construction Engineering Research Laboratory

## SOURCE CODE

Available at: [d.labels source code](https://github.com/OSGeo/grass/tree/main/display/d.labels) ([history](https://github.com/OSGeo/grass/commits/main/display/d.labels))

Latest change: Monday Nov 23 17:24:40 2026 in commit: 3c111629dc9f840f8b2766fe0a6bd946d37cfed1

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
