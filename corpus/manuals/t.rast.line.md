<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.rast.line*** - Draws line plots of the raster maps in a space-time raster dataset

## KEYWORDS

[temporal](temporal.html), [display](topic_display.html), [raster](keywords.html#raster), [plot](keywords.html#plot), [line plot](keywords.html#line%20plot), [statistics](keywords.html#statistics)

## SYNOPSIS

<div id="name">

**t.rast.line**  

</div>

**t.rast.line --help**  

<div id="synopsis">

**t.rast.line** \[-**gl**\] **input**=*name* \[**where**=*sql_query*\] \[**zones**=*name*\] \[**output**=*name*\] \[**dpi**=*integer*\] \[**plot_dimensions**=*string*\] \[**error**=*string*\] \[**n**=*float*\] \[**rotate_labels**=*float*\] \[**y_label**=*string*\] \[**x_value**=*string*\] \[**style**=*string*\] \[**title**=*string*\] \[**fontsize**=*integer*\] \[**date_interval**=*string*\] \[**date_format**=*string*\] \[**y_axis_limits**=*string*\] \[**line_width**=*float*\] \[**line_color**=*name*\] \[**alpha**=*float*\] \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-g**  
Add grid lines

Add grid lines.

**-l**  
Legend

Select this if you want to plot the legend. This only works if a cover layer is provided.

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

**input**=*name* **\[required\]**  
Name of the input space time raster dataset

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword used in the temporal GIS framework

Example: start_time \> '2001-01-01 12:30:00'

**zones**=*name*  
Zonal raster

Categorical map with zones for which the trend lines need to be drawn.

**output**=*name*  
Name of output image file.

Name for output file

**dpi**=*integer*  
DPI

Plot resolution in DPI.

**plot_dimensions**=*string*  
Plot dimensions (width,height)

Dimensions (width,height) of the figure in inches.

**error**=*string*  
error bar

Error bar to indicate the error or uncertainty per category. Options are error bar in standard deviations (sd) or standard error (se). Leave empty to ommit the error bar.

Options: *sd, se*

**n**=*float*  
multiply sd/se

Width of error bar in terms of number of standard error or standard deviation.

**rotate_labels**=*float*  
Rotate labels x-axis

Rotate labels (degrees).

Options: *-90-90*

**y_label**=*string*  
y-axis label

Define the title on the y-axis

**x_value**=*string*  
date points

For maps with time intervals, choose to use the start date, end date or date in between these two (default) as x-values.

Options: *start, end, mid*

Default: *mid*

**style**=*string*  
Matplotlib style

Matplotlib style sheet, see https://matplotlib.org/stable/gallery/style_sheets/style_sheets_reference.html

**title**=*string*  
Plot title

The title of the plot. If left empty, no title is drawn.

**fontsize**=*integer*  
Font size

Font size of labels.

**date_interval**=*string*  
Date interval

Set interval for plotting of the dates/times

Options: *year, month, week, day, hour, minute*

**date_format**=*string*  
Date format

Set date format (see https://strftime.org/ for options).

**y_axis_limits**=*string*  
Set value range y-axis

Set the min and max value of y-axis.

**line_width**=*float*  
Line width

The width of the line(s). Defaults to the Matplotlib default.

**line_color**=*name*  
Line color

Color of the line. Defaults to the Matplotlib default. See manual page for color notation options. Cannot be used together with the zonal raster.

Default:

**alpha**=*float*  
Transparency of the error band.

Options: *0-1*

Default: *0.2*

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#note" class="toc">NOTE</a>
- <a href="#example" class="toc">EXAMPLE</a>
  - <a href="#example-1" class="toc">Example 1</a>
  - <a href="#example-2" class="toc">Example 2</a>
  - <a href="#example-3" class="toc">Example 3</a>
  - <a href="#example-4" class="toc">Example 4</a>
  - <a href="#example-5" class="toc">Example 5</a>
  - <a href="#example-6" class="toc">Example 6</a>
- <a href="#acknowledgements" class="toc">Acknowledgements</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*t.rast.line* draws trend lines of the average values of the input raster layers in a space-time raster dataset (strds). The trend line represents the average values of the current computational region. The user can optionally show an error bar for each trend line using the **error** option. The error bar can be based on the standard deviation (SD) or standard error (SE). The user can multiply the SD or SE to increase or decrease the width of the error band using the **n** option.

If a zonal raster map is provided, using the **zones** option, trend lines are plotted for each zone (category) in the zonal raster layer. The zonal raster should be a single, static integer raster map.

<div align="left" style="margin: 10px">

[<img src="t_rast_line_07.png" data-border="0" alt="Trend lines for three land cover categories of the FCover for the fraction of green vegetation cover for the period 2014-2019." />](t_rast_line_07.png)  
*Trend lines (average ± SD) for three land cover categories of the FCover for the fraction of green vegetation cover for the period 2014-2019.*

</div>

The function will plot all rasters in the strds. Alternatively, the user can select a subset of the raster layers using the WHERE conditions.

By default, the resulting plot is displayed on a new screen. However, the user can also save the plot to a file using the **output** option. The format is determined by the extension given by the user. So, if output = outputfile.png, the plot will be saved as a \*png\* file. The user can set the output size (in inches) and resolution (dpi).

There are a few plot format and layout options, including the option to plot grid lines and the legend, rotate the labels, change the font size of the labels, and change the date format.

If a zonal map is provided, the lines will take the colors of the categories on that map. If the zonal map does not have a color table, the lines will be assigned random colors.

The default format of the date-time labels on the x-axis depend on the temporal granularity of the data. This can be changed by the user using the **date_format** option. For a list of options, see the [Python strftime cheatsheet](https://strftime.org/).

The **where** options allows allows performing different selections of maps registered in the space-time datasets. For example, with *start_time \< '2020-01-01'* the time series is limited to all maps with a start time before the given date. For more details, see [this page](https://grass.osgeo.org/grass83/manuals/temporalintro.html#modules-to-process-space-time-raster-datasets) for more details.

## <span id="note">NOTE</span>

The user can specify the number of threads to be used with the **nprocs** parameter. However, note that parallelization does not work when the MASK is set. If speed is an issue, it is recommended to create a new zonal layer using, e.g., *r.mapcalc*, remove the MASK and use the newly created zonal layer.

The t.rast.line module operates on the raster array defined by the current region settings, not the original extent and resolution of the input map. See [g.region](https://grass.osgeo.org/grass-stable/manuals/r.univar.html) to understand the impact of the region settings on the calculations.

## <span id="example">EXAMPLE</span>

The next two examples use the North Carolina full (NC) and North Carolina Climate 2000-2012 data sets, which can be downloaded from ([this download page](https://grass.osgeo.org/download/data/#NorthCarolinaDataset)).

First step is to create temporal datasets *tempmean* and *precip_sum* for the rainfall and temperature time series respectively, as described in [this tutorial](https://ncsu-geoforall-lab.github.io/grass-temporal-workshop). These will serve as input for the examples below. The *landclass_96* raster layer in the PERMANENT mapset of the NC project (location) will be used as zonal map.

### <span id="example-1">Example 1</span>

Plot the tempmean time series. Note that you can speed up the process considerably by making use of the cores and threads of your computer. You can set the number of threads to be used with the **nprocs** option.

<div class="code">

    g.region raster=2000_01_tempmean
    t.rast.line input=tempmean nprocs=10

</div>

<div align="center" style="margin: 10px">

![](t_rast_line_01.png)

</div>

### <span id="example-2">Example 2</span>

Plot the rainfall time series. Set the color of the line to green, and choose the option to plot an error band based on the *standard deviation* using the **error** option.

<div class="code">

    t.rast.line input=precip_sum error=sd line_color=0:128:0:255 nprocs=10

</div>

<div align="center" style="margin: 10px">

![](t_rast_line_02.png)

</div>

### <span id="example-3">Example 3</span>

Now, compare the temporal rainfall patterns in the inland Avery County and Brunswick County on the coast. Set the flag **-l** to include a legend.

<div class="code">

    # Create a zonal map
    echo "11 = 1 Avery
    19 = 2 Brunswick
    * = NULL" > recl.txt

    r.reclass input=boundary_county_500m output=comparison_counties rules=recl.txt

    t.rast.line -l input=tempmean zones=comparison_counties error=sd nprocs=10

</div>

<div align="center" style="margin: 10px">

![](t_rast_line_03.png)

</div>

Because the zonal map does not have a color table, the lines have a random color.

### <span id="example-4">Example 4</span>

If you want the colors of the trend lines to match the color of the zonal categories, make sure to define the category colors.

<div class="code">

    # Define colors
    echo "1 purple
    2 green"> color_rules.txt
    r.colors map=comparison_counties rules=color_rules.txt

    # Create the plot

    t.rast.line -l -g input=tempmean zones=comparison_counties error=sd nprocs=10

</div>

Whether this was the right color choice is debatable, but, the colors of the graph match those of the zones of the map. Note that with the **g** flag, vertical grid lines are drawn.

<div align="center" style="margin: 10px">

![](t_rast_line_04c.png)

</div>

### <span id="example-5">Example 5</span>

You can zoom in on a specific period using the **where** option. For example, to plot the trend line for the time period 01-01-2004 to 01-01-2010, you can use the following:

<div class="code">

    t.rast.line -l -g input=tempmean zones=comparison_counties error=sd nprocs=10 \
        where="start_time > '2004-01-01  00:00:00' AND start_time < '2010-01-01'"

</div>

When using greater than (\>), the date alone is not enough, also also the time needs to be set explicitly. This is not needed when using smaller than (\<).

<div align="center" style="margin: 10px">

![](t_rast_line_05.png)

</div>

### <span id="example-6">Example 6</span>

If you want to create and compare two plots, it might be useful to force both to use a specific scale by using the **y_axis_limits** parameter and the same y-axis label by using the **y_label** parameter.

<div class="code">

    t.rast.line -l -g input=tempmean \
        zones=comparison_counties error=sd nprocs=10 \
        y_axis_limits=-10,40 y_label="mean temperature"

</div>

<div align="center" style="margin: 10px">

![](t_rast_line_06.png)

</div>

## <span id="acknowledgements">Acknowledgements</span>

This work was carried out within the framework of the <a href="https://savethetiger.nl/" target="_blank">Save the Tiger, Save the Grassland, Save the Water</a> project by the <a href="https://www.has.nl/en/has-research/research-groups/innovative-bio-monitoring-research-group" target="_blank">Innovative Bio-Monitoring research group</a> of the HAS University of Applied Sciences.

## <span id="see-also">SEE ALSO</span>

*[r.boxplot](https://grass.osgeo.org/grass-stable/manuals/addons/t.rast.boxplot.html), [r.boxplot](https://grass.osgeo.org/grass-stable/manuals/addons/r.boxplot.html), [r.series.boxplot](https://grass.osgeo.org/grass-stable/manuals/addons/r.series.boxplot.html), [d.vect.colbp](https://grass.osgeo.org/grass-stable/manuals/addons/d.vect.colbp.html), [r.scatterplot](https://grass.osgeo.org/grass-stable/manuals/addons/r.scatterplot.html), [r.stats.zonal](https://grass.osgeo.org/grass-stable/manuals/r.stats.zonal.html),*

## <span id="author">AUTHOR</span>

[Paulo van Breugel](https://ecodiv.earth), [HAS green academy](https://has.nl), [Innovative Biomonitoring research group](https://www.has.nl/en/research/professorships/innovative-bio-monitoring-professorship/), [Climate-robust Landscapes research group](https://www.has.nl/en/research/professorships/climate-robust-landscapes-professorship/)

## SOURCE CODE

Available at: [t.rast.line source code](https://github.com/OSGeo/grass-addons/tree/src/temporal/t.rast.line) ([history](https://github.com/OSGeo/grass-addons/commits/src/temporal/t.rast.line))

Latest change: Sunday Aug 02 19:20:49 2026 in commit: 90b2b6dd8a29f7693b01ab3d666afdafa6d1304a

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
