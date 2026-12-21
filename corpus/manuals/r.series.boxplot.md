<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.series.boxplot*** - Draws the boxplot of raster values of a series of input rasters.

## KEYWORDS

[display](display.html), [raster](topic_raster.html), [plot](keywords.html#plot), [boxplot](keywords.html#boxplot), [statistics](keywords.html#statistics)

## SYNOPSIS

<div id="name">

**r.series.boxplot**  

</div>

**r.series.boxplot --help**  

<div id="synopsis">

**r.series.boxplot** \[-**onhg**\] **map**=*name*\[,*name*,...\] \[**output**=*file name*\] \[**plot_dimensions**=*string*\] \[**dpi**=*integer*\] \[**range**=*float*\] \[**text_labels**=*string*\] \[**rotate_labels**=*float*\] \[**box_width**=*float*\] \[**title**=*string*\] \[**style**=*string*\] \[**box_color**=*name*\] \[**box_linewidth**=*float*\] \[**median_linewidth**=*float*\] \[**median_color**=*name*\] \[**whisker_linewidth**=*float*\] \[**fontsize**=*integer*\] \[**flier_marker**=*string*\] \[**flier_size**=*string*\] \[**flier_color**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-o**  
Include outliers

Draw boxplot(s) with outliers

**-n**  
Draw the notch

Draw boxplot(s) with notch

**-h**  
Horizontal boxplot(s)

Draw the boxplot horizontal

**-g**  
grid lines

add grid lines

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

**map**=*name\[,*name*,...\]* **\[required\]**  
input raster

**output**=*file name*  
Name of output image file

Name for output file

**plot_dimensions**=*string*  
Plot dimensions (width,height)

Dimensions (width,height) of the figure in inches

**dpi**=*integer*  
DPI

Set the resolution of plot

**range**=*float*  
Range (value \> 0)

This determines how far the plot whiskers extend out from the box. If range is positive, the whiskers extend to the most extreme data point which is no more than range times the interquartile range from the box. A value of zero causes the whiskers to extend to the data extremes.

Default: *1.5*

**text_labels**=*string*  
Boxplot text labels

Give labels of the boxplots (comma separated). If you leave this empty, the raster layer names will be used as labels.

**rotate_labels**=*float*  
Rotate labels (degrees)

Rotate labels (degrees)

Options: *-90-90*

**box_width**=*float*  
Set boxplot width

The width of the boxplots (0,1\])

**title**=*string*  
Plot title

The title of the plot. If left empty, no title is drawn.

**style**=*string*  
Matplotlib style

Matplotlib style sheet, see https://matplotlib.org/stable/gallery/style_sheets/style_sheets_reference.html

**box_color**=*name*  
Boxplot color

Color of the boxplots. See manual page for color notation options.

Default: *black*

**box_linewidth**=*float*  
Boxplot line width

Width of the boxplot border lines. Defaults to the Matplotlib default.

**median_linewidth**=*float*  
Median line width

Width of the boxplot median line. Defaults to the Matplotlib default.

**median_color**=*name*  
Median line color

Color of the boxplot median line. If left empty, a contrasting color is chosen automatically based on the box color.

Default:

**whisker_linewidth**=*float*  
Whisker line width

Width of the whisker and cap lines. Defaults to the Matplotlib default.

**fontsize**=*integer*  
Font size

Default font size

**flier_marker**=*string*  
Flier marker

Set flier marker (see https://matplotlib.org/stable/api/markers_api.html for options)

**flier_size**=*string*  
Flier size

Set flier size

**flier_color**=*name*  
Flier color

Set flier color

Default: *black*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#note" class="toc">NOTE</a>
- <a href="#example" class="toc">EXAMPLE</a>
  - <a href="#example-1" class="toc">Example 1</a>
  - <a href="#example-2" class="toc">Example 2</a>
  - <a href="#example-3" class="toc">Example 3</a>
- <a href="#acknowledgements" class="toc">Acknowledgements</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.seriesboxplot* draws boxplots of series of input raster layers. It can be used to display both temporal patterns and spatial variation.

The whiskers of the boxplots extend to the most extreme data point, which is no more than **range** ✕ the interquartile range (iqr) from the box. By default, a **range** of 1.5 is used, but the user can change this. Note that range values need to be larger than 0. By default, outliers are not included in the plot. Set the -o flag to include them in the plot.

There are a few layout options, including the option to rotate the plot and the x-axis labels, print the boxplot(s) with notches, and define the color of the boxplots.

By default, the raster names are used as labels, but the user can explicitly define the labels (example 3 below). The number of labels need to be the same as the number of input raster layers.

By default, the resulting plot is displayed on screen. However, the user can also save the plot to file using the **output** option. The format is determined by the extension given by the user. So, if **output = outputfile.png**, the plot will be saved as a PNG file. The user can set the output size (in inches) and resolution (dpi) of the output image.

## <span id="note">NOTE</span>

If you work with a large number of raster layers, of if the raster layers are very large, try to avoid setting the range value very low, as that may result in a massive number of outliers, slowing down the computations and rendering of the plot.

## <span id="example">EXAMPLE</span>

The examples use the North Carolina full dataset, which you can download from <a href="https://grass.osgeo.org/download/data/#NorthCarolinaDataset" target="_blank">here</a>.

### <span id="example-1">Example 1</span>

Three landsat layers are provided as input. In addition, plot dimensions are set to 12 inch wide, 6 inch height.

<div class="code">

    r.series.boxplot plot_dimensions=12,6 \
    map=lsat7_2002_10,lsat7_2002_20,lsat7_2002_30,lsat7_2002_40,lsat7_2002_50

</div>

<div align="center" style="margin: 10px">

![](r_series_boxplot_1.png)

</div>

### <span id="example-2">Example 2</span>

The example below uses the same layers as input. In addition, it defines the colors for the boxplots, rotates the labels and sets the fontsize to 14.

<div class="code">

    r.series.boxplot plot_dimensions=12,6 \
    map=lsat7_2002_10,lsat7_2002_20,lsat7_2002_30,lsat7_2002_40,lsat7_2002_50 \
    box_color=green rotate_labels=90 fontsize=14

</div>

See <a href="https://matplotlib.org/stable/tutorials/colors/colors.html" target="_blank">here</a> for the different formats in which colors can be specified.

<div align="center" style="margin: 10px">

![](r_series_boxplot_2.png)

</div>

### <span id="example-3">Example 3</span>

Same example as above, but this time, the outliers are plotted as well (in blue). And the labels are explicitly defined.

<div class="code">

    r.series.boxplot -o plot_dimensions=12,6 rotate_labels=45 fontsize=14 \
    map=lsat7_2002_10,lsat7_2002_20,lsat7_2002_30,lsat7_2002_40,lsat7_2002_50 \
    flier_color=blue box_color=green \
    text_labels="2002 10,2002 20,2002 30,2002 40,2002 50"

</div>

<div align="center" style="margin: 10px">

![](r_series_boxplot_3.png)

</div>

## <span id="acknowledgements">Acknowledgements</span>

This work was carried in the framework of the <a href="https://savethetiger.nl/" target="_blank">Save the tiger, save the grassland, save the water</a> project by the <a href="https://www.has.nl/en/has-research/research-groups/innovative-bio-monitoring-research-group" target="_blank">Innovative Bio-Monitoring research group</a> of the HAS University of Applied Sciences.

## <span id="see-also">SEE ALSO</span>

*[r.boxplot](https://grass.osgeo.org/grass-stable/manuals/addons/r.boxplot.html), [d.vect.colbp](https://grass.osgeo.org/grass-stable/manuals/addons/d.vect.colbp.html), [r.scatterplot](https://grass.osgeo.org/grass-stable/manuals/addons/r.scatterplot.html), [r.stats.zonal](https://grass.osgeo.org/grass-stable/manuals/r.stats.zonal.html)*

## <span id="author">AUTHOR</span>

Paulo van Breugel  
Applied Geo-information Sciences  
[HAS University of Applied Sciences](https://www.hasuniversity.nl/)  

## SOURCE CODE

Available at: [r.series.boxplot source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.series.boxplot) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.series.boxplot))

Latest change: Sunday Aug 02 19:20:49 2026 in commit: 90b2b6dd8a29f7693b01ab3d666afdafa6d1304a

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
