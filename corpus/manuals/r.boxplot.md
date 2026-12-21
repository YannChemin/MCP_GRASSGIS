<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.boxplot*** - Draws the boxplot of raster values. Optionally, this is done per category of a zonal raster layer

## KEYWORDS

[display](display.html), [raster](topic_raster.html), [plot](keywords.html#plot), [boxplot](keywords.html#boxplot)

## SYNOPSIS

<div id="name">

**r.boxplot**  

</div>

**r.boxplot --help**  

<div id="synopsis">

**r.boxplot** \[-**onhsc**\] **map**=*name* \[**zones**=*name*\] \[**output**=*name*\] \[**plot_dimensions**=*string*\] \[**fontsize**=*integer*\] \[**dpi**=*integer*\] \[**map_outliers**=*string*\] \[**range**=*float*\] \[**raster_statistics**=*string*\[,*string*,...\]\] \[**order**=*string*\] \[**style**=*string*\] \[**rotate_labels**=*float*\] \[**raster_stat_color**=*name*\] \[**raster_stat_alpha**=*float*\] \[**box_color**=*name*\] \[**area_label**=*string*\] \[**box_width**=*float*\] \[**box_width_variable**=*string*\] \[**box_linewidth**=*float*\] \[**median_linewidth**=*float*\] \[**median_color**=*name*\] \[**whisker_linewidth**=*float*\] \[**flier_marker**=*string*\] \[**flier_size**=*string*\] \[**flier_color**=*name*\] \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-o**  
Include outliers

Draw boxplot(s) with outliers

**-n**  
Draw notches

Draw boxplot(s) with notch

**-h**  
Horizontal boxplot(s)

Draw the boxplot horizontal

**-s**  
Show category numbers

Show the category numbers of the zonal map

**-c**  
Zonal colors

Color boxploxs using the colors of the categories of the zonal raster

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
Name of raster map

**zones**=*name*  
Zonal raster

categorical map with zones

**output**=*name*  
Name of output image file

Name for output file

**plot_dimensions**=*string*  
Plot dimensions (width,height)

Dimensions (width,height) of the figure in inches

**fontsize**=*integer*  
Font size

Default font size

**dpi**=*integer*  
DPI

resolution of plot

**map_outliers**=*string*  
Name of outlier map

Create a vector point layer of outliers

**range**=*float*  
Range (value \> 0)

this determines how far the plot whiskers extend out from the box. If range is positive, the whiskers extend to the most extreme data point which is no more than range times the interquartile range from the box. A value of zero causes the whiskers to extend to the data extremes.

Default: *1.5*

**raster_statistics**=*string\[,*string*,...\]*  
Plot the raster median and IQR

Options: *median, IQR*

**order**=*string*  
Sort boxplots

Sort boxplots based on their median values

Options: *descending, ascending*

**style**=*string*  
Matplotlib style

Matplotlib style sheet, see https://matplotlib.org/stable/gallery/style_sheets/style_sheets_reference.html

**rotate_labels**=*float*  
Rotate labels

Rotate labels (degrees)

Options: *-90-90*

**raster_stat_color**=*name*  
Color of the raster IQR and median

Color of raster IQR and median.

Default:

**raster_stat_alpha**=*float*  
Transparency of the raster IQR band

Options: *0-1*

Default: *0.2*

**box_color**=*name*  
Color of the boxplots

Fill color of the boxplots. Unset leaves the boxes unfilled (Matplotlib default).

Default:

**area_label**=*string*  
Show the area above each boxplot

Options: *m2, ha, km2, acres, mi2*

**box_width**=*float*  
Boxplot width

The width of the boxplots (0,1\]).

Options: *0-1*

**box_width_variable**=*string*  
Set the width of the boxplots proportional to the area of the zones (linear) or the square root of the zones (sqrt).

Options: *linear, sqrt*

**box_linewidth**=*float*  
boxplot linewidth

The linewidth of the boxplots. Defaults to the Matplotlib default.

**median_linewidth**=*float*  
width of the boxplot median line. Defaults to the Matplotlib default.

**median_color**=*name*  
Color of the boxlot median line

Color of median. Defaults to the Matplotlib default.

Default:

