<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.profile*** - Plots profile of a transect.

## KEYWORDS

[display](display.html), [profile](topic_profile.html), [raster](keywords.html#raster), [plot](keywords.html#plot)

## SYNOPSIS

<div id="name">

**d.profile**  

</div>

**d.profile --help**  

<div id="synopsis">

**d.profile** \[-**r**\] **map**=*name* **coordinates**=*east,north*\[,*east,north*,...\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Use map's range recorded range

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

**map**=*name* **\[required\]**  
Raster map to be profiled

**coordinates**=*east,north\[,*east,north*,...\]* **\[required\]**  
Profile coordinate pairs

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*d.profile* displays the profile for a specified transect.

## <span id="see-also">SEE ALSO</span>

*[d.where](d.where.html), [r.profile](r.profile.html), [r.transect](r.transect.html), [wxGUI profile tool](wxGUI.html)*

## <span id="author">AUTHOR</span>

Glynn Clements This program has been completely re-written for 7.0. It bears no relation to the interactive d.profile module in previous versions.

## SOURCE CODE

Available at: [d.profile source code](https://github.com/OSGeo/grass/tree/main/display/d.profile) ([history](https://github.com/OSGeo/grass/commits/main/display/d.profile))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
