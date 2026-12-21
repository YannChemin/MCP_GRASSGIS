<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.colors*** - Creates/modifies the color table associated with a vector map.

## KEYWORDS

[vector](vector.html), [color table](topic_color_table.html)

## SYNOPSIS

<div id="name">

**v.colors**  

</div>

**v.colors --help**  

<div id="synopsis">

**v.colors** \[-**rwldngac**\] **map**=*name* \[**layer**=*string*\] **use**=*string* \[**column**=*name*\] \[**range**=*min,max*\] \[**color**=*style*\] \[**raster**=*name*\] \[**raster_3d**=*name*\] \[**rules**=*name*\] \[**rgb_column**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**-c**  
Convert color rules from RGB values to color table

Option 'rgb_column' with valid RGB values required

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

**use**=*string* **\[required\]**  
Source values

Options: *attr, cat, z*

Default: *cat*

**attr**: read values from attribute table (requires \<column\> option)

**cat**: use category values

**z**: use z coordinate (3D points or centroids only)

**column**=*name*  
Name of column containing numeric data

Required for use=attr

**range**=*min,max*  
Manually set range (refers to 'column' option)

Ignored when 'rules' given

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

**rgb_column**=*name*  
Name of color column to populate RGB values

If not given writes color table

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#define-color-table-based-on-categories" class="toc">Define color table based on categories</a>
  - <a href="#define-color-table-based-on-attribute-values" class="toc">Define color table based on attribute values</a>
  - <a href="#define-color-table-stored-as-rgb-values-in-attribute-table" class="toc">Define color table stored as RGB values in attribute table</a>
  - <a href="#convert-rgb-attribute-values-into-color-table" class="toc">Convert RGB attribute values into color table</a>
  - <a href="#transfer-raster-colors-to-vector" class="toc">Transfer raster colors to vector</a>
  - <a href="#remove-existing-color-table" class="toc">Remove existing color table</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.colors* allows creating or modifying color table associated with a vector map similarly to *[r.colors](r.colors.html)* for raster maps.

Color rules are built from features category values (**use=cat**) or numeric data column (**use=attr**) defined by **column** option. For 3D vector maps is allowed to define color rules based on points or centroids z-coordinate (**use=z**). 3D vector lines are not supported.

The **raster** option allows user to specify a raster map from which to copy the color table, similarly **raster_3d** option for 3D raster map. Without **use=attr** and **column** options, raster values will be matched with categories. Use these two options to transfer raster colors to vector attributes.

The **rules** color table type will cause *v.colors* to read color table specifications from given file and will build the color table accordingly. See *[r.colors](r.colors.html)* manual page for details.

If the user specifies the **-w** flag, the current color table file for the input map will not be overwritten. This means that the color table is created only if the vector map does not already have a color table. If this option is not specified, the color table will be created if one does not exist, or modified if it does.

Alternatively the color rules can be stored in a string column (**rgb_column**) by saving the RRR:GGG:BBB values suitable for use with *[d.vect](d.vect.html)*.

## <span id="notes">NOTES</span>

For vector maps with a large number of features it's more convenient to store color rules in an attribute column (given by **rgb_column**) rather then in a color table file. Reading color tables with more then 1000 items is slow.

## <span id="examples">EXAMPLES</span>

### <span id="define-color-table-based-on-categories">Define color table based on categories</span>

Define color table `wave` based on categories from layer 1

<div class="code">

    v.colors map=soils_general layer=1 color=wave

</div>

### <span id="define-color-table-based-on-attribute-values">Define color table based on attribute values</span>

Define color table `ryg` based on values from attribute column `AREA`. Attribute table is linked to layer 1.

<div class="code">

    v.to.db map=soils_general layer=1 option=area column=AREA
    v.colors map=soils_general layer=1 color=wave use=attr column=AREA

</div>

### <span id="define-color-table-stored-as-rgb-values-in-attribute-table">Define color table stored as RGB values in attribute table</span>

Write color values to the attribute table (column `GRASSRGB`) instead of creating color table.

<div class="code">

    v.colors map=soils_general layer=1 color=wave use=attr column=AREA rgb_column=GRASSRGB

    # See some GRASSRGB values:
    v.db.select map=soils_general where="cat < 4"
    cat|OBJECTID|AREA|PERIMETER|GSLNC250_|GSLNC250_I|GSL_NAME|GRASSRGB
    1|1|0|164616.125|2|1|NC113|212:42:127
    2|2|0|30785.529297|3|2|NC096|212:42:127
    3|3|0|87572.882812|4|3|NC097|212:42:127

</div>

### <span id="convert-rgb-attribute-values-into-color-table">Convert RGB attribute values into color table</span>

Convert existing RGB values to color table rules.

<div class="code">

    v.colors -c map=soils_general rgb_column=GRASSRGB

</div>

Note that in this case the vector map has a proper color table assigned (check by *[v.colors.out](v.colors.out.html)*) together with GRASSRGB attribute column. Also note that color table is preferred over RGB values stored in attribute table.

### <span id="transfer-raster-colors-to-vector">Transfer raster colors to vector</span>

<div class="code">

    # create an example raster from census blocks (10m pixel resolution)
    g.region vector=censusblk_swwake res=10 -ap
    v.to.rast input=censusblk_swwake use=attr attribute_column=TOTAL_POP output=censusblk_swwake_total_pop
    r.colors -e map=censusblk_swwake_total_pop color=blues

    # transfer raster colors to vector attributes (raster values to attributes)
    r.colors.out map=censusblk_swwake_total_pop rules=- | v.colors map=censusblk_swwake use=attr column=TOTAL_POP rules=-
    # equivalent, but simpler
    v.colors map=censusblk_swwake use=attr column=TOTAL_POP raster=censusblk_swwake_total_pop

    # transfer raster colors to vector categories (raster values to categories)
    v.colors map=censusblk_swwake raster=censusblk_swwake_total_pop

</div>

### <span id="remove-existing-color-table">Remove existing color table</span>

Existing color table can be removed by **-r** flag.

<div class="code">

    v.colors -r map=soils_general

</div>

Before removing color table you can store color rules to the file by *[v.colors.out](v.colors.out.html)* and later to assign by **rules** option.

<div class="code">

    v.colors.out map=soils_general rules=soils.colr
    v.colors map=soils_general rules=soils.colr

</div>

To drop RGB column use *[v.db.dropcolumn](v.db.dropcolumn.html)*.

<div class="code">

    v.db.dropcolumn map=soils_general column=GRASSRGB

</div>

## <span id="see-also">SEE ALSO</span>

*[d.vect](d.vect.html), [r.colors](r.colors.html), [r.colors.out](r.colors.out.html), [r3.colors](r3.colors.html), [r3.colors.out](r3.colors.out.html), [v.colors.out](v.colors.out.html)*

See also wiki page [Color tables](https://grasswiki.osgeo.org/wiki/Color_tables) (from GRASS User Wiki)

[ColorBrewer](https://colorbrewer2.org) is an online tool designed to help people select good color schemes for maps and other graphics.

## <span id="authors">AUTHORS</span>

Martin Landa, OSGeoREL, Czech Technical University in Prague, Czech Republic  
Huidae Cho

## SOURCE CODE

Available at: [v.colors source code](https://github.com/OSGeo/grass/tree/main/vector/v.colors) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.colors))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
