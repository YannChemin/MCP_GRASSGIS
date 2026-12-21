<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.boxplot*** - Draws a boxplot of values from a specified attribute column in a vector dataset, with an optional grouping based on categories in another column.

## KEYWORDS

[display](display.html), [vector](topic_vector.html), [plot](keywords.html#plot), [histogram](keywords.html#histogram), [boxplot](keywords.html#boxplot)

## SYNOPSIS

<div id="name">

**v.boxplot**  

</div>

**v.boxplot --help**  

<div id="synopsis">

**v.boxplot** \[-**hnrgo**\] **map**=*name* \[**layer**=*string*\] **column**=*name* \[**group_by**=*name*\] \[**where**=*sql_query*\] \[**output**=*name*\] \[**plot_dimensions**=*string*\] \[**dpi**=*integer*\] \[**fontsize**=*integer*\] \[**title**=*string*\] \[**order**=*string*\] \[**style**=*string*\] \[**axis_limits**=*string*\] \[**box_color**=*name*\] \[**box_bordercolor**=*name*\] \[**box_width**=*float*\] \[**box_linewidth**=*float*\] \[**whisker_linewidth**=*float*\] \[**median_linewidth**=*float*\] \[**median_color**=*name*\] \[**flier_marker**=*string*\] \[**flier_size**=*float*\] \[**flier_color**=*name*\] \[**map_outliers**=*name*\] \[**overlap_basis**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-h**  
horizontal boxplot(s)

Draw the boxplot horizontal

**-n**  
notch

Draw boxplot(s) with notch

**-r**  
Rotate labels

rotate x-axis labels

**-g**  
Add grid lines

Add grid lines

**-o**  
Include outliers

Draw boxplot(s) with outliers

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
Name of vector map

Or data source for direct OGR access

**layer**=*string*  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**column**=*name* **\[required\]**  
Attribute column value to be plotted

**group_by**=*name*  
Attribute column with categories to group the data by

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

**output**=*name*  
Name of output image file

Name for output file

**plot_dimensions**=*string*  
Plot dimensions

Dimensions (width,height) of the figure in inches

**dpi**=*integer*  
DPI

resolution of plot

Default: *100*

**fontsize**=*integer*  
Font size

Default font size

**title**=*string*  
Plot title

The title of the plot. If left empty, no title is drawn.

**order**=*string*  
Sort boxplots

Sort boxplots based on their median values

Options: *descending, ascending*

**style**=*string*  
Matplotlib style

Matplotlib style sheet, see https://matplotlib.org/stable/gallery/style_sheets/style_sheets_reference.html

**axis_limits**=*string*  
Limit value axis \[min,max\]

min and max value of y-axis, or x-axis if -h flag is set)

**box_color**=*name*  
Color of the boxplots

Fill color of the boxplots. Unset leaves the boxes unfilled (Matplotlib default).

Default:

**box_bordercolor**=*name*  
Color of the borders of the boxplots

Color of the borderlines of the boxplots. Defaults to the Matplotlib default.

Default:

**box_width**=*float*  
Boxplot width

The width of the boxplots (0,1\]). Defaults to the Matplotlib default.

Options: *0.1-1*

**box_linewidth**=*float*  
Boxplot line width

Width of the boxplot border lines. Defaults to the Matplotlib default.

**whisker_linewidth**=*float*  
Whisker line width

Width of the whisker and cap lines. Defaults to the Matplotlib default.

**median_linewidth**=*float*  
Median line width

width of the boxplot median line. Defaults to the Matplotlib default.

**median_color**=*name*  
Color of the boxplot median line

Color of median. Defaults to the Matplotlib default.

Default:

**flier_marker**=*string*  
Flier marker

