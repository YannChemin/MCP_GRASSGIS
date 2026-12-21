<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.vect.chart*** - Displays charts of vector data in the active frame on the graphics monitor.

## KEYWORDS

[display](display.html), [cartography](topic_cartography.html), [chart maps](keywords.html#chart%20maps)

## SYNOPSIS

<div id="name">

**d.vect.chart**  

</div>

**d.vect.chart --help**  

<div id="synopsis">

**d.vect.chart** \[-**clns3**\] **map**=*name* \[**type**=*string*\[,*string*,...\]\] \[**layer**=*string*\] \[**chart_type**=*string*\] **columns**=*name*\[,*name*,...\] \[**size_column**=*name*\] \[**size**=*integer*\] \[**scale**=*float*\] \[**outline_color**=*name*\] \[**colors**=*name*\[,*name*,...\]\] \[**max_ref**=*float*\[,*float*,...\]\] \[**legend_title**=*string*\] \[**legend_symbol_size**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Center the bar chart around a data point

**-l**  
Create legend information and send to stdout

**-n**  
Do not draw map, only output the legend information

**-s**  
Do not show this layer in vector legend

**-3**  
Create 3D charts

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

**type**=*string\[,*string*,...\]*  
Input feature type

Options: *point, line, boundary, centroid, area*

Default: *point,line,boundary,centroid*

**layer**=*string*  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**chart_type**=*string*  
Chart type

Options: *pie, bar*

Default: *pie*

**columns**=*name\[,*name*,...\]* **\[required\]**  
Attribute columns containing data

**size_column**=*name*  
Column used for pie chart size

**size**=*integer*  
Size of chart (diameter for pie, total width for bar)

Default: *40*

**scale**=*float*  
Scale for size (to get size in pixels)

Default: *1*

**outline_color**=*name*  
Outline color

Either a standard color name or R:G:B triplet

Default: *black*

**colors**=*name\[,*name*,...\]*  
Colors used to fill charts

Either a standard color name or R:G:B triplet

Default: *black*

**max_ref**=*float\[,*float*,...\]*  
Maximum value used for bar plot reference

**legend_title**=*string*  
Legend title

**legend_symbol_size**=*integer*  
Legend symbol size

Default: *20*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#example-1" class="toc">Example 1</a>
  - <a href="#example-2" class="toc">Example 2</a>
  - <a href="#example-3" class="toc">Example 3</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*d.vect.chart* displays charts for GRASS vector data in the active frame on the graphics monitor.

## <span id="notes">NOTES</span>

The charts are positioned as follows:

- vector points: on point position,
- vector lines: on line centers,
- vector areas: on area centroids.

Bar charts are placed with their lower edge starting from the y-coordinate of the feature being symbolized, and centered with respect to the x-coordinate. The **-c** flag can be used to center the bar chart in both x and y directions.

The 'sizecol' parameter is proportionate to the radius.

The optional **max_ref** parameter accepts a list of values that represent the maximum value for each column listed in the values for the parameter **columns**. These values are used to create a framed bar plot if **chart_type** is *bar* (See Example 2).

## <span id="examples">EXAMPLES</span>

### <span id="example-1">Example 1</span>

Pie-charts of monthly winter precipitation (North Carolina sample dataset):

<div class="code">

    g.region vector=nc_state -p
    d.vect nc_state
    d.vect.chart precip_30ynormals chart_type=pie columns=nov,dec,jan,feb -l

    # show pie chart as 3D
    d.erase
    d.vect nc_state
    d.vect.chart precip_30ynormals chart_type=pie columns=nov,dec,jan,feb -l -3

</div>

![d.vect.chart 2D pie chart](d_vect_chart_pie_2d.png)  
2D pie-chart of monthly winter precipitation in North Carolina

![d.vect.chart 3D pie chart](d_vect_chart_pie_3d.png)  
3D pie-chart of monthly winter precipitation in North Carolina

### <span id="example-2">Example 2</span>

Bar-chart of different census map values:

<div class="code">

    d.vect.chart map=vectmap columns=cens51,cens61,cens71,cens81 chart_type=bar

</div>

### <span id="example-3">Example 3</span>

Creation of framed bar charts of an erodibiliy index from the Spearfish sample dataset:

<div class="code">

    g.region raster=erode.index -p
    r.to.vect -s input=erode.index output=erode_index type=area
    v.extract input=erode_index output=erode_index_ctrds type=centroid
    d.rast aspect
    d.vect.chart map=erode_index_ctrds chart_type=bar columns=cat \
                 size=10 max_ref=12 scale=0.05 colors=yellow
    d.vect erode_index_ctrds icon=basic/circle fcol=black col=black size=5

</div>

![d.vect.chart example](d.vect.chart_example.jpg)  
Bar charts of an erodibiliy index (spatial subset)

## <span id="see-also">SEE ALSO</span>

*[d.erase](d.erase.html), [d.vect](d.vect.html), [d.vect.thematic](d.vect.thematic.html), [d.what.vect](d.what.vect.html), [d.rast](d.rast.html)*

## <span id="author">AUTHOR</span>

Radim Blazek, ITC-Irst, Trento, Italy

## SOURCE CODE

Available at: [d.vect.chart source code](https://github.com/OSGeo/grass/tree/main/display/d.vect.chart) ([history](https://github.com/OSGeo/grass/commits/main/display/d.vect.chart))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
