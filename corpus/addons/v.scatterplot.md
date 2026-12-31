# v.scatterplot

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.scatterplot`
> **Language**: make, python. Entry point: `v.scatterplot.py`.
> **Status**: local source; not necessarily published online.

Plots the values of two columns in the attribute table of an input vector layer in a scatterplot.

## Interface (from parser directives / C definitions)

Flags:

- `-g` Add grid lines

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| x |  | yes |  |  | Name of the column with x values |
| y |  | yes |  |  | Name of the column with y values |
| type | string | no |  | scatter | Type of plot (scatter, density) |
| plot_dimensions | string | no |  | 6.4,4.8 | Dimensions (width,height) of the figure in inches |
| dpi | integer | no |  | 100 | Resolution of plot in dpi's |
| title | string | no |  |  | The title of the plot |
| fontsize | double | no |  | 10 | The basis font size (default = 10) |
| marker | string | no |  | o | Set dot marker (see https://matplotlib.org/stable/api/markers_api.html for options) |
| s | double | no |  |  | Set marker size |
| color | string | no |  |  | Color of dots |
| rgbcolumn | string | no |  |  | Column with RGB values defining the colors of the dots of the scatterplot |
| bins | string | no |  | 30,30 | The number of bins in x and y dimension. Density is expressed as the number of points falling within the x and y boundaries of a bin. |
| density_colormap | string | no |  | viridis | Select the color map to be used for the density scatter plot |
| trendline | string | no |  |  | Plot trendline |
| degree | integer | no |  | 1 | Degree polynomial trendline |
| line_color | string | no |  | darkgrey | Color of the trendline |
| line_style | string | no |  | -- | Line style trendline |
| line_width | double | no |  | 2 | Line width of the trendline |
| n | string |  |  | 2 | Draw the covariance confidence ellipse(s) with radius of n standard deviations. |
| ellipse_color | string | no |  | red | Color of the ellipse |
| ellipse_alpha | double | no |  | 0.1 | Opacity of the fill color of the ellipse. |
| ellipse_edge_style | string | no |  | - | Line style of the ellipse |
| ellipse_edge_width | double | no |  | 1.5 | Width of the ellipse edge |
| groups | string |  |  |  | Column with categories. If selected, a separate ellipse will be drawn for each group/category |
| groups_rgb | string | no |  |  | Column with RGB values per category. These will be used to define the color of the ellipse. |
| ellipse_legend | string | no |  | yes | Print the legend for the ellipses (only for if ellipses for groups are drawn) |
| quadrants | string | no |  |  | Print the mean or median on x and y-axis |
| quandrant_linecolor | string | no |  | grey | Color of the lines making up the quadrants |
| quandrant_linewidth | double | no |  | 1 | Line width of the lines dividing the points in four quadrants |
| x_axis_limits | string | no |  |  | Set the X axis range to be displayed |
| y_axis_limits | string | no |  |  | Set the Y axis range to be displayed |

## Source map

- `v.scatterplot.py`: `lazy_import_matplotlib@383`, `get_valid_color@402`, `lazy_import_scipy@419`, `scatter_plot@435`, `density_scatter@468`, `confidence_ellipse@545`, `random_color@591`, `main@601`

## Documentation found in the project

<!-- source: v.scatterplot.html -->

## DESCRIPTION

*v.scatterplot* draws a scatterplot of the value in one column against the values in another column. There are a few layout options, including the option to set the color of the dots, the color, line type, and width of the trend line, and the font size of the axis and tic labels.

Instead of a fixed color, dots can be colored using colors from a user-defined column, or by the spatial density of nearby points, using the option `type=density`. The spatial density is computed by grouping the points in 2D bins. The number of bins along the x-axis and y-axis is user-defined. The user can select a color map from a list of sequential colormaps and perceptually uniform sequential colormaps. See the matplotlib [manual page](https://matplotlib.org/stable/users/explain/colors/colormaps.html) for details. Use the **-r** flag to reverse the order of the colors.

By default, the resulting plot is displayed on screen (default). However, the user can also save the plot to a file using the **file_name** option. The format is determined by the extension given by the user. So, if `file_name = outputfile.png`, the plot will be saved as a PNG file.

A linear or polynomial trend line with user-defined degrees can be drawn on top of the scatter/density plot. If this option is enables, the R2 and trend line equation are printed to the commmand line.

A confidence ellipse of the covariance of the two variables can be plotted on top of the scatterplot, following the method described [here](https://carstenschelp.github.io/2018/09/14/Plot_Confidence_Ellipse_001.html), and using the code described [here](https://matplotlib.org/stable/gallery/statistics/confidence_ellipse.html). The radius of the ellipse can be controlled by **n** which is the number of standard deviations (SD). The default is 2 SD, which results in an ellipse that encloses around 95% of the points. Optionally, separate confidence ellipses can be drawn for groups defined in the column **groups**. Groups can be assigned a random color, or a color based on the RGB colors in a user-defined column. Note, all records in the group should have the same color.

The user has the option to limit/expand the X-axis (**x_axis_limits**) and Y-axis (**y_axis_limits**). This can e.g., make it easier to compare different plots.

## EXAMPLES

### Example 1

For the examples below, the NCA sample data set from [GRASS GIS website](https://grass.osgeo.org/download/data/) will be used

Create a new mapset and Use the layer *lsat7_2002_10@PERMANENT* to set the region.

<div class="code">

    g.mapset -c mapset=scatterplot
    g.region raster=lsat7_2002_10@PERMANENT

</div>

Get the list of Landsat layers from the Permanent mapset. Use this as input for *i.pca* to create principal component layers.

<div class="code">

    lcc=`g.list type="raster" mapset="PERMANENT" pattern="lsat7_*" sep=,`
    i.pca -n input=$lcc output=pca rescale=0,100

</div>

Create 5000 random points, retrieve the raster value from the first two PCA layers for each point location of the random points, and write these values to the columns *pca_1* and *pca_2* in the attribute table of *randompoints*.

<div class="code">

    r.random input=elevation npoints=5000 vector=randompoints seed=10
    v.what.rast map=randompoints raster=pca.1 column=pca_1
    v.what.rast map=randompoints raster=pca.2 column=pca_2

</div>

Create a scatterplot, plotting the values from the column *pca_1* on the X-axis and *pca_2* on the Y-asix, with blue dots.

<div class="code">

    v.scatterplot map=randompoints x=pca_1 y=pca_2 color=blue

</div>

<div align="center" style="margin: 10px">

[<img src="v_scatterplot_01.png" data-border="0" alt=" Scatterplot of pca_1 against pca_2" />](v_scatterplot_01.png)  
*Figure 1. Scatterplot of pca_1 against pca_2.*

</div>

### Example 2

Create a density scatter of the values from *pca_1* and *pca_2*. Add a red dashed polynomial trend line with degree 2.

<div class="code">

    v.scatterplot map=randompoints x=pca_1 y=pca_2 trendline=polynomial \
                  degree=2 line_color=red type=density bins=10,10

</div>

<div align="center" style="margin: 10px">

[<img src="v_scatterplot_02.png" data-border="0" alt=" Density scatterplot of pca_1 against pca_2" />](v_scatterplot_02.png)  
*Figure 2. Density scatterplot of pca_1 against pca_2. The dashed red line gives the polynomial trend line (R²=0.149)*

</div>

### Example 3

Retrieves raster value from the raster layer *landclass96*, and write these values to the column *landuse* in the attribute table of *randompoints*. Next, transfer the raster colors of the raster layer *landclass96* to the new column *RGB* of the attribute table of *randompoints*.

<div class="code">

    v.what.rast map=randompoints raster=landclass96 column=landuse
    v.colors map=randompoints use=attr column=landuse \
             raster=landclass96@PERMANENT rgb_column=RGB

</div>

Create a scatterplot, using the colors from the RGB column. Set the size of the dots to 8.

<div class="code">

    v.scatterplot map=randompoints x=pca_1 y=pca_2 s=8 rgbcolumn=RGB

</div>

<div align="center" style="margin: 10px">

[<img src="v_scatterplot_03.png" data-border="0" alt=" Scatterplot of pca_1 against pca_1. Colors represent the land use categories in the point locations based on the landclass96 map." />](v_scatterplot_03.png)  
*Figure 3. Scatterplot of pca_1 against pca_1. Colors represent the land use categories in the point locations based on the landclass96 map.*

</div>

### Example 4

Rename the PCA layers to remove the dots from the name. Next, use the [v.what.rast.label](https://grass.osgeo.org/grass-stable/manuals/addons/v.what.rast.label.html) addon to sample the values of the raster layers *pca.1* and *pca.2*, and the values + labels of the *landclass96*. Add a column with the landclass colors using *v.colors*.

<div class="code">

    g.rename raster=pca.1,pca_1
    g.rename raster=pca.2,pca_2
    v.what.rast.label vector=randompoints raster=landclass96 \
             raster2=pca_1,pca_2 output=randompoints2
    v.colors map=randompoints2 use=attr column=landclass96_ID \
             raster=landclass96 rgb_column=RGB

</div>

Extract the points with the categories forest (5), water (6) and developed (1). Create a scatterplot of pca_1 against pca_2 and add the 2 SD confidence ellipse of the covariance of the two variables for each of the land use categories, coloring both the dots and ellipses using the landclass colors.

<div class="code">

    v.extract input=randompoints2 \
              where='landclass96_ID=1 OR landclass96_ID=5 OR landclass96_ID=6' \
              output=forwatdev
    v.scatterplot -e map=forwatdev x=pca_1 y=pca_2 rgbcolumn=RGB s=5  \
                  groups=landclass96 groups_rgb=RGB

</div>

<div align="center" style="margin: 10px">

[<img src="v_scatterplot_04.png" data-border="0" alt="v.scatterplot: confidence ellipses per land class" />](v_scatterplot_04.png)  
*Figure 4. Scatterplot with confidence ellipses per land class. The radius of the ellipses is 2 SD.*

</div>

## SEE ALSO

*[d.vect.colbp](https://grass.osgeo.org/grass-stable/manuals/addons/d.vect.colbp.html), [d.vect.colhist](https://grass.osgeo.org/grass-stable/manuals/addons/d.vect.colhist.html), [r.boxplot](https://grass.osgeo.org/grass-stable/manuals/addons/r.boxplot.html), [r.series.boxplot](https://grass.osgeo.org/grass-stable/manuals/addons/r.series.boxplot.html), [t.rast.boxplot](https://grass.osgeo.org/grass-stable/manuals/addons/t.rast.boxplot.html), [r.scatterplot](https://grass.osgeo.org/grass-stable/manuals/addons/r.scatterplot.html) [r3.scatterplot](https://grass.osgeo.org/grass-stable/manuals/addons/r3.scatterplot.html)*

## AUTHOR

Paulo van Breugel Applied Geo-information Sciences HAS green academy, University of Applied Sciences

<!-- source: v.scatterplot.md -->

## DESCRIPTION

*v.scatterplot* draws a scatterplot of the value in one column against
the values in another column. There are a few layout options, including
the option to set the color of the dots, the color, line type, and width
of the trend line, and the font size of the axis and tic labels.

Instead of a fixed color, dots can be colored using colors from a
user-defined column, or by the spatial density of nearby points, using
the option `type=density`. The spatial density is computed by grouping
the points in 2D bins. The number of bins along the x-axis and y-axis is
user-defined. The user can select a color map from a list of sequential
colormaps and perceptually uniform sequential colormaps. See the
matplotlib [manual
page](https://matplotlib.org/stable/users/explain/colors/colormaps.html)
for details. Use the **-r** flag to reverse the order of the colors.

By default, the resulting plot is displayed on screen (default).
However, the user can also save the plot to a file using the
**file\_name** option. The format is determined by the extension given
by the user. So, if `file_name = outputfile.png`, the plot will be saved
as a PNG file.

A linear or polynomial trend line with user-defined degrees can be drawn
on top of the scatter/density plot. If this option is enables, the R2
and trend line equation are printed to the commmand line.

A confidence ellipse of the covariance of the two variables can be
plotted on top of the scatterplot, following the method described in
[Plot Confidence Ellipse 001](https://carstenschelp.github.io/2018/09/14/Plot_Confidence_Ellipse_001.html),
and using the code described in the Matplotlib example
[confidence_ellipse](https://matplotlib.org/stable/gallery/statistics/confidence_ellipse.html).
The radius of the ellipse can be controlled by **n** which is the number
of standard deviations (SD). The default is 2 SD, which results in an
ellipse that encloses around 95% of the points. Optionally, separate
confidence ellipses can be drawn for groups defined in the column
**groups**. Groups can be assigned a random color, or a color based on
the RGB colors in a user-defined column. Note, all records in the group
should have the same color.

The user has the option to limit/expand the X-axis (**x\_axis\_limits**)
and Y-axis (**y\_axis\_limits**). This can e.g., make it easier to
compare different plots.

## EXAMPLES

### Example 1

For the examples below, the NCA sample data set from [GRASS GIS
website](https://grass.osgeo.org/download/data/) will be used

Create a new mapset and Use the layer *lsat7\_2002\_10@PERMANENT* to set
the region.

```sh
g.mapset -c mapset=scatterplot
g.region raster=lsat7_2002_10@PERMANENT
```

Get the list of Landsat layers from the Permanent mapset. Use this as
input for *i.pca* to create principal component layers.

```sh
lcc=`g.list type="raster" mapset="PERMANENT" pattern="lsat7_*" sep=,`
i.pca -n input=$lcc output=pca rescale=0,100
```

Create 5000 random points, retrieve the raster value from the first two
PCA layers for each point location of the random points, and write these
values to the columns *pca\_1* and *pca\_2* in the attribute table of
*randompoints*.

```sh
r.random input=elevation npoints=5000 vector=randompoints seed=10
v.what.rast map=randompoints raster=pca.1 column=pca_1
v.what.rast map=randompoints raster=pca.2 column=pca_2
```

Create a scatterplot, plotting the values from the column *pca\_1* on
the X-axis and *pca\_2* on the Y-asix, with blue dots.

```sh
v.scatterplot map=randompoints x=pca_1 y=pca_2 color=blue
```

[![image-alt](v_scatterplot_01.png)](v_scatterplot_01.png)  
*Figure 1. Scatterplot of pca\_1 against pca\_2.*

### Example 2

Create a density scatter of the values from *pca\_1* and *pca\_2*. Add a
red dashed polynomial trend line with degree 2.

```sh
v.scatterplot map=randompoints x=pca_1 y=pca_2 trendline=polynomial \
              degree=2 line_color=red type=density bins=10,10
