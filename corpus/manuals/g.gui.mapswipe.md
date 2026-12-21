<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.gui.mapswipe*** - Interactively compares two maps by swiping a visibility bar.

## KEYWORDS

[general](general.html), [GUI](topic_GUI.html), [display](keywords.html#display)

## SYNOPSIS

<div id="name">

**g.gui.mapswipe**  

</div>

**g.gui.mapswipe --help**  

<div id="synopsis">

**g.gui.mapswipe** \[**first**=*name*\] \[**second**=*name*\] \[**mode**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**first**=*name*  
First (top/right) raster map

**second**=*name*  
Second (bottom/left) raster map

**mode**=*string*  
View mode

Options: *swipe, mirror*

Default: *swipe*

**swipe**: swiping the upper map layer to show the map layer below

**mirror**: synchronized maps side by side

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The **Map Swipe** is a *[wxGUI](wxGUI.html)* component which allows the user to interactively compare two raster maps of the same area by revealing different parts of the raster maps. It is useful e.g. for comparing raster maps from different time periods. Map Swipe can be launched from the menu `File -> Map Swipe`.

Map Swipe allows you to:

- switch orientation of the swipe line (horizontal or vertical)
- zooming, panning
- automatically load maps when opening Map Swipe with two selected raster maps in Layer Manager
- compare 2 raster maps or load different combinations of raster and vector maps and set transparency (advanced mode)
- save display to graphics file
- display text labels with map names
- choose between 'swipe' mode (default) and 'mirror' mode (synchronized maps displayed side by side)
- change the appearance of cursor in 'mirror' mode (available in Map Swipe settings)

  
<img src="mapswipe_tsunami.jpg" data-border="1" alt="Map swipe screenshot" />  
Pre and post disaster images of the tsunami in Japan in 2011. The upper MODIS image taken on February 26, 2011, shows the coastline under normal conditions while the lower MODIS image on March 13, 2011, shows a clear view of tsunami flooding along the coastline. Water, black and dark blue in these false-color images, still covers the ground as much as five kilometers (three miles) from the coast. Source: [Earth Observatory/NASA](https://earthobservatory.nasa.gov/images/49634/tsunami-flooding-near-sendai-japan)  

## <span id="see-also">SEE ALSO</span>

*[wxGUI](wxGUI.html), [wxGUI components](wxGUI.components.html)*

See also the user [wiki](https://grasswiki.osgeo.org/wiki/WxGUI_Map_Swipe) page.

## <span id="author">AUTHOR</span>

Anna Kratochvilova, [Czech Technical University in Prague](https://www.cvut.cz), Czech Republic

## SOURCE CODE

Available at: [wxGUI Map Swipe source code](https://github.com/OSGeo/grass/tree/main/gui/wxpython/mapswipe) ([history](https://github.com/OSGeo/grass/commits/main/gui/wxpython/mapswipe))

Latest change: Thursday Sep 03 22:11:51 2026 in commit: 985dd2421bb43d3805b709cd98cc06ee2ebae31a

------------------------------------------------------------------------

[Main index](index.html) \| [GUI index](topic_GUI.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