**whisker_linewidth**=*float*  
Whisker and cap linewidth

The linewidth of the whiskers and caps. Defaults to the Matplotlib default.

**flier_marker**=*string*  
Flier marker

Set flier marker (see https://matplotlib.org/stable/api/markers_api.html for options)

Default: *o*

**flier_size**=*string*  
Flier size

Set the flier size. Defaults to the Matplotlib default.

**flier_color**=*name*  
Flier color

Set the flier color. Defaults to the Matplotlib default.

Default:

**nprocs**=*integer*  
Number of threads for parallel computing

Number of threads used by r.univar when computing notch statistics (requires -n).

Default: *1*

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

*r.boxplot* draws boxplots of the raster values of an input raster map. The user has the option to define a zonal (categorical) map. In that case, a boxplot will be drawn for each zone, using the values of the input raster that fall within that zone.

If there is a zonal map, the user can add a line and band to represent the median and interquartile range (IQR) of the input layer. Note that all values of the input raster (within the region's extent) are used to compute the median and IQR. If the zones of the zonal map cover only part of the region, the user can mask out the non-covered parts of the input map first by means of *r.mask*. That will result in an IQR and median representing the values that fall within the zones of the zonal map only. Otherwise, the computational region can be changed to fit the extent of the zonal map with *g.region*.

To visually account for differences in the total area covered by each zone, you can optionally scale the width of each boxplot proportionally to the area of its corresponding category using the **box_width_variable** parameter. This can be done linearly or using the square root of the area, depending on the selected mode (linear or sqrt). In addition, the user can opt to print the area of each zone above the boxplot.

By default, the resulting plot is displayed on screen. However, the user can also save the plot to file using the **output** option. The format is determined by the extension given by the user. So, if output = outputfile.png, the plot will be saved as a PNG file.

The whiskers extend to the most extreme data point, which is no more than **range** ✕ the IQR from the box. By default, a **range** of `1.5` is used, but the user can change this. Note that range values need to be larger than `0`.

By default, outliers are not included in the plot. Set the **-o** flag to include them in the plot. To also create a point vector map with the locations of the outliers, the user needs to provide the name of the output map using **map_outliers**.

There are a few layout options, including the option to rotate the plot and the x-axis labels, print the boxplot(s) with notches, sort the boxplot from low to high (ascending) or from high to low (descending) median, color the boxplots according to the corresponding categories of the zonal raster, set the type and color of the outliers, set the color and width of the median line(s), set the color and transparency of the raster's median line and IQR band, and set the width of the boxplots.

## <span id="note">NOTE</span>

The *r.boxplot* module operates on the raster array defined by the current region settings, not the original extent and resolution of the input map. See [g.region](https://grass.osgeo.org/grass-stable/manuals/r.univar.html) to understand the impact of the region settings on the calculations. To include outliers, the function converts the raster cell with outlier values to a point vector layer. This may take some time if there are a lot of outliers. So, if users are working with very large raster layers, they should be cautious to not set the **range** value too low as that may result in a huge number of outliers.

The zonal map needs to be an integer map. If it is not, the function will exit with the error message, 'The zonal raster must be of type CELL (integer)'.

If the **-c** flag is used, the **bxp_color** and **median_color** are ignored, even if set by the user. The option to color boxploxs using the colors of the zonal raster categories (**c** flag) only works if the zonal map contains a color table. If it does not, the function exits with the error message that 'The zonal map does not have a color table'. If the user thinks there is a color table, run *r.colors.out* and check if the categories are integers. If not, that is the problem. If they are all integers, you probably have caught a bug.

The module respects the mask (if set), and the region settings. This means you can quickly change the area for which to create a boxplot by simply changing the region and/or setting a (different) mask.

## <span id="example">EXAMPLE</span>

### <span id="example-1">Example 1</span>

Draw a boxplot of the values of the `elevation` layer from the [NC sample dataset](https://grass.osgeo.org/download/data/). Set the **-h** flag to print the boxplot horizontally. Set the plot dimensions to 7 inch wide, 1 inch high.

<div class="code">

    g.region raster=elevation
    r.boxplot -h map=elevation plot_dimensions="7,1" output="r_boxplot_01.png"

</div>

  

![](r_boxplot_01.png)  

### <span id="example-2">Example 2</span>

`elevation` layer per category from the `landclass96` layer from the same [NC sample dataset](https://grass.osgeo.org/download/data/). Use the **-r** flag to rotate the x-asis labels.

<div class="code">

    r.boxplot  map=elevation zone=landclass96 rotate_labels=90 output="r_boxplot_02.png"

</div>

  

![](r_boxplot_02.png)  

### <span id="example-3">Example 3</span>

Draw boxplots of the values of the `elevation` layer per category from the `landclass96` layer from the same [NC sample dataset](https://grass.osgeo.org/download/data/). Set the **-o** flag to include outliers. Use **bx_sort=ascending** to order the boxplots from low to high median. Provide a name for the outlier map to save the outlier locations as a point vector map.

<div class="code">

    r.boxplot -o map=elevation zones=landclass96 order=ascending output="r_boxplot_03.png" map_outliers="outliers"

</div>

  

![](r_boxplot_03.png)  

Below, part of the `landclass96` raster map is shown, with the vector point layer with location of outliers on top. Curiously, for some lakes, only part of the raster cells are outliers.

![](r_boxplot_map_03.png)  

### <span id="example-4">Example 4</span>

Draw boxplots of the values of the `elevation` layer per category from the `landclass96` layer from the same [NC sample dataset](https://grass.osgeo.org/download/data/). Set the **-c** flag to color the boxplots, use **bx_sort=ascending** to order the boxplots from low to high median, and set the font size to 11.

<div class="code">

    r.boxplot -c map=elevation zones=landclass96 order=ascending fontsize=11 output="r_boxplot_04.png"

</div>

  

### <span id="example-5">Example 5</span>

To make it easier to compare the elevation distribution across the different land classes, you can plot a line and band representing the median and interquartile range of the whole raster layer.

<div class="code">

    r.boxplot -c map=elevation zones=landclass96 raster_statistics=median,IQR

</div>

  

Note, if the zones of your zonal map do not cover the entire area, you may want to use *r.mask* to mask out the non-covered parts of the input map, or alternatively, create a new input raster with only values within the zones of the zonal layer.

![](r_boxplot_05.png)  

### <span id="example-6">Example 6</span>

To visualize the differences in surface area per land use category, you can set the width of the boxplots proportionally to the surface area or the square root of the surface area. The width of the largest zone is always set to the user-defined maximum (specified by **bxp_width**), and all other box widths are scaled relative to that.

<div class="code">

    r.boxplot -c map=elevation zones=landclass96 \
    raster_statistics=median,IQR box_width=1 box_width_variable="sqrt" \
    area_label="km2"

</div>

  

The code above also print the surface area of each zone above the corresponding boxplot in square kilometers.

![](r_boxplot_06.png)  

## <span id="acknowledgements">Acknowledgements</span>

This work was carried in the framework of the <a href="https://savethetiger.nl/" target="_blank">Save the tiger, save the grassland, save the water</a> project by the <a href="https://www.has.nl/en/has-research/research-groups/innovative-bio-monitoring-research-group" target="_blank">Innovative Bio-Monitoring research group</a>.

## <span id="see-also">SEE ALSO</span>

*[r.scatterplot](https://grass.osgeo.org/grass-stable/manuals/addons/r.scatterplot.html), [r.stats.zonal](https://grass.osgeo.org/grass-stable/manuals/r.stats.zonal.html), [v.boxplot](https://grass.osgeo.org/grass-stable/manuals/addons/v.boxplot.html)*

## <span id="author">AUTHOR</span>

[Paulo van Breugel](https://ecodiv.earth), [HAS green academy](https://has.nl), [Innovative Biomonitoring research group](https://www.has.nl/en/research/professorships/innovative-bio-monitoring-professorship/), [Climate-robust Landscapes research group](https://www.has.nl/en/research/professorships/climate-robust-landscapes-professorship/)

## SOURCE CODE

Available at: [r.boxplot source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.boxplot) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.boxplot))

Latest change: Sunday Aug 02 23:13:26 2026 in commit: 05c669b08c5919b569f567df48f4a506843d5b60

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