```

[![image-alt](v_scatterplot_02.png)](v_scatterplot_02.png)  
*Figure 2. Density scatterplot of pca\_1 against pca\_2. The dashed red
line gives the polynomial trend line (R²=0.149)*

### Example 3

Retrieves raster value from the raster layer *landclass96*, and write
these values to the column *landuse* in the attribute table of
*randompoints*. Next, transfer the raster colors of the raster layer
*landclass96* to the new column *RGB* of the attribute table of
*randompoints*.

```sh
v.what.rast map=randompoints raster=landclass96 column=landuse
v.colors map=randompoints use=attr column=landuse \
         raster=landclass96@PERMANENT rgb_column=RGB
```

Create a scatterplot, using the colors from the RGB column. Set the size
of the dots to 8.

```sh
v.scatterplot map=randompoints x=pca_1 y=pca_2 s=8 rgbcolumn=RGB
```

[![image-alt](v_scatterplot_03.png)](v_scatterplot_03.png)  
*Figure 3. Scatterplot of pca\_1 against pca\_1. Colors represent the
land use categories in the point locations based on the landclass96
map.*

### Example 4

Rename the PCA layers to remove the dots from the name. Next, use the
[v.what.rast.label](https://grass.osgeo.org/grass-stable/manuals/addons/v.what.rast.label.html)
addon to sample the values of the raster layers *pca.1* and *pca.2*, and
the values + labels of the *landclass96*. Add a column with the
landclass colors using *v.colors*.

```sh
g.rename raster=pca.1,pca_1
g.rename raster=pca.2,pca_2
v.what.rast.label vector=randompoints raster=landclass96 \
         raster2=pca_1,pca_2 output=randompoints2
