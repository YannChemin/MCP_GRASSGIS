<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.region.grid*** - Plots a grid defined by the computational region or by a raster map.

## KEYWORDS

[display](display.html), [grid](topic_grid.html), [region](keywords.html#region), [raster](keywords.html#raster)

## SYNOPSIS

<div id="name">

**d.region.grid**  

</div>

**d.region.grid --help**  

<div id="synopsis">

**d.region.grid** \[-**r**\] \[**region**=*name*\] \[**raster**=*name*\] \[**color**=*name*\] \[**width**=*float*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Use the current computation region

This will not work in cases when region is handled in a special way such as GUI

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

**region**=*name*  
Use an existing saved region

**raster**=*name*  
Use a raster map

**color**=*name*  
Color

Grid color

Default: *gray*

**width**=*float*  
Grid line width

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#comparing-grids-of-two-rasters" class="toc">Comparing grids of two rasters</a>
  - <a href="#showing-the-current-computational-region-grid" class="toc">Showing the current computational region grid</a>
  - <a href="#using-an-existing-saved-region" class="toc">Using an existing saved region</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*d.region.grid* plots a grid defined by the computational region or by a raster map. The computational region can be the current computational region or a saved computational region.

## <span id="examples">EXAMPLES</span>

### <span id="comparing-grids-of-two-rasters">Comparing grids of two rasters</span>

To compare how grids (resolutions) of two rasters align, here a digital elevation model and a Landsat image, you can zoom to an area of interest and show grids of both rasters. First, zoom close enough that the raster cells become visible. Here a small saved region is used and a negative value for *grow* causes *g.region* to zoom-in even more:

<div class="code">

    g.region region=rural_1m grow=-250 -p

</div>

Start a monitor (skip this in the GUI):

<div class="code">

    d.mon start=cairo width=600 height=400 output=two_rasters.png

</div>

Optionally, show the digital elevation model and its shaded relief raster:

<div class="code">

    d.shade shade=elevation_shade color=elevation

</div>

Add grid for the elevation raster using a subtle color:

<div class="code">

    d.region.grid raster=elevation color="#9B520D"

</div>

Add grid for the Landsat raster using a high-contrast color:

<div class="code">

    d.region.grid raster=lsat7_2002_10 color=black

</div>

![](d_region_grid_two_rasters.png)

*Figure: Grids of two rasters which are not aligned*

If you are using *d.mon*, you can stop the monitor using:

<div class="code">

    d.mon stop=cairo

</div>

### <span id="showing-the-current-computational-region-grid">Showing the current computational region grid</span>

Let's say you want to render grid cells of a computational region you plan to resample a raster map into. First, set the computational region to the raster map, then start the monitor (here we use file-based rendering in the command line with the cairo driver), and finally, render the raster map:

<div class="code">

    g.region raster=elevation
    d.mon start=cairo width=600 height=400 output=new_region_grid.png
    d.rast map=elevation

</div>

Then change to the desired computational region, here the new region resolution is set to 1000 meters (map units) and fitted into the current region extent without modifying the 1000 meters value.

<div class="code">

    g.region res=1000 -a

</div>

Now, you are ready to plot the grid of the current computational region:

<div class="code">

    d.region.grid -r

</div>

![](d_region_grid_new_region_grid.png)

*Figure: Raster with resolution 10 meters and grid of a computational region with resolution 1000 meters*

Assuming you used *d.mon* to start rendering as in the code above, you can stop it using:

<div class="code">

    d.mon stop=cairo

</div>

### <span id="using-an-existing-saved-region">Using an existing saved region</span>

Displaying a saved computational region is extremely helpful in GUI, were you save the current region first:

<div class="code">

    g.region save=study_area

</div>

Then, you use *Add command layer* to add the following command:

<div class="code">

    d.region.grid region=study_area

</div>

## <span id="notes">NOTES</span>

- Use through the *Add command layer* option in the GUI.
- In the GUI, it is currently not possible to directly draw the current region.
- Generally, only the grid resolution is based on the selected region or raster, with extent of the grid being limited only by what is being displayed (this happens to be the current computational region when rendering directly to files in command line).

## <span id="see-also">SEE ALSO</span>

*[g.region](https://grass.osgeo.org/grass-stable/manuals/g.region.html), [d.grid](https://grass.osgeo.org/grass-stable/manuals/d.frame.html), [d.rast.num](https://grass.osgeo.org/grass-stable/manuals/d.rast.num.html), [d.mon](https://grass.osgeo.org/grass-stable/manuals/d.mon.html), [v.mkgrid](https://grass.osgeo.org/grass-stable/manuals/v.mkgrid.html)*

## <span id="author">AUTHOR</span>

Vaclav Petras, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)

## SOURCE CODE

Available at: [d.region.grid source code](https://github.com/OSGeo/grass-addons/tree/src/display/d.region.grid) ([history](https://github.com/OSGeo/grass-addons/commits/src/display/d.region.grid))

Latest change: Wednesday Jul 15 19:47:23 2026 in commit: 3c07bee474d5e3fedf83f5a0c7df871413dba06e

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
