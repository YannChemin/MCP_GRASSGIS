<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.rast.edit*** - Edits cell values in a raster map.

## KEYWORDS

[display](display.html), [editing](topic_editing.html), [raster](keywords.html#raster)

## SYNOPSIS

<div id="name">

**d.rast.edit**  

</div>

**d.rast.edit --help**  

<div id="synopsis">

**d.rast.edit** **input**=*name* **output**=*name* \[**aspect**=*name*\] \[**width**=*integer*\] \[**height**=*integer*\] \[**size**=*integer*\] \[**rows**=*integer*\] \[**cols**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**output**=*name* **\[required\]**  
Name for output raster map

**aspect**=*name*  
Name of input aspect raster map

**width**=*integer*  
Width of display canvas

Default: *640*

**height**=*integer*  
Height of display canvas

Default: *480*

**size**=*integer*  
Minimum size of each cell

Default: *12*

**rows**=*integer*  
Maximum number of rows to load

Default: *100*

**cols**=*integer*  
Maximum number of columns to load

Default: *100*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#overview-window" class="toc">Overview window</a>
  - <a href="#raster-cell-editing" class="toc">Raster cell editing</a>
  - <a href="#saving-the-edited-map" class="toc">Saving the edited map</a>
  - <a href="#map-pan-with-arrow-keys" class="toc">Map pan with arrow keys</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#geographic-region-concerns" class="toc">Geographic Region Concerns</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#todo" class="toc">TODO</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

The *d.rast.edit* program allows users to interactively edit cell category values in a raster map layer displayed to the graphics monitor using a mouse cursor.

### <span id="overview-window">Overview window</span>

An overview window shows the entire map with a red box showing the current editing region. The edit window shows the cells within the selected area. Click on a new spot on the overview window to move the editing area.

### <span id="raster-cell-editing">Raster cell editing</span>

Cell editing is done using the mouse cursor to indicate the cell(s) on the displayed raster map that are to be edited.

To change the value of a cell put the new value to use in the "New value" box at the bottom left of the edit window. A value of "\*" indicates a NULL value should be used.

**Important:** the new value in the "New value" box must be confirmed with ENTER, otherwise it is not yet active.

### <span id="saving-the-edited-map">Saving the edited map</span>

To save the edited map, the "File" menu contains the entry **Save**. To leave *d.rast.edit*, use **Exit** in the menu.

### <span id="map-pan-with-arrow-keys">Map pan with arrow keys</span>

The map can be shifted using the arrow keys on the keyboard.

## <span id="notes">NOTES</span>

There is no "undo" command nor way to exit edit mode without saving changes to the output map.

A raster mask in place will be respected both when reading the original raster map layer and when writing the new raster map layer, so any edits to the masked areas will be ignored.

### <span id="geographic-region-concerns">Geographic Region Concerns</span>

*d.rast.edit* reads the region definition for the raster map layer being edited from its internal cell header file. The new, edited copy of the raster layer will be created with the same resolution and region dimensions.

The primary bane of the *d.rast.edit* program involves large map layers with lots of rows and columns) and/or slow computers, since the program must read and write raster map layers row by row for the full size of the map layer as dictated by its region size and resolution. (The current region settings of north, south, east, and west will not limit the size of the edited copy of the map layer, since by use of the overview selection these values may change several times during the editing session).

## <span id="example">EXAMPLE</span>

Editing raster values in a LiDAR DEM, North Carolina sample data:

<div class="code">

    g.region raster=elev_lid792_1m -p

    # pan to area of interest and edit raster cells (I used "102" as value to modify cells
    # Use:  File > Save to save
    # then: File > Exit
    d.rast.edit input=elev_lid792_1m output=elev_lid792_1m_modified

    # comparison of raster statistics
    # original stats, note the min value
    r.univar -g elev_lid792_1m

    # modified map stats, note the min value
    r.univar -g elev_lid792_1m_modified

</div>

<div align="center" style="margin: 10px">

[<img src="d_rast_edit.png" data-border="0" width="600" height="281" alt="d.rast.edit example" />](d_rast_edit.png)  
*Figure: Editing of pixels in an elevation raster map using d.rast.edit*

</div>

## <span id="todo">TODO</span>

*d.rast.edit* should not create a new raster map layer if the user makes no cell edits while running the program and leaving it without saving.

It would be nice to incorporate a scrollable version of *[d.legend](d.legend.html)* (such that one could see a label legend for files with many categories on a standard size sub-frame). It would be even nicer to be able to select the category values from a graphical legend when editing cell values (thereby saving a trip to the text frame to type in the new value).

Perhaps method(s) for multiple or mass cell edits would be useful. This could be done by providing modes in which the user may:

1.  edit a block of cells to a given value by drawing a box;
2.  be able to choose a given value which is automatically used as the new value on each cell chosen until a different value is desired.

There is no user-interrupt handling. This could leave files in .tmp or (rarely) result in half-baked raster maps. The original file would survive unscathed by an interrupt at most any point in execution. Beware of exiting the program by means other than using *exit* on the *Main Menu*.

## <span id="see-also">SEE ALSO</span>

*[d.rast.arrow](d.rast.arrow.html), [d.rast.num](d.rast.num.html), [wxGUI.rdigit](wxGUI.rdigit.html)*

## <span id="authors">AUTHORS</span>

Tcl/Tk (2007) and wxPython versions (2008): Glynn Clements  
  
Replaces Xdriver version in C by Chris Rewerts, April 1991, Agricultural Engineering, Purdue University

## SOURCE CODE

Available at: [d.rast.edit source code](https://github.com/OSGeo/grass/tree/main/scripts/d.rast.edit) ([history](https://github.com/OSGeo/grass/commits/main/scripts/d.rast.edit))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
