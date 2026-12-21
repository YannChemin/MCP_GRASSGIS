<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.gui.tplot*** - Plots the values of temporal datasets.

## KEYWORDS

[general](general.html), [GUI](topic_GUI.html), [temporal](keywords.html#temporal), [plot](keywords.html#plot)

## SYNOPSIS

<div id="name">

**g.gui.tplot**  

</div>

**g.gui.tplot --help**  

<div id="synopsis">

**g.gui.tplot** \[-**hl**\] \[**stvds**=*name*\[,*name*,...\]\] \[**strds**=*name*\[,*name*,...\]\] \[**coordinates**=*east,north*\] \[**cats**=*string*\] \[**attr**=*string*\] \[**output**=*name*\] \[**csv**=*name*\] \[**title**=*string*\] \[**xlabel**=*string*\] \[**ylabel**=*string*\] \[**size**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-h**  
Set the header of CSV file, to be used with csv option

**-l**  
Show simple linear regression model line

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

**stvds**=*name\[,*name*,...\]*  
Name of the input space time vector datasets

**strds**=*name\[,*name*,...\]*  
Name of the input space time raster datasets

**coordinates**=*east,north*  
Coordinates

**cats**=*string*  
Categories of vectors features

To use only with stvds

**attr**=*string*  
Name of attribute

Name of attribute which represent data for plotting

**output**=*name*  
Name for output graphical file

Full path for output file containing the plot, ddd extension to specify format (.png, .pdf, .svg)

**csv**=*name*  
Name for output CSV file

Full path for the CSV file containing the plotted data

**title**=*string*  
Title for plot

The title for the output plot

**xlabel**=*string*  
Label for x axis

The x axis label for the output plot

**ylabel**=*string*  
Label for y axis

The y axis label for the output plot

**size**=*string*  
Size of output image as width,height in pixels

It works only with output parameter

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The **Temporal Plot Tool** is a *[wxGUI](wxGUI.html)* component that queries and plots the values of a point, defined by a coordinate pair, in one or more temporal datasets (strds, stvds, str3ds).

Supported features:

- temporal datasets with interval/point and absolute/relative time,

- show simple linear regression model line with calculated formula

      y = a + b*x (y is dependent variable, a is intercept, b is slope, x is explanatory variable)

  and

      r-squared (parameter of goodness-of-fit measure for linear regression model)

- pop-up annotations with values information,

- query and plot multiple points via the command line,

- zoom and pan,

- change labels to x and y axes,

- add title to the plot, and

- export the time series values to a CSV file (x axis data has date time string format, if you want to use for calculating simple regression model in the [R environment](https://www.r-project.org/), [LibreOffice](https://www.libreoffice.org/) etc., you will obtain a different calculated formula

      y = a + b*x

  because these software packages use a reference date other than the UNIX Epoch time (00:00:00 UTC on 1 January 1970)).

<div align="center" style="margin: 10px">

[<img src="tplot.png" data-border="0" width="600" height="367" alt="Temporal Plot Tool" />](g_gui_tplot_labels.png)  
*Figure: Temporal Plot Tool*

</div>

To optionally add a title to the temporal plot and/or change the x and y axes labels, first type the desired text and then click *Draw* as showed below.

<div align="center" style="margin: 10px">

[<img src="g_gui_tplot_labels.png" data-border="0" width="600" height="482" alt="g.gui.tplot add title and axes labels" />](g_gui_tplot_labels.png)  
*Figure: Add title and labels to a time series plot*

</div>

To export the time series data to a text file (date and data values), type a name for the file and click *Draw* again. Optionally, set the check-box to print headers, as well.

<div align="center" style="margin: 10px">

[<img src="g_gui_tplot_export_csv.png" data-border="0" width="600" height="481" alt="g.gui.tplot export time series as csv file" />](g_gui_tplot_export_csv.png)  
*Figure: Export time series values to a text file*

</div>

## <span id="notes">NOTES</span>

*g.gui.tplot* requires the Python plotting library [Matplotlib](https://matplotlib.org/).

## <span id="see-also">SEE ALSO</span>

*[Temporal data processing](temporal.html), [wxGUI](wxGUI.html), [wxGUI components](wxGUI.components.html)*

## <span id="author">AUTHOR</span>

Luca Delucchi, [Fondazione Edmund Mach](http://www.gis.cri.fmach.it), Italy

## SOURCE CODE

Available at: [wxGUI Temporal Plot Tool source code](https://github.com/OSGeo/grass/tree/main/gui/wxpython/tplot) ([history](https://github.com/OSGeo/grass/commits/main/gui/wxpython/tplot))

Latest change: Friday Oct 16 06:49:33 2026 in commit: cbb8ab27f4de90e98b934442c9ee23562786b39e

------------------------------------------------------------------------

[Main index](index.html) \| [GUI index](topic_GUI.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
