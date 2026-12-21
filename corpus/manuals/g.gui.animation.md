<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.gui.animation*** - Tool for animating a series of raster and vector maps or a space time raster or vector dataset.

## KEYWORDS

[general](general.html), [GUI](topic_GUI.html), [display](keywords.html#display), [animation](keywords.html#animation)

## SYNOPSIS

<div id="name">

**g.gui.animation**  

</div>

**g.gui.animation --help**  

<div id="synopsis">

**g.gui.animation** \[**raster**=*name*\[,*name*,...\]\] \[**vector**=*name*\[,*name*,...\]\] \[**strds**=*name*\] \[**stvds**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**raster**=*name\[,*name*,...\]*  
Raster maps to animate

**vector**=*name\[,*name*,...\]*  
Vector maps to animate

Or data source(s) for direct OGR access

**strds**=*name*  
Space time raster dataset to animate

**stvds**=*name*  
Space time vector dataset to animate

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#note" class="toc">NOTE</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The **Animation Tool** is a *[wxGUI](wxGUI.html)* component for animating series of GRASS raster or vector maps or space time datasets (created by t.\* modules).

Animation Tool allows you to:

- display up to 4 synchronized animations
- each animation can consist of base map layer(s) and (multiple) series in arbitrary order (for example, raising water level with elevation)
- control the animation speed
- interactively change active frame using a slider
- visualize space time datasets with unequally spaced intervals
- animate 3d view (partially implemented, not supported on Windows)
- export animation as a series of images, animated GIF, AVI or SWF
- choose format of time labels in case of animating maps with absolute time
- choose background color
- set starting and ending region in order to change region during animation (alternatively you can set N-S/E-W values instead of the ending region; these are used for making the region smaller or larger for each step)

3D view animation enables to animate raster (as an elevation map or a color map) or vector map (points, lines). Internally, module *[m.nviz.image](m.nviz.image.html)* is used. To display 3D view animation follow these steps:

- open GRASS GUI, load maps and start 3D view
- set view, light and other parameters as you like
- save workspace file
- add new animation in Animation Tool, choose 3D view mode
- choose data (series of maps or space time dataset) used for animation
- set workspace file
- choose parameter (parameter of *[m.nviz.image](m.nviz.image.html)*) to animate (e.g. color_map)

  
<img src="wxGUI_animation_tool.jpg" data-border="1" alt="Animation Tool screenshot" />  
  

## <span id="note">NOTE</span>

The Animation Tool follows the computational region settings, so please be sure your computational region is set to the geographic extent of maps you are animating. You can change the computational region (using *[g.region](g.region.html)*) and then reload the maps to update the animation.

## <span id="examples">EXAMPLES</span>

<div class="code">

    g.gui.animation raster=rmap1,rmap2,rmap3

    g.gui.animation vector=vmap1,vmap2,vmap3

    g.gui.animation strds=precipitation_2000_2010

</div>

The loading of a series of maps into the Animation Tool can be simplified with *[g.list](g.list.html)* (back ticks syntax works for Linux and Mac only):

<div class="code">

    g.gui.animation raster=`g.list type=raster mapset=. separator=comma pattern="precip*"`

</div>

Using extended regular expressions, the list of a series of raster maps can be subset by e.g., numeric range (here: precipitation for the years 1997-2012):

<div class="code">

    g.gui.animation raster=`g.list -e type=raster mapset=. separator=comma pattern="precip_total.(199[7-9]|200[0-9]|201[0-2]).sum"`

</div>

## <span id="see-also">SEE ALSO</span>

*[wxGUI](wxGUI.html), [wxGUI components](wxGUI.components.html)*

*[g.gui.timeline](g.gui.timeline.html), [g.list](g.list.html), [m.nviz.image](m.nviz.image.html)*

See also related [wiki page](https://grasswiki.osgeo.org/wiki/WxGUI_Animation_Tool).

## <span id="author">AUTHOR</span>

Anna Kratochvilova, [Czech Technical University in Prague](https://www.cvut.cz), Czech Republic

## SOURCE CODE

Available at: [wxGUI Animation tool source code](https://github.com/OSGeo/grass/tree/main/gui/wxpython/animation) ([history](https://github.com/OSGeo/grass/commits/main/gui/wxpython/animation))

Latest change: Thursday Sep 03 22:11:51 2026 in commit: 985dd2421bb43d3805b709cd98cc06ee2ebae31a

------------------------------------------------------------------------

[Main index](index.html) \| [GUI index](topic_GUI.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
