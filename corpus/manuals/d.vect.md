<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.vect*** - Displays user-specified vector map in the active graphics frame.

## KEYWORDS

[display](display.html), [graphics](topic_graphics.html), [vector](keywords.html#vector), [level1](keywords.html#level1)

## SYNOPSIS

<div id="name">

**d.vect**  

</div>

**d.vect --help**  

<div id="synopsis">

**d.vect** \[-**cirs**\] **map**=*name* \[**layer**=*string*\] **display**=*string*\[,*string*,...\] \[**type**=*string*\[,*string*,...\]\] \[**cats**=*range*\] \[**where**=*sql_query*\] \[**color**=*name*\] \[**fill_color**=*name*\] \[**rgb_column**=*name*\] \[**zcolor**=*style*\] \[**width**=*integer*\] \[**width_column**=*name*\] \[**width_scale**=*float*\] \[**icon**=*string*\] \[**size**=*float*\] \[**size_column**=*name*\] \[**rotation_column**=*name*\] \[**icon_area**=*string*\] \[**icon_line**=*string*\] \[**legend_label**=*string*\] \[**label_layer**=*string*\] \[**attribute_column**=*name*\] \[**label_color**=*name*\] \[**label_bgcolor**=*name*\] \[**label_bcolor**=*name*\] \[**label_size**=*integer*\] \[**font**=*string*\] \[**encoding**=*string*\] \[**xref**=*string*\] \[**yref**=*string*\] \[**minreg**=*float*\] \[**maxreg**=*float*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Random colors according to category number (or layer number if 'layer=-1' is given)

**-i**  
Use values from 'cats' option as feature id

**-r**  
Use square root of the value of size_column

This makes circle areas proportionate to the size_column values instead of circle radius

**-s**  
Do not show this layer in vector legend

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
Layer number or name ('-1' for all layers)

A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name.

Default: *1*

**display**=*string\[,*string*,...\]* **\[required\]**  
Display

Options: *shape, cat, topo, vert, dir, zcoor*

Default: *shape*

**shape**: Display geometry of features

**cat**: Display category numbers of features

**topo**: Display topology information (nodes, edges)

**vert**: Display vertices of features

**dir**: Display direction of linear features

**zcoor**: Display z-coordinate of features (only for 3D vector maps)

**type**=*string\[,*string*,...\]*  
Input feature type

Options: *point, line, boundary, centroid, area, face*

Default: *point,line,area,face*

**cats**=*range*  
Category values

Example: 1,3,7-9,13

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

**color**=*name*  
Feature color

Either a standard color name, R:G:B triplet, or "none"

Default: *0:29:57*

**fill_color**=*name*  
Area fill color

Either a standard color name, R:G:B triplet, or "none"

Default: *0:103:204*

**rgb_column**=*name*  
Colorize features according to color definition column

Color definition in R:G:B form

**zcolor**=*style*  
Colorize point or area features according to z-coordinate

Options: *aspect, aspectcolr, bcyr, bgyr, blues, byg, byr, celsius, corine, curvature, differences, elevation, etopo2, evi, fahrenheit, forest_cover, gdd, grass, greens, grey, grey.eq, grey.log, grey1.0, grey255, gyr, haxby, inferno, kelvin, magma, ndvi, ndwi, nlcd, oranges, plasma, population, population_dens, precipitation, precipitation_daily, precipitation_monthly, rainbow, ramp, random, reds, roygbiv, rstcurv, ryb, ryg, sepia, slope, soilmoisture, srtm, srtm_percent, srtm_plus, terrain, viridis, water, wave*

**<img src="colortables/aspect.png" style="max-width: 80;" height="12" alt="aspect" /> aspect**: aspect oriented grey colors \[range: map values\]

**<img src="colortables/aspectcolr.png" style="max-width: 80;" height="12" alt="aspectcolr" /> aspectcolr**: aspect oriented rainbow colors \[range: 0 to 360\]

**<img src="colortables/bcyr.png" style="max-width: 80;" height="12" alt="bcyr" /> bcyr**: blue through cyan through yellow to red \[range: map values\]

**<img src="colortables/bgyr.png" style="max-width: 80;" height="12" alt="bgyr" /> bgyr**: blue through green through yellow to red \[range: map values\]

**<img src="colortables/blues.png" style="max-width: 80;" height="12" alt="blues" /> blues**: white to blue \[range: map values\]

**<img src="colortables/byg.png" style="max-width: 80;" height="12" alt="byg" /> byg**: blue through yellow to green \[range: map values\]

**<img src="colortables/byr.png" style="max-width: 80;" height="12" alt="byr" /> byr**: blue through yellow to red \[range: map values\]

**<img src="colortables/celsius.png" style="max-width: 80;" height="12" alt="celsius" /> celsius**: blue to red for degree Celsius temperature \[range: -80 to 80\]

**<img src="colortables/corine.png" style="max-width: 80;" height="12" alt="corine" /> corine**: EU Corine land cover colors \[range: 111 to 995\]

**<img src="colortables/curvature.png" style="max-width: 80;" height="12" alt="curvature" /> curvature**: for terrain curvatures (from v.surf.rst and r.slope.aspect) \[range: map values\]

**<img src="colortables/differences.png" style="max-width: 80;" height="12" alt="differences" /> differences**: differences oriented colors \[range: map values\]

**<img src="colortables/elevation.png" style="max-width: 80;" height="12" alt="elevation" /> elevation**: maps relative ranges of raster values to elevation color ramp \[range: map values\]

**<img src="colortables/etopo2.png" style="max-width: 80;" height="12" alt="etopo2" /> etopo2**: colors for ETOPO2 worldwide bathymetry/topography \[range: -11000 to 8850\]

**<img src="colortables/evi.png" style="max-width: 80;" height="12" alt="evi" /> evi**: enhanced vegetative index colors \[range: -1 to 1\]

**<img src="colortables/fahrenheit.png" style="max-width: 80;" height="12" alt="fahrenheit" /> fahrenheit**: blue to red for Fahrenheit temperature \[range: -112 to 176\]

**<img src="colortables/forest_cover.png" style="max-width: 80;" height="12" alt="forest_cover" /> forest_cover**: percentage of forest cover \[range: 0 to 100\]

**<img src="colortables/gdd.png" style="max-width: 80;" height="12" alt="gdd" /> gdd**: accumulated growing degree days \[range: 0 to 6000\]

**<img src="colortables/grass.png" style="max-width: 80;" height="12" alt="grass" /> grass**: GRASS green (perceptually uniform) \[range: map values\]

**<img src="colortables/greens.png" style="max-width: 80;" height="12" alt="greens" /> greens**: white to green \[range: map values\]

**<img src="colortables/grey.png" style="max-width: 80;" height="12" alt="grey" /> grey**: grey scale \[range: map values\]

**<img src="colortables/grey.eq.png" style="max-width: 80;" height="12" alt="grey.eq" /> grey.eq**: histogram-equalized grey scale \[range: map values\]

**<img src="colortables/grey.log.png" style="max-width: 80;" height="12" alt="grey.log" /> grey.log**: histogram logarithmic transformed grey scale \[range: map values\]

**<img src="colortables/grey1.0.png" style="max-width: 80;" height="12" alt="grey1.0" /> grey1.0**: grey scale for raster values between 0.0-1.0 \[range: 0 to 1\]

**<img src="colortables/grey255.png" style="max-width: 80;" height="12" alt="grey255" /> grey255**: grey scale for raster values between 0-255 \[range: 0 to 255\]

**<img src="colortables/gyr.png" style="max-width: 80;" height="12" alt="gyr" /> gyr**: green through yellow to red \[range: map values\]

**<img src="colortables/haxby.png" style="max-width: 80;" height="12" alt="haxby" /> haxby**: relative colors for bathymetry or topography \[range: map values\]

**<img src="colortables/inferno.png" style="max-width: 80;" height="12" alt="inferno" /> inferno**: perceptually uniform sequential color table inferno \[range: map values\]

**<img src="colortables/kelvin.png" style="max-width: 80;" height="12" alt="kelvin" /> kelvin**: blue to red for temperature in Kelvin scale \[range: 193.15 to 353.15\]

**<img src="colortables/magma.png" style="max-width: 80;" height="12" alt="magma" /> magma**: perceptually uniform sequential color table magma \[range: map values\]

**<img src="colortables/ndvi.png" style="max-width: 80;" height="12" alt="ndvi" /> ndvi**: Normalized Difference Vegetation Index colors \[range: -1 to 1\]

**<img src="colortables/ndwi.png" style="max-width: 80;" height="12" alt="ndwi" /> ndwi**: Normalized Difference Water Index colors \[range: -200 to 200\]

**<img src="colortables/nlcd.png" style="max-width: 80;" height="12" alt="nlcd" /> nlcd**: US National Land Cover Dataset colors \[range: 0 to 95\]

**<img src="colortables/oranges.png" style="max-width: 80;" height="12" alt="oranges" /> oranges**: white to orange \[range: map values\]

**<img src="colortables/plasma.png" style="max-width: 80;" height="12" alt="plasma" /> plasma**: perceptually uniform sequential color table plasma \[range: map values\]

**<img src="colortables/population.png" style="max-width: 80;" height="12" alt="population" /> population**: color table covering human population classification breaks \[range: 0 to 2e+09\]

**<img src="colortables/population_dens.png" style="max-width: 80;" height="12" alt="population_dens" /> population_dens**: color table covering human population density classification breaks \[range: 0 to 1e+09\]

**<img src="colortables/precipitation.png" style="max-width: 80;" height="12" alt="precipitation" /> precipitation**: precipitation color table (0..2000mm) \[range: 0 to 7000\]

**<img src="colortables/precipitation_daily.png" style="max-width: 80;" height="12" alt="precipitation_daily" /> precipitation_daily**: precipitation color table (0..1000mm) \[range: 0 to 10000\]

**<img src="colortables/precipitation_monthly.png" style="max-width: 80;" height="12" alt="precipitation_monthly" /> precipitation_monthly**: precipitation color table (0..1000mm) \[range: 0 to 1000\]

**<img src="colortables/rainbow.png" style="max-width: 80;" height="12" alt="rainbow" /> rainbow**: rainbow color table \[range: map values\]

**<img src="colortables/ramp.png" style="max-width: 80;" height="12" alt="ramp" /> ramp**: color ramp \[range: map values\]

**<img src="colortables/random.png" style="max-width: 80;" height="12" alt="random" /> random**: random color table \[range: map values\]

**<img src="colortables/reds.png" style="max-width: 80;" height="12" alt="reds" /> reds**: white to red \[range: map values\]

**<img src="colortables/roygbiv.png" style="max-width: 80;" height="12" alt="roygbiv" /> roygbiv**: \[range: map values\]

**<img src="colortables/rstcurv.png" style="max-width: 80;" height="12" alt="rstcurv" /> rstcurv**: terrain curvature (from r.resamp.rst) \[range: map values\]

**<img src="colortables/ryb.png" style="max-width: 80;" height="12" alt="ryb" /> ryb**: red through yellow to blue \[range: map values\]

**<img src="colortables/ryg.png" style="max-width: 80;" height="12" alt="ryg" /> ryg**: red through yellow to green \[range: map values\]

**<img src="colortables/sepia.png" style="max-width: 80;" height="12" alt="sepia" /> sepia**: yellowish-brown through to white \[range: map values\]

**<img src="colortables/slope.png" style="max-width: 80;" height="12" alt="slope" /> slope**: r.slope.aspect-type slope colors for raster values 0-90 \[range: 0 to 90\]

**<img src="colortables/soilmoisture.png" style="max-width: 80;" height="12" alt="soilmoisture" /> soilmoisture**: soilmoisture color table (0.0-1.0) \[range: 0 to 1\]

**<img src="colortables/srtm.png" style="max-width: 80;" height="12" alt="srtm" /> srtm**: color palette for Shuttle Radar Topography Mission elevation \[range: -11000 to 8850\]

**<img src="colortables/srtm_percent.png" style="max-width: 80;" height="12" alt="srtm_percent" /> srtm_percent**: color palette for Shuttle Radar Topography Mission using relative elevation \[range: map values\]

**<img src="colortables/srtm_plus.png" style="max-width: 80;" height="12" alt="srtm_plus" /> srtm_plus**: color palette for Shuttle Radar Topography Mission elevation (with seafloor colors) \[range: -11000 to 8850\]

**<img src="colortables/terrain.png" style="max-width: 80;" height="12" alt="terrain" /> terrain**: global elevation color table covering -11000 to +8850m \[range: -11000 to 8850\]

**<img src="colortables/viridis.png" style="max-width: 80;" height="12" alt="viridis" /> viridis**: perceptually uniform sequential color table viridis \[range: map values\]

**<img src="colortables/water.png" style="max-width: 80;" height="12" alt="water" /> water**: water depth \[range: map values\]

**<img src="colortables/wave.png" style="max-width: 80;" height="12" alt="wave" /> wave**: color wave \[range: map values\]

**width**=*integer*  
Line width

Default: *0*

**width_column**=*name*  
Name of numeric column containing line width

These values will be scaled by width_scale

**width_scale**=*float*  
Scale factor for width_column

Default: *1*

**icon**=*string*  
Point and centroid symbol

Options: *basic/arrow, basic/arrow1, basic/arrow2, basic/arrow3, basic/box, basic/circle, basic/cross1, basic/cross2, basic/cross3, basic/diamond, basic/hexagon, basic/marker, basic/octagon, basic/pin, basic/pin_dot, basic/point, basic/pushpin, basic/star, basic/triangle, basic/x, demo/muchomurka, demo/smrk, extra/4pt_star, extra/adcp, extra/airport, extra/alpha_flag, extra/bridge, extra/dim_arrow, extra/dive_flag, extra/fiducial, extra/fish, extra/half-box, extra/half-circle, extra/offbox_ne, extra/offbox_nw, extra/offbox_se, extra/offbox_sw, extra/pentagon, extra/ping, extra/ring, extra/simple_zia, extra/target, geology/circle_cross, geology/half-arrow_left, geology/half-arrow_right, geology/strike_box, geology/strike_circle, geology/strike_cleavage, geology/strike_half-bowtie, geology/strike_line, geology/strike_parallel, geology/strike_triangle, legend/area, legend/area_curved, legend/line, legend/line_crooked, n_arrows/basic_compass, n_arrows/fancy_compass, n_arrows/n_arrow1a, n_arrows/n_arrow1b, n_arrows/n_arrow2, n_arrows/n_arrow3, n_arrows/n_arrow4, n_arrows/n_arrow5, n_arrows/n_arrow6, n_arrows/n_arrow7a, n_arrows/n_arrow7b, n_arrows/n_arrow8a, n_arrows/n_arrow8b, n_arrows/n_arrow9*

Default: *basic/x*

**size**=*float*  
Symbol size

When used with the size_column option this becomes the scale factor

Default: *5*

**size_column**=*name*  
Name of numeric column containing symbol size

**rotation_column**=*name*  
Name of numeric column containing symbol rotation angle

Measured in degrees CCW from east

**icon_area**=*string*  
Area/boundary symbol for legend

Options: *basic/arrow, basic/arrow1, basic/arrow2, basic/arrow3, basic/box, basic/circle, basic/cross1, basic/cross2, basic/cross3, basic/diamond, basic/hexagon, basic/marker, basic/octagon, basic/pin, basic/pin_dot, basic/point, basic/pushpin, basic/star, basic/triangle, basic/x, demo/muchomurka, demo/smrk, extra/4pt_star, extra/adcp, extra/airport, extra/alpha_flag, extra/bridge, extra/dim_arrow, extra/dive_flag, extra/fiducial, extra/fish, extra/half-box, extra/half-circle, extra/offbox_ne, extra/offbox_nw, extra/offbox_se, extra/offbox_sw, extra/pentagon, extra/ping, extra/ring, extra/simple_zia, extra/target, geology/circle_cross, geology/half-arrow_left, geology/half-arrow_right, geology/strike_box, geology/strike_circle, geology/strike_cleavage, geology/strike_half-bowtie, geology/strike_line, geology/strike_parallel, geology/strike_triangle, legend/area, legend/area_curved, legend/line, legend/line_crooked, n_arrows/basic_compass, n_arrows/fancy_compass, n_arrows/n_arrow1a, n_arrows/n_arrow1b, n_arrows/n_arrow2, n_arrows/n_arrow3, n_arrows/n_arrow4, n_arrows/n_arrow5, n_arrows/n_arrow6, n_arrows/n_arrow7a, n_arrows/n_arrow7b, n_arrows/n_arrow8a, n_arrows/n_arrow8b, n_arrows/n_arrow9*

Default: *legend/area*

**icon_line**=*string*  
Line symbol for legend

Options: *basic/arrow, basic/arrow1, basic/arrow2, basic/arrow3, basic/box, basic/circle, basic/cross1, basic/cross2, basic/cross3, basic/diamond, basic/hexagon, basic/marker, basic/octagon, basic/pin, basic/pin_dot, basic/point, basic/pushpin, basic/star, basic/triangle, basic/x, demo/muchomurka, demo/smrk, extra/4pt_star, extra/adcp, extra/airport, extra/alpha_flag, extra/bridge, extra/dim_arrow, extra/dive_flag, extra/fiducial, extra/fish, extra/half-box, extra/half-circle, extra/offbox_ne, extra/offbox_nw, extra/offbox_se, extra/offbox_sw, extra/pentagon, extra/ping, extra/ring, extra/simple_zia, extra/target, geology/circle_cross, geology/half-arrow_left, geology/half-arrow_right, geology/strike_box, geology/strike_circle, geology/strike_cleavage, geology/strike_half-bowtie, geology/strike_line, geology/strike_parallel, geology/strike_triangle, legend/area, legend/area_curved, legend/line, legend/line_crooked, n_arrows/basic_compass, n_arrows/fancy_compass, n_arrows/n_arrow1a, n_arrows/n_arrow1b, n_arrows/n_arrow2, n_arrows/n_arrow3, n_arrows/n_arrow4, n_arrows/n_arrow5, n_arrows/n_arrow6, n_arrows/n_arrow7a, n_arrows/n_arrow7b, n_arrows/n_arrow8a, n_arrows/n_arrow8b, n_arrows/n_arrow9*

Default: *legend/line*

**legend_label**=*string*  
Label to display after symbol in vector legend

**label_layer**=*string*  
Layer number for labels (default: the given layer number)

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**attribute_column**=*name*  
Name of column to be displayed as a label

**label_color**=*name*  
Label color

Either a standard color name or R:G:B triplet

Default: *red*

**label_bgcolor**=*name*  
Label background color

Either a standard color name, R:G:B triplet, or "none"

Default: *none*

**label_bcolor**=*name*  
Label border color

Either a standard color name, R:G:B triplet, or "none"

Default: *none*

**label_size**=*integer*  
Label size (pixels)

Default: *8*

**font**=*string*  
Font name

**encoding**=*string*  
Text encoding

**xref**=*string*  
Label horizontal justification

Options: *left, center, right*

Default: *left*

**yref**=*string*  
Label vertical justification

Options: *top, center, bottom*

Default: *center*

**minreg**=*float*  
Minimum region size (average from height and width) when map is displayed

**maxreg**=*float*  
Maximum region size (average from height and width) when map is displayed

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

*d.vect* displays vector maps in the active frame on the graphics monitor.

## <span id="notes">NOTES</span>

*d.vect* can simply be used typing `d.vect map=vector_map`. There are a large variety of optional parameters which allow the user to specify vector type, colors, data fields, SQL queries, label size and justification, etc.

When *d.vect* is used with **where** parameter on MS Windows Command Prompt, it is important to use `ˆ` caret symbol for escaping special characters `< > ( ) & | , ; "`.

<div class="code">

    d.vect map=vector_map where="cat ˆ> 10 AND cat ˆ< 20"

</div>

By default *d.vect* areas are filled with **fill_color** and outlined with **color**. Area outlines can be suppressed with

<div class="code">

    d.vect map=vector_map color=none

</div>

and areas can be made transparent with

<div class="code">

    d.vect map=vector_map fill_color=none

</div>

In order to display attributes in the map, **attribute_column** must be specified.

Feature colors may be specified by *[v.colors](v.colors.html)* in a form of color table or in an attribute table column containing `RRR:GGG:BBB` values.

A table for a vector map might look like this:

<div class="code">

    db.select sql="select * from testisola"
    cat|label|GRASSRGB
    0|no data|255:255:255
    90|FRASSILONGO|23:245:67
    104|LEVICO|23:145:67
    139|PERGINE VALSUGANA|223:45:237
    168|SANT'ORSOLA|223:45:67
    190|TENNA|123:45:67

</div>

To add the GRASSRGB color column, use *[v.db.addcolumn](v.db.addcolumn.html)*:

<div class="code">

    v.db.addcolumn map=testisola columns="GRASSRGB varchar(11)"

</div>

To add/change a color, use *[v.db.update](v.db.update.html)*:

<div class="code">

    v.db.update map=testisola column=GRASSRGB value="123:45:237" where="cat=139"

</div>

A much simpler method of color coding is by using the **-c** flag which displays vector elements of like category number with a random color.

This module can use FreeType/TrueType fonts if they have already been selected with *[d.font](d.font.html)*.

Parameter **width** is set by default to '0'. XDRIVER specifies the precise behaviour for non-zero line width, but drivers have some freedom as to how zero-width lines are handled, so they can use the hardware's "thin line" drawing primitive, if it has one. A width of zero can potentially result in significantly faster operation. On drivers where there is no such thing as a "thin" line, the driver will use a sensible default (which might not be the same as '1').

## <span id="examples">EXAMPLES</span>

Spearfish examples:

<div class="code">

    # display roads with category numbers:
    d.vect map=roads display=shape,cat label_color=green

    # display randomly colorized soils map with attributes
    d.vect -c map=soils attribute_column=label

    # display randomly colorized selected vectors from soils map
    d.vect -c map=soils where="label='VBF'" display=shape attribute_column=label

</div>

3D points, 3D lines and 3D polygons colorized according to z height (for 3D lines and polygons a z height is computed by a midpoint of line/area bounding box):

<div class="code">

    g.region raster=elevation.10m
    r.random input=elevation.10m n=5000 vector=random3d -z
    d.mon start=x0
    # display as black points
    d.vect map=random3d
    # display 3D points colorized according to z height
    d.vect map=random3d zcolor=gyr

    # 3D contour lines
    r.contour input=elevation.10m output=contour20m step=20
    d.vect map=contour20m zcolor=gyr

    # generate 3D triangles
    v.delaunay input=random3d output=random3d_del
    # display 3D polygons colorized according to z height
    d.vect map=random3d_del type=area zcolor=gyr

</div>

## <span id="see-also">SEE ALSO</span>

*[v.colors](v.colors.html), [d.erase](d.erase.html), [d.rast](d.rast.html), [v.colors](v.colors.html), [v.db.addcolumn](v.db.addcolumn.html), [v.db.update](v.db.update.html)*

*[GRASS SQL interface](sql.html)*

## <span id="authors">AUTHORS</span>

CERL  
Radim Blazek, ITC-Irst, Trento, Italy  
Support for color tables by Martin Landa, Czech Technical University in Prague (8/2011)  
and many other GRASS developers

## SOURCE CODE

Available at: [d.vect source code](https://github.com/OSGeo/grass/tree/main/display/d.vect) ([history](https://github.com/OSGeo/grass/commits/main/display/d.vect))

Latest change: Monday Oct 19 19:03:23 2026 in commit: 01eff84f8334af057c320de3d5bec179275dc9bc

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
