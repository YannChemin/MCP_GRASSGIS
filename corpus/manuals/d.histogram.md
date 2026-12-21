<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.histogram*** - Displays a histogram in the form of a pie or bar chart for a user-specified raster map.

## KEYWORDS

[display](display.html), [histogram](topic_histogram.html), [statistics](keywords.html#statistics)

## SYNOPSIS

<div id="name">

**d.histogram**  

</div>

**d.histogram --help**  

<div id="synopsis">

**d.histogram** \[-**nc**\] **map**=*name* \[**style**=*string*\] \[**color**=*name*\] \[**bgcolor**=*name*\] \[**nsteps**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-n**  
Display information for null cells

**-c**  
Report for ranges defined in cats file (fp maps only)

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
Raster map for which histogram will be displayed

**style**=*string*  
Indicate if a pie or bar chart is desired

Options: *pie, bar*

Default: *bar*

**color**=*name*  
Color for text and axes

Either a standard color name or R:G:B triplet

Default: *black*

**bgcolor**=*name*  
Background color

Either a standard color name, R:G:B triplet, or "none"

Default: *white*

**nsteps**=*integer*  
Number of steps to divide the data range into (fp maps only)

Default: *255*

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

*d.histogram* displays the category-value distribution for a user-specified raster map layer, in the form of a bar chart or a pie chart. The display will be displayed in the active display frame on the graphics monitor, using the colors in the raster map layer's color table. The program determines the raster map's category value distribution by counting cells.

## <span id="notes">NOTES</span>

*d.histogram* respects the current geographic region settings and the current raster mask (if mask is active).

*d.histogram* uses the colors in the map's color look-up table (i.e., the map's *colr* or *colr2* file).

## <span id="examples">EXAMPLES</span>

Running the command below will generate the bar graph shown in the figure:

<div class="code">

    g.region raster=elevation -p
    d.mon wx0
    d.histogram map=elevation

</div>

<div align="center" style="margin: 10px">

<img src="d_histogram_bar.png" data-border="0" alt="d.histogram bar graph example" />  
*Figure: Bar graph histogram for elevation map*

</div>

Running the command below will generate the pie graph shown in the figure:

<div class="code">

    g.region raster=landuse96_28m -p
    d.histogram map=landuse96_28m style=pie

</div>

<div align="center" style="margin: 10px">

<img src="d_histogram_pie.png" data-border="0" alt="d.histogram pie graph example" />  
*Figure: Pie graph histogram for landuse map*

</div>

## <span id="see-also">SEE ALSO</span>

*[d.colortable](d.colortable.html), [d.frame](d.frame.html), [d.graph](d.graph.html), [d.linegraph](d.linegraph.html), [d.mon](d.mon.html), [d.polar](d.polar.html), [g.region](g.region.html), [r.stats](r.stats.html)*

## <span id="author">AUTHOR</span>

Dave Johnson  
DBA Systems, Inc.  
10560 Arrowhead Drive  
Fairfax, Virginia 22030

## SOURCE CODE

Available at: [d.histogram source code](https://github.com/OSGeo/grass/tree/main/display/d.histogram) ([history](https://github.com/OSGeo/grass/commits/main/display/d.histogram))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