Set flier marker (see https://matplotlib.org/stable/api/markers_api.html for options)

Default: *o*

**flier_size**=*float*  
Flier size

Set the flier size. Defaults to the Matplotlib default.

**flier_color**=*name*  
Flier color

Set the flier color. Defaults to the Matplotlib default.

Default:

**map_outliers**=*name*  
Vector map with the outliers

Create a vector map with the outlier features, classified by how many other groups they overlap with (n_overlap), on which side and how far they lie from their own group (side, iqr_dist), with matching colors in a GRASSRGB column.

**overlap_basis**=*string*  
Overlap basis

Range of the other groups an outlier is checked against to count overlaps: whisker (within the other group's whiskers/fences) or box (within its interquartile box)

Options: *whisker, box*

Default: *whisker*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#appearance" class="toc">appearance</a>
  - <a href="#outlier-map" class="toc">Outlier map</a>
- <a href="#note" class="toc">NOTE</a>
- <a href="#example" class="toc">EXAMPLE</a>
  - <a href="#example-1" class="toc">Example 1</a>
  - <a href="#example-2" class="toc">Example 2</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The *v.boxplot* module draws a boxplot of the values in a vector **map** attribute **column**. Users can use the **where** option to select a subset of the attribute table. Values in the column can also be grouped according to the categories in another column (**group_by**), creating separate boxplots for each group.

### <span id="appearance">appearance</span>

Options to customize the appearance of the plot include rotating the plot and x-axis labels, adding notches, removing outliers, and defining the colors of various boxplot components. By default, the resulting plot is displayed on the screen. However, users can save the plot to a file by specifying the desired width, height, and resolution. The format of the saved file is determined by the provided file extension. For example, if `plot_output = outputfile.png`, the plot will be saved as a PNG file.

### <span id="outlier-map">Outlier map</span>

Setting outliers_map creates a vector map with only features whose column value is a boxplot outlier. With group_by, outliers are computed separately per group. The output keeps the original attributes and adds:

- side: `low` or `high` outlier.
- iqr_dist: signed distance beyond the relevant fence, in IQR units.
- n_overlap: number of other groups whose value range contains the outlier.
- GRASSRGB: color string; high outliers are red, low outliers blue. More exceptional values are darker and more saturated.

The overlap_basis defines the comparison range. With whisker, outliers are compared with other groups non-outlier range, between fences. With box, they are only compared with other groups interquartile range, Q1-Q3.

## <span id="note">NOTE</span>

The outlier map is created in addition to the plot; both are derived from the same selection, so the exported outliers always match those shown in the figure. If the selection contains no outliers, the map is not created and a warning is issued.

## <span id="example">EXAMPLE</span>

### <span id="example-1">Example 1</span>

Use the vector layer `schools_wake` from the [NC sample dataset](https://grass.osgeo.org/download/data/) to create boxplots of the core capacity of schools in Wake County, North Carolina. Use the **Where** clause to exclude all records with no data. Use the **-o** flag to draw outliers.

<div class="code">

    v.boxplot -n -o map=schools_wake column=CORECAPACI where="CORECAPACI >0"

</div>

<div align="center" style="margin: 10px">

[<img src="v_boxplot_01.png" data-border="0" alt="v.boxplot: Boxplot of core capacity of schools in Wake County." />](v_boxplot_01.png)  
*Figure 1: Boxplot of core capacity of schools in Wake County.*

</div>

### <span id="example-2">Example 2</span>

Use the vector layer `schools_wake` from the [NC sample dataset](https://grass.osgeo.org/download/data/) to create boxplots of the core capacity of the schools in Wake County, North Carolina, grouped by city. Use the **Where** clause to exclude all records with missing data. Use the **-o** flag to draw outliers.

<div class="code">

    v.boxplot -h -o map=schools_wake column=CORECAPACI where="CORECAPACI >0" group_by=ADDRCITY order=ascending

</div>

<div align="center" style="margin: 10px">

[<img src="v_boxplot_02.png" data-border="0" alt="v.boxplot: Boxplot of core capacity of schools in Wake County, grouped by city" />](v_boxplot_02.png)  
*Figure 2: Boxplot of core capacity of schools in Wake County, grouped by city.*

</div>

## <span id="see-also">SEE ALSO</span>

*[v.scatterplot](https://grass.osgeo.org/grass-stable/manuals/addons/v.scatterplot.html), [v.histogram](https://grass.osgeo.org/grass-stable/manuals/addons/v.histogram.html), [r.boxplot](https://grass.osgeo.org/grass-stable/manuals/addons/r.boxplot.html), [r.series.boxplot](https://grass.osgeo.org/grass-stable/manuals/addons/r.series.boxplot.html), [t.rast.boxplot](https://grass.osgeo.org/grass-stable/manuals/addons/t.rast.boxplot.html), [r.scatterplot](https://grass.osgeo.org/grass-stable/manuals/addons/r.scatterplot.html) [r3.scatterplot](https://grass.osgeo.org/grass-stable/manuals/addons/r3.scatterplot.html)*

## <span id="author">AUTHOR</span>

[Paulo van Breugel](https://ecodiv.earth), [HAS green academy](https://has.nl), [Innovative Biomonitoring research group](https://www.has.nl/en/research/professorships/innovative-bio-monitoring-professorship/), [Climate-robust Landscapes research group](https://www.has.nl/en/research/professorships/climate-robust-landscapes-professorship/)

## SOURCE CODE

Available at: [v.boxplot source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.boxplot) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.boxplot))

Latest change: Sunday Aug 02 19:20:49 2026 in commit: 90b2b6dd8a29f7693b01ab3d666afdafa6d1304a

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
