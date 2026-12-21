<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.local.relief*** - Creates a local relief model from elevation map.

## KEYWORDS

[raster](raster.html), [elevation](topic_elevation.html), [terrain](keywords.html#terrain), [relief](keywords.html#relief), [LRM](keywords.html#LRM), [visualization](keywords.html#visualization)

## SYNOPSIS

<div id="name">

**r.local.relief**  

</div>

**r.local.relief --help**  

<div id="synopsis">

**r.local.relief** \[-**ivngf**\] **input**=*string* **output**=*string* \[**neighborhood_size**=*integer*\] \[**color_table**=*string*\] \[**shaded_output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-i**  
Save intermediate maps

**-v**  
Use bspline interpolation to construct the surface

Uses v.surf.bspline cubic interpolation instead of r.fillnulls cubic interpolation.

**-n**  
Invert colors in the color table

**-g**  
Logarithmic scaling of the color table

**-f**  
Do not perform histogram equalization on the color table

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

**input**=*string* **\[required\]**  
Name of the input elevation raster map

**output**=*string* **\[required\]**  
Name for output local relief map

**neighborhood_size**=*integer*  
Smoothing neighborhood size

Neighborhood size used when smoothing the elevation model

Options: *0-*

Default: *11*

**color_table**=*string*  
Color table for the local relief model raster map

If not provided, grey is used for output and differences is used for the shaded_output

Options: *grey, differences*

**shaded_output**=*name*  
Local relief combined with shaded relief

Local relief model combined with shaded relief of the original elevation

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#output" class="toc">OUTPUT</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.local.relief* generates a local relief model (LRM) from lidar-derived high-resolution DEMs. Local relief models enhance the visibility of small-scale surface features by removing large-scale landforms from the DEM.

Generating the LRM is accomplished in 7 steps (Hesse 2010:69):

1.  Creation of the DEM from the LIDAR data. Buildings, trees and other objects on the earth's surface should be removed.
2.  Apply a low pass filter to the DEM. The low pass filter approximates the large-scale landforms. The neighborhood size of the low pass filter determines the scale of features that will be visible in the LRM. A default neighborhood size of 11 is used.
3.  Subtract the low-pass filter result from the DEM to get the local relief.
4.  Extract the zero contour lines from the difference map.
5.  Extract the input DEM's elevation values along the zero contour lines.
6.  Create a purged DEM by interpolating the null values between the rasterized contours generated in the previous step. This layer represents the large-scale landforms that will be removed to expose the local relief in the final step.
7.  Subtract the purged DEM from the original DEM to get the local relief model.

The interpolation step is performed by the *[r.fillnulls](https://grass.osgeo.org/grass-stable/manuals/r.fillnulls.html)* module by default (using cubic interpolation). If this is not working on your data, you can use *-v* flag to use *[v.surf.bspline](https://grass.osgeo.org/grass-stable/manuals/v.surf.bspline.html)* cubic interpolation instead (this might be slower on some types of data).

## <span id="output">OUTPUT</span>

The final local relief model is named according to the *output* parameter. When the *-i* flag is specified, *r.local.relief* creates additional output files representing the intermediate steps in the LRM generation process. The names and number of the intermediate files vary depending on whether *[r.fillnulls](https://grass.osgeo.org/grass-stable/manuals/r.fillnulls.html)* (default) or *[v.surf.bspline](https://grass.osgeo.org/grass-stable/manuals/v.surf.bspline.html)* (specified by using the *-v* flag) is used for interpolation. The intermediate maps are composed of the user-specified *output* parameter and suffixes describing the intermediate map.

Without using the *-v* flag (*[r.fillnulls](https://grass.osgeo.org/grass-stable/manuals/r.fillnulls.html)* interpolation), intermediate maps have the following suffixes:

- `_smooth_elevation`: The result of running the low pass filter on the DEM.
- `_subtracted_smooth_elevation`: The result of subtracting the low pass filter map from the DEM.
- `_raster_contours_with_values`: The rasterized zero contours with the values from elevation map.
- `_purged_elevation`: The raster interpolated from the \_raster_contours_with_values map based that represents the large-scale landforms.

With using the *-v* flag (*[v.surf.bspline](https://grass.osgeo.org/grass-stable/manuals/v.surf.bspline.html)* interpolation), intermediate maps have the following suffixes:

- `_smooth_elevation`: The result of running the low pass filter on the DEM.
- `_subtracted_smooth_elevation`: The result of subtracting the low pass filter map from the DEM.
- `_vector_contours`: The zero contours extracted from the DEM.
- `_contour_points`: The points extractacted along the zero contour lines with the input DEM elevation values.
- `_purged_elevation`: The raster interpolated from the \_contour_points map that represents the large-scale landforms.

The module sets equalized gray scale color table for local relief model map and for the elevation difference (subtracted elevations). The color tables of other raster maps are set to the same color table as the input elevation map has.

## <span id="example">EXAMPLE</span>

Basic example using the default neighborhood size of 11:

<div class="code">

    r.local.relief input=elevation output=lrm11

</div>

Example with a custom neighborhood size of 25:

<div class="code">

    r.local.relief input=elevation output=lrm25 neighborhood_size=25

</div>

Example using the default neighborhood size of 11 and saving the intermediate maps:

<div class="code">

    r.local.relief -i input=elevation output=lrm11

</div>

Example using the default neighborhood size of 11 with bspline interpolation and saving the intermediate maps:

<div class="code">

    r.local.relief -i -v input=elevation output=lrm11

</div>

Example in NC sample location (area of Raleigh downtown):

<div class="code">

    # set the computational region to area of interest
    g.region n=228010 s=223380 w=637980 e=644920 res=10

    # compute local relief model
    r.local.relief input=elevation output=elevation_lrm

    # show the maps, e.g. using monitors
    d.mon wx0
    d.rast elevation
    d.rast elevation_lrm

    # try alternative red (negative values) and blue (positive values) color table
    # color table shows only the high values which hides small streets
    # for non-unix operating systems use file or interactive input in GUI
    # instead of rules=- and EOF syntax
    r.colors map=elevation_lrm@PERMANENT rules=- <<EOF
    100% 0:0:255
    0 255:255:255
    0% 255:0:0
    nv 255:255:255
    default 255:255:255
    EOF

</div>

![Local relief in NC location (gray scale)](r.local.relief.png) ![Local relief in NC location (red blue)](r.local.relief_redblue.png)

Figure: Local relief model of downtown Raleigh area created from elevation raster map in NC sample location with the default (gray scale) color table and custom red (negative values) and blue (positive values) color table

## <span id="see-also">SEE ALSO</span>

*[r.relief](https://grass.osgeo.org/grass-stable/manuals/r.relief.html), [r.shaded.pca](r.shaded.pca.html), [r.skyview](r.skyview.html)*

## <span id="references">REFERENCES</span>

- Hesse, Ralf (2010). LiDAR-derived Local Relief Models - a new tool for archaeological prospection. *Archaeological Prospection* 17:67-72.
- Bennett, Rebecca (2011). *Archaeological Remote Sensing: Visualization and Analysis of grass-dominated environments using laser scanning and digital spectra data.* Unpublished PhD Thesis. Electronic Document, <http://eprints.bournemouth.ac.uk/20459/1/Bennett%2C_Rebecca_PhD_Thesis_2011.pdf>, Accessed 25 February 2013. (provided bash script with *[v.surf.bspline](https://grass.osgeo.org/grass-stable/manuals/v.surf.bspline.html)*-based implementation)

## <span id="authors">AUTHORS</span>

Vaclav Petras, [NCSU OSGeoREL](http://gis.ncsu.edu/osgeorel/),  
Eric Goddard

## SOURCE CODE

Available at: [r.local.relief source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.local.relief) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.local.relief))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
