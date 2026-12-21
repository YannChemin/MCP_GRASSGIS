<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.scatterplot*** - Plots the values of two columns in the attribute table of an input vector layer in a scatterplot.

## KEYWORDS

[vector](vector.html), [plot](topic_plot.html), [scatterplot](keywords.html#scatterplot)

## SYNOPSIS

<div id="name">

**v.scatterplot**  

</div>

**v.scatterplot --help**  

<div id="synopsis">

**v.scatterplot** \[-**reg**\] **map**=*name* \[**layer**=*string*\] **x**=*name* **y**=*name* \[**type**=*string*\] \[**output**=*name*\] \[**plot_dimensions**=*string*\] \[**dpi**=*integer*\] \[**title**=*string*\] \[**fontsize**=*float*\] \[**style**=*string*\] \[**x_label**=*string*\] \[**y_label**=*string*\] \[**marker**=*string*\] \[**s**=*float*\] \[**color**=*name*\] \[**rgbcolumn**=*name*\] \[**bins**=*string*\] \[**density_colormap**=*string*\] \[**trendline**=*string*\] \[**degree**=*integer*\] \[**line_color**=*name*\] \[**line_style**=*string*\] \[**line_width**=*float*\] \[**n**=*string*\] \[**ellipse_color**=*name*\] \[**ellipse_alpha**=*float*\] \[**ellipse_edge_style**=*string*\] \[**ellipse_edge_width**=*float*\] \[**groups**=*name*\] \[**groups_rgb**=*name*\] \[**ellipse_legend**=*string*\] \[**quadrants**=*string*\] \[**quandrant_linecolor**=*name*\] \[**quandrant_linewidth**=*float*\] \[**x_axis_limits**=*string*\] \[**y_axis_limits**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Reverse color map

**-e**  
Draw a covariance confidence ellipse(s)

**-g**  
Add grid lines

Add grid lines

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

**map**=*name* **\[required\]**  
Input map

input vector layer

**layer**=*string*  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**x**=*name* **\[required\]**  
Name of x column

Name of the column with x values

**y**=*name* **\[required\]**  
Name of y column

Name of the column with y values

**type**=*string*  
Plot type

Type of plot (scatter, density)

Options: *scatter, density*

Default: *scatter*

**output**=*name*  
Name of the output file (extension decides format)

Name of the output file. The format is determined by the file extension.

**plot_dimensions**=*string*  
Plot dimensions (width,height)

Dimensions (width,height) of the figure in inches

Default: *6.4,4.8*

**dpi**=*integer*  
DPI

Resolution of plot in dpi's

Default: *100*

**title**=*string*  
Plot title

The title of the plot

**fontsize**=*float*  
Font size

The basis font size. Defaults to the Matplotlib/style default.

**style**=*string*  
Matplotlib style

Matplotlib style sheet, see https://matplotlib.org/stable/gallery/style_sheets/style_sheets_reference.html

**x_label**=*string*  
x-axis label

Label for the x-axis. If left empty, the name of the x column is used.

**y_label**=*string*  
y-axis label

Label for the y-axis. If left empty, the name of the y column is used.

**marker**=*string*  
Dot marker

Set dot marker (see https://matplotlib.org/stable/api/markers_api.html for options)

Default: *o*

**s**=*float*  
Marker size

Set marker size

**color**=*name*  
Dot color

Color of dots. Defaults to the Matplotlib/style default.

Default:

**rgbcolumn**=*name*  
RGB column

Column with RGB values defining the colors of the dots of the scatterplot

**bins**=*string*  
2D bins

The number of bins in x and y dimension. Density is expressed as the number of points falling within the x and y boundaries of a bin.

Default: *30,30*

**density_colormap**=*string*  
Density plot color map

Select the color map to be used for the density scatter plot

Options: *viridis, plasma, inferno, magma, cividis, Greys, Purples, Blues, Greens, Oranges, Reds, YlOrBr, YlOrRd, OrRd, PuRd, RdPu, BuPu, GnBu, PuBu, YlGnBu, PuBuGn, BuGn, YlGn*

Default: *viridis*

**trendline**=*string*  
Trendline

Plot trendline

Options: *linear, polynomial*

**degree**=*integer*  
Degree

Degree polynomial trendline

Default: *1*

**line_color**=*name*  
Color trendline

Color of the trendline. Defaults to the Matplotlib/style default.

Default:

**line_style**=*string*  
Line style trendline

Line style trendline

Default: *--*

**line_width**=*float*  
trendline width

Line width of the trendline. Defaults to the Matplotlib default.

**n**=*string*  
standard deviations

Draw the covariance confidence ellipse(s) with radius of n standard deviations.

Default: *2*

**ellipse_color**=*name*  
Ellipse color

Color of the ellipse

Default: *red*

**ellipse_alpha**=*float*  
Opacity ellipse fill.

Opacity of the fill color of the ellipse.

Options: *0-1*

Default: *0.1*

**ellipse_edge_style**=*string*  
Ellipse edge style

Line style of the ellipse

Default: *-*

**ellipse_edge_width**=*float*  
Ellipse edge width

Width of the ellipse edge

Default: *1.5*

**groups**=*name*  
Column grouping the features in categories

Column with categories. If selected, a separate ellipse will be drawn for each group/category

**groups_rgb**=*name*  
RGB column for ellipse categories

Column with RGB values per category. These will be used to define the color of the ellipse.

**ellipse_legend**=*string*  
legend for ellipses

Print the legend for the ellipses (only for if ellipses for groups are drawn)

Options: *yes, no*

Default: *yes*

**quadrants**=*string*  
quadrants

Print the mean or median on x and y-axis

Options: *mean, median*

**quandrant_linecolor**=*name*  
Line color

Color of the lines making up the quadrants. Defaults to the Matplotlib default.

Default:

**quandrant_linewidth**=*float*  
quandrant line width

Line width of the lines dividing the points in four quadrants. Defaults to the Matplotlib default.

**x_axis_limits**=*string*  
X axis range (min,max)

Set the X axis range to be displayed

**y_axis_limits**=*string*  
Y axis range (min,max)

Set the Y axis range to be displayed

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#example-1" class="toc">Example 1</a>
  - <a href="#example-2" class="toc">Example 2</a>
  - <a href="#example-3" class="toc">Example 3</a>
  - <a href="#example-4" class="toc">Example 4</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.scatterplot* draws a scatterplot of the value in one column against the values in another column. There are a few layout options, including the option to set the color of the dots, the color, line type, and width of the trend line, and the font size of the axis and tic labels.

Instead of a fixed color, dots can be colored using colors from a user-defined column, or by the spatial density of nearby points, using the option `type=density`. The spatial density is computed by grouping the points in 2D bins. The number of bins along the x-axis and y-axis is user-defined. The user can select a color map from a list of sequential colormaps and perceptually uniform sequential colormaps. See the matplotlib [manual page](https://matplotlib.org/stable/users/explain/colors/colormaps.html) for details. Use the **-r** flag to reverse the order of the colors.

By default, the resulting plot is displayed on screen (default). However, the user can also save the plot to a file using the **file_name** option. The format is determined by the extension given by the user. So, if `file_name = outputfile.png`, the plot will be saved as a PNG file.

A linear or polynomial trend line with user-defined degrees can be drawn on top of the scatter/density plot. If this option is enables, the R2 and trend line equation are printed to the commmand line.

A confidence ellipse of the covariance of the two variables can be plotted on top of the scatterplot, following the method described [here](https://carstenschelp.github.io/2018/09/14/Plot_Confidence_Ellipse_001.html), and using the code described [here](https://matplotlib.org/stable/gallery/statistics/confidence_ellipse.html). The radius of the ellipse can be controlled by **n** which is the number of standard deviations (SD). The default is 2 SD, which results in an ellipse that encloses around 95% of the points. Optionally, separate confidence ellipses can be drawn for groups defined in the column **groups**. Groups can be assigned a random color, or a color based on the RGB colors in a user-defined column. Note, all records in the group should have the same color.

The user has the option to limit/expand the X-axis (**x_axis_limits**) and Y-axis (**y_axis_limits**). This can e.g., make it easier to compare different plots.

## <span id="examples">EXAMPLES</span>

### <span id="example-1">Example 1</span>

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

### <span id="example-2">Example 2</span>

Create a density scatter of the values from *pca_1* and *pca_2*. Add a red dashed polynomial trend line with degree 2.

<div class="code">

    v.scatterplot map=randompoints x=pca_1 y=pca_2 trendline=polynomial \
                  degree=2 line_color=red type=density bins=10,10

</div>

<div align="center" style="margin: 10px">

[<img src="v_scatterplot_02.png" data-border="0" alt=" Density scatterplot of pca_1 against pca_2" />](v_scatterplot_02.png)  
*Figure 2. Density scatterplot of pca_1 against pca_2. The dashed red line gives the polynomial trend line (R²=0.149)*

</div>

### <span id="example-3">Example 3</span>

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

### <span id="example-4">Example 4</span>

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

## <span id="see-also">SEE ALSO</span>

*[d.vect.colbp](https://grass.osgeo.org/grass-stable/manuals/addons/d.vect.colbp.html), [v.histogram](https://grass.osgeo.org/grass-stable/manuals/addons/v.histogram.html), [r.boxplot](https://grass.osgeo.org/grass-stable/manuals/addons/r.boxplot.html), [r.series.boxplot](https://grass.osgeo.org/grass-stable/manuals/addons/r.series.boxplot.html), [t.rast.boxplot](https://grass.osgeo.org/grass-stable/manuals/addons/t.rast.boxplot.html), [r.scatterplot](https://grass.osgeo.org/grass-stable/manuals/addons/r.scatterplot.html) [r3.scatterplot](https://grass.osgeo.org/grass-stable/manuals/addons/r3.scatterplot.html)*

## <span id="author">AUTHOR</span>

Paulo van Breugel Applied Geo-information Sciences HAS green academy, University of Applied Sciences

## SOURCE CODE

Available at: [v.scatterplot source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.scatterplot) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.scatterplot))

Latest change: Friday Oct 16 12:58:25 2026 in commit: c524e712cfc29ca626b9b8f5a881e46f1a5b206b

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
