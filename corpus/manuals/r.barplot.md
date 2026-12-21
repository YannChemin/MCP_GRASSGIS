<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.barplot*** - Draws a barplot or piechart of a statistic per category of a zonal raster.

## KEYWORDS

[display](display.html), [raster](topic_raster.html), [plot](keywords.html#plot), [barplot](keywords.html#barplot), [piechart](keywords.html#piechart), [statistics](keywords.html#statistics)

## SYNOPSIS

<div id="name">

**r.barplot**  

</div>

**r.barplot --help**  

<div id="synopsis">

**r.barplot** \[-**hgnc**\] **zones**=*name* \[**map**=*name*\] **statistic**=*string* \[**unit**=*string*\] \[**output**=*name*\] \[**plot_dimensions**=*string*\] \[**dpi**=*integer*\] \[**order**=*string*\] \[**rotate_labels**=*float*\] \[**title**=*string*\] \[**y_label**=*string*\] \[**x_label**=*string*\] \[**fontsize**=*integer*\] \[**title_fontsize**=*integer*\] \[**font**=*string*\] \[**style**=*string*\] **plot_type**=*string* \[**color**=*name*\] \[**border_color**=*name*\] \[**border_width**=*float*\] \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-h**  
Horizontal barplot

Draw the bars horizontally (barplot only).

**-g**  
Add grid lines

Add grid lines (barplot only).

**-n**  
Show values

Print the value on top of each bar or in each pie wedge.

**-c**  
Zonal colors

Fill bars/wedges with the colors of the zonal raster categories.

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

**zones**=*name* **\[required\]**  
Zonal raster

Categorical (CELL) raster with the zones to summarize.

**map**=*name*  
Value raster

Value raster to summarize per zone. Required for sum, mean, minimum and maximum.

**statistic**=*string* **\[required\]**  
Statistic

Statistic to compute for each zone.

Options: *count, sum, mean, minimum, maximum*

Default: *count*

**unit**=*string*  
Unit (count only)

Reporting unit when statistic=count.

Options: *cells, percent, m2, ha, km2*

Default: *cells*

**output**=*name*  
Name of output image file

Name for output file

**plot_dimensions**=*string*  
Plot dimensions (width,height)

Dimensions (width,height) of the figure in inches.

**dpi**=*integer*  
DPI

Resolution of the plot in dots per inch.

**order**=*string*  
Sort order

Sort the bars/wedges by value.

Options: *ascending, descending*

**rotate_labels**=*float*  
Rotate labels (degrees)

Rotate the category labels (barplot only).

Options: *-90-90*

**title**=*string*  
Plot title

Optional title above the plot.

**y_label**=*string*  
Value axis label

Label of the value axis (barplot). Defaults to the statistic.

**x_label**=*string*  
Category axis label

Label of the category axis (barplot).

**fontsize**=*integer*  
Font size

Base font size.

Default: *10*

**title_fontsize**=*integer*  
Title font size

Font size of the title. Defaults to the base font size.

**font**=*string*  
Font family

Font family for all text (e.g. sans-serif, serif, DejaVu Sans).

**style**=*string*  
Matplotlib style

Matplotlib style sheet, see https://matplotlib.org/stable/gallery/style_sheets/style_sheets_reference.html

Options: *\_mpl-gallery, \_mpl-gallery-nogrid, bmh, classic, dark_background, fast, fivethirtyeight, ggplot, grayscale, seaborn-v0_8, seaborn-v0_8-bright, seaborn-v0_8-colorblind, seaborn-v0_8-dark, seaborn-v0_8-dark-palette, seaborn-v0_8-darkgrid, seaborn-v0_8-deep, seaborn-v0_8-muted, seaborn-v0_8-notebook, seaborn-v0_8-paper, seaborn-v0_8-pastel, seaborn-v0_8-poster, seaborn-v0_8-talk, seaborn-v0_8-ticks, seaborn-v0_8-white, seaborn-v0_8-whitegrid, Solarize_Light2, tableau-colorblind10*

**plot_type**=*string* **\[required\]**  
Plot type

Draw a barplot or a piechart.

Options: *bar, pie*

Default: *bar*

**color**=*name*  
Bar/wedge color

Fill color of the bars/wedges. Defaults to the style palette. See manual for color notation.

Default:

**border_color**=*name*  
Border color

Color of the bar/wedge borders. Defaults to the Matplotlib default.

Default:

**border_width**=*float*  
Border width

Line width of the bar/wedge borders. Defaults to the Matplotlib default.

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
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.barplot* draws a barplot or piechart summarizing a **zones** raster. For each category of the zonal map it computes a **statistic** and plots one bar or pie wedge per category.

The statistic can be the **count** of cells, the surface **area**, or a percentage (see the **unit** option). If a value raster is given with the **map** option, the statistic can instead be the **sum**, **mean**, **minimum** or **maximum** of the value raster per zone. For **count**, the cells counted are the non-null cells of the value raster within each zone; without a value raster, all cells of the zone are counted.

The **unit** option applies to *statistic=count* and sets the reporting unit: cell count (*cells*), *percent* of the total, or surface area in *m2*, *ha* or *km2*. Areas are derived from the current region resolution.

Set **plot_type=pie** to draw a piechart instead of a barplot. A piechart requires non-negative values and is most meaningful for additive statistics (count, area, sum).

By default the bars and wedges are colored with the active Matplotlib style palette. Set a single **color** to override this, or use the **-c** flag to color them with the category colors of the zonal map. Border **color** and **width** can be set separately.

Layout options include sorting the bars/wedges (**order**), drawing the barplot horizontally (**-h**), adding grid lines (**-g**), rotating the category labels (**rotate_labels**), and printing the values on the bars or wedges (**-n**). A **title**, base **fontsize**, **font** family and labels for the value axis (**y_label**) and category axis (**x_label**) can be set as well. Axis labels do not apply to a piechart.

The plot can be styled with a Matplotlib [style sheet](https://matplotlib.org/stable/gallery/style_sheets/style_sheets_reference.html) through the **style** option, e.g. *style=ggplot*.

By default the plot is shown on screen. If **output** is given, the plot is written to that file, with the format determined by the file extension (e.g. *output=plot.png*). The size (**plot_dimensions**, in inches) and resolution (**dpi**) of the image can be set.

## <span id="note">NOTE</span>

The statistics are computed over the current computational region and respect an active raster mask. Set the region to the zonal map before running the module if needed.

## <span id="example">EXAMPLE</span>

The examples use the North Carolina sample dataset.

### <span id="example-1">Example 1</span>

Barplot of the area (in hectares) of each land use category.

<div class="code">

    g.region raster=landclass96
    r.barplot zones=landclass96 statistic=count unit=ha output=r_barplot_01.png rotate_labels=45

</div>

![](r_barplot_01.png)  

### <span id="example-2">Example 2</span>

Piechart of the number of cells per land use category, using the colors of the zonal map.

<div class="code">

    r.barplot -c zones=landclass96 statistic=count plot_type=pie output=r_barplot_02.png

</div>

![](r_barplot_02.png)  

### <span id="example-3">Example 3</span>

Horizontal barplot of the mean elevation per land use category, sorted in descending order. The **style** option is used to style the plot to resemble the default *ggplot* appearance.

<div class="code">

    r.barplot -h zones=landclass96 map=elevation statistic=mean order=descending style=ggplot output=r_barplot_03.png

</div>

![](r_barplot_03.png)  

## <span id="see-also">SEE ALSO</span>

*[r.boxplot](https://grass.osgeo.org/grass-stable/manuals/addons/r.boxplot.html), [v.boxplot](https://grass.osgeo.org/grass-stable/manuals/addons/v.boxplot.html),[v.scatterplot](https://grass.osgeo.org/grass-stable/manuals/addons/v.scatterplot.html),[v.histogram](https://grass.osgeo.org/grass-stable/manuals/addons/v.histogram.html), [r.series.boxplot](https://grass.osgeo.org/grass-stable/manuals/addons/r.series.boxplot.html), [r.stats](https://grass.osgeo.org/grass-stable/manuals/r.stats.html), [r.univar](https://grass.osgeo.org/grass-stable/manuals/r.univar.html)*

## <span id="author">AUTHOR</span>

[Paulo van Breugel](https://ecodiv.earth), [HAS green academy](https://has.nl), [Innovative Biomonitoring research group](https://www.has.nl/en/research/professorships/innovative-bio-monitoring-professorship/), [Climate-robust Landscapes research group](https://www.has.nl/en/research/professorships/climate-robust-landscapes-professorship/)

## SOURCE CODE

Available at: [r.barplot source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.barplot) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.barplot))

Latest change: Tuesday Aug 04 19:36:14 2026 in commit: f37aa82e3d66c321e07ba5389ff3cdd4843fda29

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
