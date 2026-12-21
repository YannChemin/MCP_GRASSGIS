<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.histogram*** - Draws the histogram of values in a vector attribute column

## KEYWORDS

[display](display.html), [vector](topic_vector.html), [plot](keywords.html#plot), [histogram](keywords.html#histogram)

## SYNOPSIS

<div id="name">

**v.histogram**  

</div>

**v.histogram --help**  

<div id="synopsis">

**v.histogram** \[-**hrg**\] **map**=*name* \[**layer**=*string*\] **column**=*name* \[**where**=*sql_query*\] \[**bins**=*integer*\] **output**=*name* \[**plot_dimensions**=*string*\] \[**dpi**=*integer*\] \[**fontsize**=*integer*\] \[**style**=*string*\] \[**axis_limits**=*string*\] \[**color**=*name*\] \[**border_color**=*name*\] \[**border_width**=*float*\] \[**rwidth**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-h**  
Horizontal histogram

Draw the histogram horizontal

**-r**  
Rotate labels

Rotate the value-axis labels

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
Name of vector map

Or data source for direct OGR access

**layer**=*string*  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**column**=*name* **\[required\]**  
Attribute column to create histogram from

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

**bins**=*integer*  
Number of bins in histogram

Default: *30*

**output**=*name* **\[required\]**  
Name for graphic output file for plot (extension decides format, - for screen)

Name for output file

Default: *-*

**plot_dimensions**=*string*  
Plot dimensions

Dimensions (width,height) of the figure in inches

**dpi**=*integer*  
DPI

Resolution of plot

Default: *100*

**fontsize**=*integer*  
Font size

Default font size

Default: *10*

**style**=*string*  
Matplotlib style

Matplotlib style sheet, see https://matplotlib.org/stable/gallery/style_sheets/style_sheets_reference.html

**axis_limits**=*string*  
Limit value axis \[min,max\]

min and max value of the value axis (x-axis, or y-axis if -h flag is set)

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

Width of the bars as a fraction of the bin width (0.1,1\]

Options: *0.1-1*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#note" class="toc">NOTE</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.histogram* draws a histogram of the values in a vector map attribute column. Users can use the **where** option to only select a subset of the attribute table and can determine the number of **bins** (bars) used for the histogram. The **output** parameter determines whether the result is displayed on screen (default) or exported to a graphics file.

Options to customize the appearance of the plot include, among others, rotating the plot and x-axis labels, setting font size, and defining the colors of various plot components. The \*\*style\*\* option applies a Matplotlib \[style sheet\](https://matplotlib.org/stable/gallery/style_sheets/style_sheets_reference.html) to the plot, e.g. \*style=ggplot\*.

## <span id="note">NOTE</span>

This is a quick and dirty solution using basic matplotlib. In future, this should be integrated into the g.gui, possibly together with the raster histogram tool.

## <span id="example">EXAMPLE</span>

Show the histogram of median age values in the census block map:

<div class="code">

     v.histogram map=censusblk_swwake column=MEDIAN_AGE where="TOTAL_POP>0"

</div>

<img src="v_histogram.png" data-border="1" />  
Histogram of median age values in census blocks

## <span id="author">AUTHOR</span>

Moritz Lennert (original script)

Paulo van Breugel (added style sheet, plot and histogram format options)

## SOURCE CODE

Available at: [v.histogram source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.histogram) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.histogram))

Latest change: Wednesday Sep 30 02:05:52 2026 in commit: c9c0885192ac1674bdb2516c91c6e5e0d5396c0e

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