v.colors map=randompoints2 use=attr column=landclass96_ID \
         raster=landclass96 rgb_column=RGB
```

Extract the points with the categories forest (5), water (6) and
developed (1). Create a scatterplot of pca\_1 against pca\_2 and add the
2 SD confidence ellipse of the covariance of the two variables for each
of the land use categories, coloring both the dots and ellipses using
the landclass colors.

```sh
v.extract input=randompoints2 \
          where='landclass96_ID=1 OR landclass96_ID=5 OR landclass96_ID=6' \
          output=forwatdev
v.scatterplot -e map=forwatdev x=pca_1 y=pca_2 rgbcolumn=RGB s=5  \
              groups=landclass96 groups_rgb=RGB
```

[![image-alt](v_scatterplot_04.png)](v_scatterplot_04.png)  
*Figure 4. Scatterplot with confidence ellipses per land class. The
radius of the ellipses is 2 SD.*

## SEE ALSO

*[d.vect.colbp](https://grass.osgeo.org/grass-stable/manuals/addons/d.vect.colbp.html),
[d.vect.colhist](https://grass.osgeo.org/grass-stable/manuals/addons/d.vect.colhist.html),
[r.boxplot](https://grass.osgeo.org/grass-stable/manuals/addons/r.boxplot.html),
[r.series.boxplot](https://grass.osgeo.org/grass-stable/manuals/addons/r.series.boxplot.html),
[t.rast.boxplot](https://grass.osgeo.org/grass-stable/manuals/addons/t.rast.boxplot.html),
[r.scatterplot](https://grass.osgeo.org/grass-stable/manuals/addons/r.scatterplot.html)
[r3.scatterplot](https://grass.osgeo.org/grass-stable/manuals/addons/r3.scatterplot.html)*

## AUTHOR

Paulo van Breugel Applied Geo-information Sciences HAS green academy,
University of Applied Sciences

