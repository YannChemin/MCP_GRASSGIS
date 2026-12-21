<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.ortho.elev*** - Select or modify the target elevation model.

## KEYWORDS

[imagery](imagery.html), [orthorectify](topic_orthorectify.html)

## SYNOPSIS

<div id="name">

**i.ortho.elev**  

</div>

**i.ortho.elev --help**  

<div id="synopsis">

**i.ortho.elev** \[-**p**\] **group**=*name* \[**project**=*name*\] \[**mapset**=*name*\] \[**elevation**=*name*\] \[**math_expression**=*string*\] \[**units**=*string*\] \[**null_value**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-p**  
Print currently selected elevation map and exit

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

**group**=*name* **\[required\]**  
Name of imagery group for ortho-rectification

**project**=*name*  
Project (location) name

Name of the target project (location)

**mapset**=*name*  
Name of mapset (default: current search path)

Name of the target mapset

**elevation**=*name*  
Name of elevation map to use for ortho-rectification

**math_expression**=*string*  
Math expression to convert to real elevation

**units**=*string*  
Unit of the elevation map

Options: *miles, feet, meters, kilometers, acres, hectares*

**null_value**=*string*  
No data value

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.ortho.elev* is used to select or modify the target elevation model for orthorectification of imagery. This elevation model is essential for both the computation of photo-to-target parameters and for the actual orthorectification of imagery group files. The elevation model selected should cover the entire area of the image group to be orthorectified. Optionally, scaled elevation data can be converted to real elevation values specifying a mathematical expression.

## <span id="see-also">SEE ALSO</span>

*[i.ortho.photo](i.ortho.photo.html)  
[i.ortho.camera](i.ortho.camera.html)  
[g.gui.photo2image](g.gui.photo2image.html)  
[g.gui.image2target](g.gui.image2target.html)  
[i.ortho.init](i.ortho.init.html)  
[i.rectify](i.rectify.html)*

## <span id="authors">AUTHORS</span>

Mike Baba, DBA Systems, Inc.  
Bugfixes and enhancements for GRASS GIS 7 by Markus Metz

## SOURCE CODE

Available at: [i.ortho.elev source code](https://github.com/OSGeo/grass/tree/main/imagery/i.ortho.photo/i.ortho.elev) ([history](https://github.com/OSGeo/grass/commits/main/imagery/i.ortho.photo/i.ortho.elev))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
