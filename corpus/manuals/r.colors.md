<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.colors*** - Creates/modifies the color table associated with a raster map.

## KEYWORDS

[raster](raster.html), [color table](topic_color_table.html)

## SYNOPSIS

<div id="name">

**r.colors**  

</div>

**r.colors --help**  

<div id="synopsis">

**r.colors** \[-**rwldngae**\] \[**map**=*name*\[,*name*,...\]\] \[**file**=*name*\] \[**color**=*style*\] \[**raster**=*name*\] \[**raster_3d**=*name*\] \[**rules**=*name*\] \[**offset**=*float*\] \[**scale**=*float*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Remove existing color table

**-w**  
Only write new color table if it does not already exist

**-l**  
List available rules then exit

**-d**  
List available rules with description then exit

If a color rule is given, only this rule is listed

**-n**  
Invert colors

**-g**  
Logarithmic scaling

**-a**  
Logarithmic-absolute scaling

**-e**  
Histogram equalization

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

**map**=*name\[,*name*,...\]*  
Name of raster map(s)

**file**=*name*  
Input file with one map name per line

Input map names can be defined in an input file in case a large amount of maps must be specified. This option is mutual exclusive to the map option.

**color**=*style*  
Name of color table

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

**raster**=*name*  
Raster map from which to copy color table

**raster_3d**=*name*  
3D raster map from which to copy color table

**rules**=*name*  
Path to rules file

"-" to read rules from stdin

**offset**=*float*  
Offset for color rule values

New value = (old value + offset) \* scale

Default: *0*

**scale**=*float*  
Scale for color rule values

New value = (old value + offset) \* scale

Default: *1*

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

*r.colors* allows the user to create and/or modify the color table for a raster map or several raster maps at once. The raster maps (specified on the command line by **map** or as **file** using an input file with one map name per line) must exist in the user's current mapset search path.

The **raster** option allows user to specify a raster map *name* from which to copy the color map.

The **raster_3d** option allows user to specify a 3D raster map *name* from which to copy the color map.

The **-e** flag equalizes the original raster's color table. It can preclude the need for *grey.eq* rule, when used as **-e color=***grey*. Note however, that this will not yield a color table identical to *color=grey.eq*, because *grey.eq* scales the fraction by 256 to get a grey level, while **-e** uses it to interpolate the original color table. If the original color table is a 0-255 grey scale, **-e** is effectively scaling the fraction by 255. Different algorithms are used. **-e** is designed to work with any color table, both the floating point and the integer raster maps.

The **-g** flag divides the raster's grey value range into 100 logarithmically equal steps (where "step" is a rule with the same grey level for the start and end points). It can preclude the need for *grey.log* rule, when used as **-g color=***grey*. Note however, that this will not yield a color table identical to *color=grey.log*. Different algorithms are used. Unlike **color=***grey.log*, **-g** is designed to work with both floating point and integer rasters, without performance issues with large datasets, of any original color table. Since the logarithm is not defined for zero and negative values, a value range which includes them is scaled with its values shifted so that the minimum becomes 1. The color rules keep the original values of the raster; only the spacing of the steps is affected by the shift.

The **-e** and **-g** flags are not mutually exclusive.

**offset** and **scale** modify color rules to match the values of a raster map using the formula *new_value = (old_value + offset) x scale*. For example, if the units of a raster map are Kelvin x 50, the color rules *celsius* can be applied with *offset=273.15* and *scale=50*.

If the user specifies the **-w** flag, the current color table file for the input map will not be overwritten. This means that the color table is created only if the *map* does not already have a color table. If this option is not specified, the color table will be created if one does not exist, or modified if it does.

Color table types *aspect, grey, grey.eq* (histogram-equalized grey scale), *byg* (blue-yellow-green), *byr* (blue-yellow-red), *gyr* (green-yellow-red), *rainbow, ramp, ryg* (red-yellow-green), *random*, and *wave* are pre-defined color tables that *r.colors* knows how to create without any further input.

In case several input raster maps are provided the range (min, max) of all maps will be used for color table creation. Hence the created color table will span from the smallest minimum to the largest maximum value of all input raster maps and will be applied to all input raster maps.

In general, tables which associate colors with percentages (aspect, bcyr, byg, byr, elevation, grey, gyr, rainbow, ramp, ryb, ryg and wave) can be applied to any data, while those which use absolute values (aspectcolr, curvature, etopo2, evi, ndvi, population, slope, srtm, and terrain) only make sense for data with certain ranges. One can get a rough idea of the applicability of a colour table by reading the corresponding rules file (`$GISBASE/etc/colors/<name>`). For example the *slope* rule is defined as:

<div class="code">

    0  255:255:255
    2  255:255:0
    5  0:255:0
    10 0:255 255
    15 0:0:255
    30 255:0:255
    50 255:0:0
    90 0:0:0

</div>

This is designed for the slope map generated by *[r.slope.aspect](r.slope.aspect.html)*, where the value is a slope angle between 0 and 90 degrees.

Similarly, the *aspectcolr* rule:

<div class="code">

    0 white
    1 yellow
    90 green
    180 cyan
    270 red
    360 yellow

</div>

is designed for the aspect maps produced by *[r.slope.aspect](r.slope.aspect.html)*, where the value is a heading between 0 and 360 degrees.

The **rules** color table type will cause *r.colors* to read color table specifications from standard input (stdin) and will build the color table accordingly.

Using color table type **rules**, there are two ways to build a color table: by category values and by "percent" values.

To build a color table by category values' indices, the user should determine the range of category values in the raster map with which the color table will be used. Specific category values will then be associated with specific colors. Note that a color does not have to be assigned for every valid category value because *r.colors* will interpolate a color ramp to fill in where color specification rules have been left out. The format of such a specification is as follows:

<div class="code">

    category_value color_name
    category_value color_name
    .. ..
    .. ..
    category_value color_name
    end

</div>

Each category value must be valid for the raster map, category values must be in ascending order and only use standard GRASS color names (aqua, black, blue, brown, cyan, gray, green, grey, indigo, magenta, orange, purple, red, violet, white, yellow).

Colors can also be specified by color numbers each in the range 0-255. The format of a category value color table specification using color numbers instead of color names is as follows:

<div class="code">

    category_value red_number:green_number:blue_number
    category_value red_number:green_number:blue_number
    .. .. .. ..
    .. .. .. ..
    category_value red_number:green_number:blue_number
    end

</div>

Specifying a color table by "percent" values allows one to treat a color table as if it were numbered from 0 to 100. The format of a "percent" value color table specification is the same as for a category value color specification, except that the category values are replaced by "percent" values, each from 0-100, in ascending order. The format is as follows:

<div class="code">

    percent_value% color_name
    percent_value% color_name
    .. ..
    .. ..
    percent_value% color_name
    end

</div>

Using "percent" value color table specification rules, colors can also be specified by color numbers each in the range 0-255. The format of a percent value color table specification using color numbers instead of color names is as follows:

<div class="code">

    percent_value% red_number:green_number:blue_number
    percent_value% red_number:green_number:blue_number
    .. .. .. ..
    .. .. .. ..
    percent_value% red_number:green_number:blue_number
    end

</div>

Note that you can also mix these two methods of color table specification; for example:

<div class="code">

    0 black
    10% yellow
    78 blue
    100% 0:255:230
    end

</div>

To set the NULL (no data) color, use the "nv" (null values) parameter:

<div class="code">

    0 black
    10% yellow
    nv white
    end

</div>

To set the color to used for undefined values (beyond the range of the color rules) use the "default" parameter:

<div class="code">

    0 red
    1 blue
    default grey
    end

</div>

## <span id="notes">NOTES</span>

All color tables are stored in `$GISBASE/etc/colors/`. Further user-defined color tables can also be stored in this directory for access from the *color* parameter or in a user defined directory. See also *r.colors.out* for printing color tables easily to the terminal.

The color table assigned to a raster map is stored in `$GISDBASE/location/mapset/colr/`.

## <span id="examples">EXAMPLES</span>

The below example shows how you can specify colors for a three category map, assigning red to category 1, green to category 2, and blue to category 3. Start by using a text editor to create the following rules specification file (save it with the name *rules.file*):

<div class="code">

    1 red
    2 green
    3 blue
    end

</div>

The color table can then by assigned to map *threecats* by the following GRASS commands (two ways are available):

<div class="code">

    # read input from stdin
    cat rules.file | r.colors map=threecats rules=-

    # read directly from file
    r.colors map=threecats rules=rules.file

</div>

To create a natural looking lookup table (LUT) for true map layer *elevation*, use the following rules specification file. It will assign light green shades to the lower elevations (first 20% of the LUT), and then darker greens (next 15%, and next 20%) and light browns (next 20%) for middle elevations, and darker browns (next 15%) for higher elevations, and finally yellow for the highest peaks (last 10% of LUT).

<div class="code">

    0% 0:230:0
    20% 0:160:0
    35% 50:130:0
    55% 120:100:30
    75% 120:130:40
    90% 170:160:50
    100% 255:255:100

</div>

To invert the current rules:

<div class="code">

    r.colors map=current_raster -n rast=current_raster

</div>

## <span id="see-also">SEE ALSO</span>

*[d.colortable](d.colortable.html), [d.histogram](d.histogram.html), [d.legend](d.legend.html), [r.colors.out](r.colors.out.html) [r.colors.stddev](r.colors.stddev.html), [r.support](r.support.html), [r.univar](r.univar.html), [v.colors](v.colors.html), [v.colors.out](v.colors.out.html), [r3.colors](r3.colors.html), [r3.colors.out](r3.colors.out.html)*

See also wiki page [Color tables](https://grasswiki.osgeo.org/wiki/Color_tables) (from GRASS User Wiki)

[ColorBrewer](https://colorbrewer2.org) is an online tool designed to help people select good color schemes for maps and other graphics.

## <span id="authors">AUTHORS</span>

Michael Shapiro and David Johnson  
Support for 3D rasters by Soeren Gebbert

## SOURCE CODE

Available at: [r.colors source code](https://github.com/OSGeo/grass/tree/main/raster/r.colors) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.colors))

Latest change: Wednesday Dec 02 09:24:47 2026 in commit: 39d53001a4f5952811d39fdfcecd5923395903c9

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
