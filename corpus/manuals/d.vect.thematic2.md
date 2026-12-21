<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.vect.thematic2*** - Displays thematic map created from vector features and numeric attributes.

## KEYWORDS

[display](display.html), [cartography](topic_cartography.html), [vector](keywords.html#vector), [thematic](keywords.html#thematic), [legend](keywords.html#legend)

## SYNOPSIS

<div id="name">

**d.vect.thematic2**  

</div>

**d.vect.thematic2 --help**  

<div id="synopsis">

**d.vect.thematic2** \[-**glfsm**\] **map**=*name* \[**layer**=*string*\] **column**=*name* \[**type**=*string*\[,*string*,...\]\] \[**where**=*sql_query*\] **themetype**=*string* **themecalc**=*string* \[**breakpoints**=*string*\] \[**icon**=*string*\] \[**size**=*float*\] \[**maxsize**=*float*\] \[**nint**=*integer*\] **colorscheme**=*string* \[**point_color**=*string*\] \[**line_color**=*string*\] \[**start_color**=*string*\] \[**end_color**=*string*\] \[**monitor**=*string*\] \[**psmap**=*string*\] \[**group**=*name*\] \[**rgb_column**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-g**  
Save thematic map commands to group file for GIS Manager

**-l**  
Create graphic legend in x11 display monitor

**-f**  
Only draw fills (no outlines) for areas and points

**-s**  
Output legend for GIS Manager (for scripting use only)

**-m**  
Use math notation brackets in legend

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
Name of vector map

Or data source for direct OGR access

**layer**=*string*  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**column**=*name* **\[required\]**  
Name of attribute column to use for thematic display (must be numeric)

**type**=*string\[,*string*,...\]*  
Input feature type

Options: *point, line, boundary, centroid, area*

Default: *point,line,area*

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

**themetype**=*string* **\[required\]**  
Type of thematic display

Options: *graduated_colors, graduated_points, graduated_lines*

Default: *graduated_colors*

**themecalc**=*string* **\[required\]**  
Thematic divisions of data for display

Options: *interval, std_deviation, quartiles, custom_breaks*

Default: *interval*

**breakpoints**=*string*  
Break points for custom breaks option

Separate values by spaces (0 10 20 30 ...)

**icon**=*string*  
Vector point icon for point data

Options: *basic/box, basic/circle, basic/cross2, basic/diamond, basic/star, basic/cross1, basic/x*

Default: *basic/circle*

**size**=*float*  
Icon size for point data

Minimum icon size/line width for graduated points/lines)

Default: *5*

**maxsize**=*float*  
Maximum icon size/line width for graduated points and lines

Default: *20*

**nint**=*integer*  
Number of classes for interval theme (integer)

Default: *4*

**colorscheme**=*string* **\[required\]**  
Color scheme for graduated color mapping

Select 'single_color' for graduated point/line display

Options: *blue-red, red-blue, green-red, red-green, blue-green, green-blue, cyan-yellow, yellow-cyan, custom_gradient, single_color*

Default: *blue-red*

**point_color**=*string*  
Color for graduated points map

GRASS named color or R:G:B triplet. Set color scheme to single color

Default: *255:0:0*

**line_color**=*string*  
Color for graduated lines or point/area outlines

GRASS named color or R:G:B triplet. Set color scheme to single color.

Default: *0:0:0*

**start_color**=*string*  
Beginning color for custom color gradient

Must be expressed as R:G:B triplet

Default: *255:0:0*

**end_color**=*string*  
Ending color for custom color gradient

Must be expressed as R:G:B triplet

Default: *0:0:255*

**monitor**=*string*  
Select WXGUI display monitor for legend

Options: *wx0, wx1, wx2, wx3, wx4, wx5, wx6, none*

Default: *wx1*

**psmap**=*string*  
Root for the name of psmap instruction files to be in current directory

If not set, no psmap instruction files will be created)

**group**=*name*  
Name of group file where thematic map commands will be saved

**rgb_column**=*name*  
Name of color column to populate RGB values

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*d.vect.thematic2* creates thematic maps from vector features of all types and numeric attributes stored in the attribute table connected to a vector map.

