<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.target*** - Targets an imagery group to a GRASS location and mapset.

## KEYWORDS

[imagery](imagery.html), [map management](topic_map_management.html)

## SYNOPSIS

<div id="name">

**i.target**  

</div>

**i.target --help**  

<div id="synopsis">

**i.target** \[-**c**\] **group**=*name* \[**location**=*string*\] \[**mapset**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Set current location and mapset as target for imagery group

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
Name of input imagery group

**location**=*string*  
Name of imagery target location

**mapset**=*string*  
Name of target mapset

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.target* targets an [imagery group](i.group.html) to a GRASS data base project name and mapset. A project name and mapset are required for the *[i.rectify](i.rectify.html)* imagery module, into which to write the rectified map just prior to completion of the program; *i.target* enables the user to specify this project. *i.target* must be run before *[g.gui.gcp](g.gui.gcp.html)* and *[i.rectify](i.rectify.html)*.

## <span id="notes">NOTES</span>

The module's first option asks for the name of the [imagery group](i.group.html) that needs a target. The imagery group must be present in the user's current mapset. An [imagery group](i.group.html) may be targeted to any GRASS project.

If a group name is given without setting options, the currently targeted group will be displayed.

## <span id="see-also">SEE ALSO</span>

The GRASS 4 *[Image Processing manual](https://grass.osgeo.org/gdp/imagery/grass4_image_processing.pdf)*

*[g.gui.gcp](g.gui.gcp.html), [i.group](i.group.html), [i.rectify](i.rectify.html)*  
*[Manage Ground Control Points](wxGUI.gcp.html)*

## <span id="authors">AUTHORS</span>

Michael Shapiro, U.S. Army Construction Engineering Research Laboratory

Parser support: Bob Covill

## SOURCE CODE

Available at: [i.target source code](https://github.com/OSGeo/grass/tree/main/imagery/i.target) ([history](https://github.com/OSGeo/grass/commits/main/imagery/i.target))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
