# d.vect.thematic2

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/display/d.vect.thematic2`
> **Language**: make, python. Entry point: `d.vect.thematic2.py`.
> **Status**: local source; not necessarily published online.

Displays thematic map created from vector features and numeric attributes.

## Interface (from parser directives / C definitions)

Flags:

- `-g` Save thematic map commands to group file for GIS Manager
- `-f` Only draw fills (no outlines) for areas and points

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| themetype | string | yes |  | graduated_colors | Type of thematic display |
| themecalc | string | yes |  | interval | Thematic divisions of data for display |
| breakpoints | string | no |  |  | Separate values by spaces (0 10 20 30 ...) |
| icon | string | no |  | basic/circle | Vector point icon for point data |
| size | double | no |  | 5 | Minimum icon size/line width for graduated points/lines) |
| maxsize | double | no |  | 20 | Maximum icon size/line width for graduated points and lines |
| nint | integer | no |  | 4 | Number of classes for interval theme (integer) |
| colorscheme | string | yes |  | blue-red | Select 'single_color' for graduated point/line display |
| psmap | string | no |  |  | If not set, no psmap instruction files will be created) |
| rgb_column |  |  |  |  | Name of color column to populate RGB values |

## Source map

- `d.vect.thematic2.py`: `cleanup@219`, `subs@230`, `msg@234`, `out@241`, `main@245`

## Documentation found in the project

<!-- source: d.vect.thematic2.html -->

## DESCRIPTION

*d.vect.thematic2* creates thematic maps from vector features of all types and numeric attributes stored in the attribute table connected to a vector map.

Thematic maps can be displayed by either a *graduated color scheme* (for all vector types), as *graduated icon sizes* (for point and centroid types), or *graduated line widths* (for lines and boundaries with associated attributes), see **themetype** option for details. The user selects the vector **map** to be mapped and attribute **column** from which to derive mapping intervals, and (optionally) the **layer** for attribute data.

In thematic maps, the color or point size changes for each range of attribute values. Value ranges for thematic mapping can be set at *regular intervals*, *standard deviation* units on either side of the *mean*, *quartiles*, or delimited by *user-defined breakpoints*, see **themecalc** option. User-defined breakpoints (**themecalc=custom_breaks**) can be entered via **breakpoints** option.

## NOTES

There is option **colorscheme** to define the color scheme (graduated colors) and range of point sizes (graduated points) for thematic maps.

Optionally, a simple text legend is printed when **-l** flag is given. A graphic legend can be drawn in the selected display monitor.

Thematic colors can be uploaded by **rgb_column** option to a specified attribute column (which is created automatically if doesn't exist in the table) for later display via *[d.vect](https://grass.osgeo.org/grass-stable/manuals/d.vect.html)* and **rgb_column** option.

When the **psmap** option is set to 'name', two psmap instruction files are created (in the current directory if no path is given), one for the map ('name.psmap') and one for the legend ('name_legend.psmap'). The map file also contains 'label' commands which allow to create a legend directly in the map by adding a 'vlegend' command. See the *[ps.map](ps.map)* manual page for more details.

The algorithm currently uses the *[v.univar](https://grass.osgeo.org/grass-stable/manuals/v.univar.html)* to calculate basic descriptive statistics needed for thematic mapping (minimum, maximum, mean, standard deviation, and quartiles).

## EXAMPLES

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

## SEE ALSO

*[d.vect](https://grass.osgeo.org/grass-stable/manuals/d.vect.html), [d.vect.chart](https://grass.osgeo.org/grass-stable/manuals/d.vect.chart.html), [v.univar](https://grass.osgeo.org/grass-stable/manuals/v.univar.html)*

## AUTHORS

Michael Barton, Arizona State University

Various updates by:  
Daniel Cavelo Aros,  
Martin Landa,  
Jachym Cepicky

<!-- source: d.vect.thematic2.md -->

## DESCRIPTION

*d.vect.thematic2* creates thematic maps from vector features of all
types and numeric attributes stored in the attribute table connected to
a vector map.

Thematic maps can be displayed by either a *graduated color scheme* (for
all vector types), as *graduated icon sizes* (for point and centroid
types), or *graduated line widths* (for lines and boundaries with
associated attributes), see **themetype** option for details. The user
selects the vector **map** to be mapped and attribute **column** from
which to derive mapping intervals, and (optionally) the **layer** for
attribute data.

In thematic maps, the color or point size changes for each range of
attribute values. Value ranges for thematic mapping can be set at
*regular intervals*, *standard deviation* units on either side of the
*mean*, *quartiles*, or delimited by *user-defined breakpoints*, see
**themecalc** option. User-defined breakpoints
(**themecalc=custom\_breaks**) can be entered via **breakpoints**
option.

## NOTES

There is option **colorscheme** to define the color scheme (graduated
colors) and range of point sizes (graduated points) for thematic maps.

Optionally, a simple text legend is printed when **-l** flag is given. A
graphic legend can be drawn in the selected display monitor.

Thematic colors can be uploaded by **rgb\_column** option to a specified
attribute column (which is created automatically if doesn't exist in the
table) for later display via
*[d.vect](https://grass.osgeo.org/grass-stable/manuals/d.vect.html)* and
**rgb\_column** option.

When the **psmap** option is set to 'name', two psmap instruction files
are created (in the current directory if no path is given), one for the
map ('name.psmap') and one for the legend ('name\_legend.psmap'). The
map file also contains 'label' commands which allow to create a legend
directly in the map by adding a 'vlegend' command. See the
*[ps.map](ps.map)* manual page for more details.

The algorithm currently uses the
*[v.univar](https://grass.osgeo.org/grass-stable/manuals/v.univar.html)*
to calculate basic descriptive statistics needed for thematic mapping
(minimum, maximum, mean, standard deviation, and quartiles).

## EXAMPLES

Earthquake points with color gradient:

```sh
d.vect.thematic2 -l recent_earthquakes column=magnitude type=point
```

Earthquake points with different sizes:

```sh
d.vect.thematic2 -l recent_earthquakes column=magnitude type=point \
                themetype=graduated_points maxsize=15
```

![image-alt](d_vect_thematic_equake.png)  
Example for earthquake map rendering ([script
code](https://github.com/OSGeo/grass-promo/tree/master/tutorials/batch_processing/earthquakes))

North Carolina: differences between 'elevation' (10m) and
'elev\_state\_500m':

```sh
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
```

North Carolina sample dataset example:

```sh
g.region vector=nc_state
d.vect.thematic2 -l precip_30ynormals column=annual type=point
```

## SEE ALSO

*[d.vect](https://grass.osgeo.org/grass-stable/manuals/d.vect.html),
[d.vect.chart](https://grass.osgeo.org/grass-stable/manuals/d.vect.chart.html),
[v.univar](https://grass.osgeo.org/grass-stable/manuals/v.univar.html)*

## AUTHORS

Michael Barton, Arizona State University

Various updates by:  
Daniel Cavelo Aros,  
Martin Landa,  
Jachym Cepicky