Thematic maps can be displayed by either a *graduated color scheme* (for all vector types), as *graduated icon sizes* (for point and centroid types), or *graduated line widths* (for lines and boundaries with associated attributes), see **themetype** option for details. The user selects the vector **map** to be mapped and attribute **column** from which to derive mapping intervals, and (optionally) the **layer** for attribute data.

In thematic maps, the color or point size changes for each range of attribute values. Value ranges for thematic mapping can be set at *regular intervals*, *standard deviation* units on either side of the *mean*, *quartiles*, or delimited by *user-defined breakpoints*, see **themecalc** option. User-defined breakpoints (**themecalc=custom_breaks**) can be entered via **breakpoints** option.

## <span id="notes">NOTES</span>

There is option **colorscheme** to define the color scheme (graduated colors) and range of point sizes (graduated points) for thematic maps.

Optionally, a simple text legend is printed when **-l** flag is given. A graphic legend can be drawn in the selected display monitor.

Thematic colors can be uploaded by **rgb_column** option to a specified attribute column (which is created automatically if doesn't exist in the table) for later display via *[d.vect](https://grass.osgeo.org/grass-stable/manuals/d.vect.html)* and **rgb_column** option.

When the **psmap** option is set to 'name', two psmap instruction files are created (in the current directory if no path is given), one for the map ('name.psmap') and one for the legend ('name_legend.psmap'). The map file also contains 'label' commands which allow to create a legend directly in the map by adding a 'vlegend' command. See the *[ps.map](ps.map)* manual page for more details.

The algorithm currently uses the *[v.univar](https://grass.osgeo.org/grass-stable/manuals/v.univar.html)* to calculate basic descriptive statistics needed for thematic mapping (minimum, maximum, mean, standard deviation, and quartiles).

## <span id="examples">EXAMPLES</span>

Earthquake points with color gradient:

<div class="code">

    d.vect.thematic2 -l recent_earthquakes column=magnitude type=point

</div>

Earthquake points with different sizes:

<div class="code">

    d.vect.thematic2 -l recent_earthquakes column=magnitude type=point \
                    themetype=graduated_points maxsize=15

</div>

![](d_vect_thematic_equake.png)  
Example for earthquake map rendering ([script code](https://github.com/OSGeo/grass-promo/tree/master/tutorials/batch_processing/earthquakes))

North Carolina: differences between 'elevation' (10m) and 'elev_state_500m':

<div class="code">

    # random sampling of elevation points:
    g.region raster=elevation -p
    v.random random npoints=200
    v.db.addtable random column="el10 double precision"
    # transfer elevations to attribute table of random points map:
    v.what.rast random rast=elevation column=el10
    v.db.select random

    # comparative sampling of second map, incl. differences:
    v.sample input=random column=el10 raster=elev_state_500m output=elev_sample
    v.db.select elev_sample

    # univariate statistics:
    v.univar -e elev_sample column=diff type=point

    # thematic map:
    d.mon wx0
    d.vect.thematic2 -l elev_sample column=diff type=point

</div>

North Carolina sample dataset example:

<div class="code">

    g.region vector=nc_state
    d.vect.thematic2 -l precip_30ynormals column=annual type=point

</div>

## <span id="see-also">SEE ALSO</span>

*[d.vect](https://grass.osgeo.org/grass-stable/manuals/d.vect.html), [d.vect.chart](https://grass.osgeo.org/grass-stable/manuals/d.vect.chart.html), [v.univar](https://grass.osgeo.org/grass-stable/manuals/v.univar.html)*

## <span id="authors">AUTHORS</span>

Michael Barton, Arizona State University

Various updates by:  
Daniel Cavelo Aros,  
Martin Landa,  
Jachym Cepicky

## SOURCE CODE

Available at: [d.vect.thematic2 source code](https://github.com/OSGeo/grass-addons/tree/src/display/d.vect.thematic2) ([history](https://github.com/OSGeo/grass-addons/commits/src/display/d.vect.thematic2))

Latest change: Saturday Feb 28 09:16:42 2026 in commit: 911fb31e84a75ec9192a43f6e7118295636f5bdc

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
