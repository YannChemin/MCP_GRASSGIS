<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.recode.attr*** - Recode raster based on the values in one or more columns in a csv file.

## KEYWORDS

[raster](raster.html), [recode](topic_recode.html)

## SYNOPSIS

<div id="name">

**r.recode.attr**  

</div>

**r.recode.attr --help**  

<div id="synopsis">

**r.recode.attr** \[-**a**\] **input**=*name* **output**=*name* **rules**=*name* \[**separator**=*character*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-a**  
Align the current region to the input raster map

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
Input map

**output**=*name* **\[required\]**  
name(s) output layer(s)

**rules**=*name* **\[required\]**  
Full path to rules file

Name of input file

**separator**=*character*  
Field separator

Special characters: pipe, comma, space, tab, newline

Default: *pipe*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The *r.recode.attr* plugin let you reclass/recode a raster layer based on values specified in a csv table.The module requires the first row of the CSV file to contain column headers. The table must include at least two columns: The first column corresponds to the raster values (or a subset of them). The remaining columns contain the reclassification values, which can be either integers or floating-point numbers.

For each column in the csv file (except the first one) new raster map will be created, replacing the raster values corresponding to the first column with those in the second (3rd, 4th, etc) column.

Users can define custom names for the output map(s). If only one output name is provided and the CSV file contains more than two columns, the module will automatically generate output names by appending the column names to the provided base name.

## <span id="examples">EXAMPLES</span>

The example uses the basic North Caroline dataset. You can download it from ([here](https://grass.osgeo.org/download/data/)). Alternatively, you can install in directly from within GRASS using the "Download sample project" option in the Data panel. Inspect the categories of the *landuse* raster layer.

<div class="code">

    r.category map=landuse@PERMANENT

</div>

Based on the categories of the *landuse* layer, create a CSV file *reclass.csv*. This table assigns a friction value and a suitability value to each attribute.

<div class="code">

    cat <<EOL > reclass.csv
    rasterID,friction,suitability
    1,0.9,0
    2,0.7,0.2
    3,0.6,0.4
    4,0.2,0.5
    5,0.1,0.9
    6,1,0
    7,0.8,0
    EOL

</div>

Use the *r.recode.attr* addon to generate two new raster layers, one for friction and another for suitability. Specify a base name for the output maps. Ensure that the **separator** matches the delimiter used in your CSV file.

<div class="code">

    r.recode.attr input=landuse output=map rules=reclass.csv separator=comma

</div>

Note that the names of the two maps are constructed based on the provided base name 'map' + name of the name of the column. Create for both layers created above a color table.

<div class="code">

    r.colors map=map_friction color=oranges
    r.colors map=map_suitability color=greens

</div>

The original land use map and the derived friction and suitability maps are shown in the figure below.

<div style="text-align: center; margin: 10px;">

[<img src="r_recode_attr_01.png" data-border="0" width="600" height="269" alt="Example output maps of r.recode.attr" />](r_recode_attr_01.png)  
*Figure 1: The A) friction and B) suitability maps, based on scores assigned to each land use category of the landuse map.*

</div>

## <span id="see-also">SEE ALSO</span>

*[r.reclass](https://grass.osgeo.org/grass-stable/manuals/r.reclass.html), [r.recode](https://grass.osgeo.org/grass-stable/manuals/r.recode.html)*

## <span id="author">AUTHOR</span>

Paulo van Breugel, <https://ecodiv.earth>, HAS green academy University of Applied Sciences, [Innovative Biomonitoring research group](https://www.has.nl/en/research/professorships/innovative-bio-monitoring-professorship/), [Climate-robust Landscapes research group](https://www.has.nl/en/research/professorships/climate-robust-landscapes-professorship/)

## SOURCE CODE

Available at: [r.recode.attr source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.recode.attr) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.recode.attr))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
