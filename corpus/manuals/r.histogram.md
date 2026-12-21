<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.histogram*** - Draws a histogram of raster values.

## KEYWORDS

[display](display.html), [raster](topic_raster.html), [plot](keywords.html#plot), [histogram](keywords.html#histogram)

## SYNOPSIS

<div id="name">

**r.histogram**  

</div>

**r.histogram --help**  

<div id="synopsis">

**r.histogram** \[-**hgc**\] **map**=*name* **bins**=*integer* **frequency**=*string* \[**output**=*name*\] \[**plot_dimensions**=*string*\] \[**fontsize**=*integer*\] \[**dpi**=*integer*\] \[**style**=*string*\] \[**title**=*string*\] \[**x_label**=*string*\] \[**y_label**=*string*\] \[**background_color**=*string*\] \[**rotate_labels**=*float*\] \[**axis_limits**=*string*\] \[**color**=*name*\] \[**border_color**=*name*\] \[**border_width**=*float*\] \[**rwidth**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-h**  
Horizontal histogram

Draw the histogram horizontally.

**-g**  
Add grid lines

Add grid lines along the count axis.

**-c**  
Raster colors

Fill bars with the colors of the input raster color table.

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
Input raster

Raster map whose non-NULL values are plotted.

**bins**=*integer* **\[required\]**  
Number of bins

Number of equal-width histogram bins.

Default: *30*

**frequency**=*string* **\[required\]**  
Frequency measure

Express histogram frequency as cell count or percentage of non-NULL cells.

Options: *count, percent*

Default: *count*

**output**=*name*  
Name of output image file

Name for output file

**plot_dimensions**=*string*  
Plot dimensions (width,height)

Dimensions (width,height) of the figure in inches.

**fontsize**=*integer*  
Font size

Default font size.

**dpi**=*integer*  
DPI

Resolution of the plot in dots per inch.

**style**=*string*  
Matplotlib style

Name of a built-in Matplotlib style (see https://matplotlib.org/stable/gallery/style_sheets/style_sheets_reference.html), or the path to a custom .mplstyle file (see https://matplotlib.org/stable/tutorials/introductory/customizing.html#defining-your-own-style).

**title**=*string*  
Plot title

Optional title above the plot.

**x_label**=*string*  
X-axis label

Label of the horizontal axis. Defaults to the raster name or cell count, depending on orientation.

**y_label**=*string*  
Y-axis label

Label of the vertical axis. Defaults to the frequency measure or raster name, depending on orientation.

**background_color**=*string*  
Background color

Color of the figure and plotting area. Use "transparent" for a transparent background.

**rotate_labels**=*float*  
Rotate labels

Rotate value-axis labels (degrees).

Options: *-90-90*

**axis_limits**=*string*  
Limit value axis (min,max)

Minimum and maximum of the value axis.

**color**=*name*  
Color of the bars

Fill color of the histogram bars. Defaults to the style palette. See manual for color notation.

Default:

**border_color**=*name*  
Color of the bar borders

Color of the histogram bar borders. Defaults to the Matplotlib default.

Default:

**border_width**=*float*  
Border line width

Line width of the bar borders. Defaults to the Matplotlib default.

**rwidth**=*float*  
Relative bar width

Width of the bars as a fraction of the bin width (0,1\].

Options: *0-1*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.histogram* draws a histogram of the non-NULL values in an input raster map. The **bins** option sets the number of equal-width intervals. The height of each bar is the number of raster cells in that interval. Set **frequency=percent** to show each bin as a percentage of all non-NULL cells instead; the percentages across all bins sum to 100.

By default, the active Matplotlib style determines the bar color. A single **color** can be set using a color name, hexadecimal value, or `R:G:B` triplet. With the **-c** flag, every bar is assigned the input raster's color at the midpoint of that bin. This mirrors both continuous color ramps and discrete color tables. If both **-c** and **color** are given, **-c** takes precedence. The **border_color**, **border_width**, and relative bar width (**rwidth**) options control the remaining bar appearance.

The histogram can be drawn horizontally (**-h**), with grid lines along the count axis (**-g**), rotated value-axis labels (**rotate_labels**), an optional **title**, custom **x_label** and **y_label** axis labels, and limited value-axis bounds (**axis_limits**). A Matplotlib [style sheet](https://matplotlib.org/stable/gallery/style_sheets/style_sheets_reference.html) can be applied with the **style** option, for example `style=ggplot`. **style** also accepts the path to a custom [.mplstyle file](https://matplotlib.org/stable/tutorials/introductory/customizing.html#defining-your-own-style). The **background_color** option sets the background of both the figure and the plotting area. It accepts color names, hexadecimal values, and `R:G:B` triplets. Set `background_color=transparent` to create a transparent background in output formats that support transparency, such as PNG.

By default, the plot is displayed on screen. If **output** is given, the plot is written to that file. The file format is determined from its extension. The size (**plot_dimensions**, in inches), resolution (**dpi**), and **fontsize** can be set as well.

## <span id="notes">NOTES</span>

The histogram is computed over the current computational region and respects an active raster mask. When the current region, mask, or integer data type requires it, the module creates and removes a temporary floating-point raster. It does not modify the input map.

The histogram is computed with *r.stats*. Only the aggregated count for each bin is passed to Python, so memory use does not depend on the number of cells in the raster. Integer rasters are converted to a temporary floating-point raster to ensure that values are grouped into the requested number of equal-width bins instead of being reported as individual categories.

For a constant raster, the module draws one bar centered on the single raster value because multiple zero-width bins would overlap.

Matplotlib is required.

## <span id="examples">EXAMPLES</span>

The examples below use the data from the [Raleigh, North Carolina sample dataset](https://grass.osgeo.org/download/data/).

The first example draw a histogram of the `elevation` raster, setting the plot dimensions and DPI.

<div class="code">

    g.region raster=elevation
    r.histogram map=elevation plot_dimensions=5,4 \
      dpi=100 output=r_histogram_01.png

</div>

![Histogram of elevation values](r_histogram_01.png)

To change the appearance of the plot, you can tweak individual elements, but also apply a [matplotlib style](https://tonysyu.github.io/raw_content/matplotlib-style-gallery/gallery.html). Below, the ggplot style is used.

<div class="code">

    r.histogram map=elevation plot_dimensions=5,4 \
      dpi=100 frequency=percent style=ggplot \
      output=r_histogram_02.png

</div>

![Histogram of elevation values as percentages, using the ggplot style](r_histogram_02.png)

For a bit more colorfull result, we can draw the histogram with each bar colored based on the corresponding `elevation` raster color table. And we can express the frequencies as percentages.

<div class="code">

    r.histogram -c map=elevation plot_dimensions=5,4 \
      dpi=100 frequency=percent style=_mpl-gallery \
      output=r_histogram_03.png

</div>

![Histogram of elevation values with bars colored by the elevation color table](r_histogram_03.png)

And one last example, let's draw a horizontal histogram with a grid, a reduced relative bar width, and a dark background:

<div class="code">

    r.histogram -hg map=elevation plot_dimensions=5,4 \
      dpi=100  rwidth=0.9 style=ggplot \
      x_label="Number of cells" y_label="Elevation (m)" \
      output=r_histogram_04.png

</div>

![Horizontal histogram of elevation values with a grid and dark background](r_histogram_04.png)

## <span id="see-also">SEE ALSO</span>

*[d.histogram](https://grass.osgeo.org/grass-stable/manuals/d.histogram.html), [r.boxplot](https://grass.osgeo.org/grass-stable/manuals/addons/r.boxplot.html), [r.quantile](https://grass.osgeo.org/grass-stable/manuals/r.quantile.html), [r.stats](https://grass.osgeo.org/grass-stable/manuals/r.stats.html), [v.histogram](https://grass.osgeo.org/grass-stable/manuals/addons/v.histogram.html)*

## <span id="author">AUTHOR</span>

[Paulo van Breugel](https://ecodiv.earth), [HAS green academy](https://has.nl), [Innovative Biomonitoring research group](https://www.has.nl/en/research/professorships/innovative-biomonitoring-professorship/), [Climate-robust Landscapes research group](https://www.has.nl/en/research/professorships/climate-robust-landscapes-professorship/)

## SOURCE CODE

Available at: [r.histogram source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.histogram) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.histogram))

Latest change: Sunday Nov 15 16:37:32 2026 in commit: 989d36f487754ba0223e9214a79b012022dc4de2

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
