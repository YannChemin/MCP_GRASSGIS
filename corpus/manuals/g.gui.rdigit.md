<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.gui.rdigit*** - Interactive editing and digitizing of raster maps.

## KEYWORDS

[general](general.html), [GUI](topic_GUI.html), [raster](keywords.html#raster), [editing](keywords.html#editing), [digitizer](keywords.html#digitizer)

## SYNOPSIS

<div id="name">

**g.gui.rdigit**  

</div>

**g.gui.rdigit --help**  

<div id="synopsis">

**g.gui.rdigit** \[**create**=*name*\] \[**base**=*name*\] \[**type**=*string*\] \[**edit**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**create**=*name*  
Name of new raster map to create

Name for output raster map

**base**=*name*  
Name of base raster map

**type**=*string*  
Type of raster map to be created

Storage type for resultant raster map

Options: *CELL, FCELL, DCELL*

Default: *CELL*

**CELL**: Integer

**FCELL**: Single precision floating point

**DCELL**: Double precision floating point

**edit**=*name*  
Name of existing raster map to edit

Name of input raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#keywords" class="toc">KEYWORDS</a>
- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="keywords">KEYWORDS</span>

[display](display.html), [GUI](topic_GUI.html), [raster](keywords.html#raster), [editing](keywords.html#editing), [digitizer](keywords.html#digitizer)

## <span id="description">DESCRIPTION</span>

**Raster Digitizer** is a simple tool to quickly draw lines, areas, and circles and save these features in a raster map. It is accessible from the Map Display toolbar (from the combo box on the right).

*Raster Digitizer* currently allows you to:

- draw polygons, lines and points
- set category value of the feature you are drawing
- set feature width (width of currently digitized line or diameter of a digitized point in map units)
- create a new raster from scratch or from an already existing raster
- undo edits and save edits before leaving the digitizer

The typical workflow includes these steps:

1.  Set computational region as needed.
2.  Switch to Raster Digitizer and select a map to create. Select either a new raster or create a new raster from existing raster, also select raster type (CELL, FCELL, DCELL)
3.  Specify category value and width *before* drawing a feature
4.  Specify digitizing tool (area, line, point)
5.  Start digitizing and when you want to finish area or line, *use right click*
6.  Change color of temporary overlay depending on your needs
7.  Set different category and repeat
8.  At any point you can use *Undo* or *Save*
9.  If existing raster is used for the new raster, digitized areas will respect the color table, but you can always set different color table.

## <span id="notes">NOTES</span>

Raster Digitizer respects computational region including the currently set resolution.

## <span id="examples">EXAMPLES</span>

In the following figures we start with elev_lid792_1m raster map in North carolina sample dataset and digitize two buildings, one rectangular and one with circular footprint. Both buildings have the roof level at 130 m. We set the width when digitizing the point to 50 meters which results in the building having 50 m in diameter. When we are done with digitizing, we save the result and explore cast shadows of the buildings with [r.sun](r.sun.html) module:

<div class="code">

    g.region raster=elev_lid792_1m
    # now create elev_edited raster by digitizing and save
    r.slope.aspect elevation=elev_edited slope=elev_slope aspect=elev_aspect
    r.sun elevation=elev_edited aspect=elev_aspect slope=elev_slope beam_rad=beam day=172 time=6

</div>

<div align="center">

[<img src="wxGUI_rdigit_step1.png" width="400" height="310" alt="Raster digitizer example step 1" />](wxGUI_rdigit_step1.png) [<img src="wxGUI_rdigit_step2.png" width="400" height="310" alt="Raster digitizer example step 2" />](wxGUI_rdigit_step2.png) [<img src="wxGUI_rdigit_step3.png" width="400" height="310" alt="Raster digitizer example step 3" />](wxGUI_rdigit_step3.png) [<img src="wxGUI_rdigit_step4.png" width="400" height="310" alt="Raster digitizer example step 4" />](wxGUI_rdigit_step4.png) [<img src="wxGUI_rdigit_step5.png" width="400" height="310" alt="Raster digitizer example step 5" />](wxGUI_rdigit_step5.png)  
*Figure: Steps to digitize new buildings on elev_lid792_1m raster map.*

</div>

## <span id="see-also">SEE ALSO</span>

*[wxGUI](wxGUI.html), [wxGUI components](wxGUI.components.html), [r.in.poly](r.in.poly.html) (backend of digitizer), [g.gui.vdigit](g.gui.vdigit.html)*

## <span id="authors">AUTHORS</span>

Anna Petrasova, NCSU GeoForALL Laboratory  
Tomas Zigo (standalone module)

## SOURCE CODE

Available at: [wxGUI Raster Digitizer source code](https://github.com/OSGeo/grass/tree/main/gui/wxpython/rdigit) ([history](https://github.com/OSGeo/grass/commits/main/gui/wxpython/rdigit))

Latest change: Thursday Sep 03 22:11:51 2026 in commit: 985dd2421bb43d3805b709cd98cc06ee2ebae31a

------------------------------------------------------------------------

[Main index](index.html) \| [GUI index](topic_GUI.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
