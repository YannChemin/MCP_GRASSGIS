<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.cpt2grass*** - Convert or apply a GMT color table to a GRASS raster map

## KEYWORDS

## SYNOPSIS

<div id="name">

**r.cpt2grass**  

</div>

**r.cpt2grass --help**  

<div id="synopsis">

**r.cpt2grass** \[-**s**\] \[**input**=*name*\] \[**url**=*string*\] \[**map**=*name*\] \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-s**  
Stretch color scale to match map data extent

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

**input**=*name*  
Name of input GMT color table (.cpt file)

**url**=*string*  
URL of the color table

**map**=*name*  
Raster map to apply it to

**output**=*name*  
Name for new rules file

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

Module *r.cpt2grass* converts [GMT](http://gmt.soest.hawaii.edu/) color palette (\*.cpt) format to GRASS color table format and assigns it to a given raster map. Input can be either cpt file given in **input** option or a URL of the cpt file specified in **url** option. Specifying URL is particularly useful when using color tables from [cpt-city](http://soliton.vm.bytemark.co.uk/pub/cpt-city/), because many color tables can be quickly tested without downloading the files. When option **map** is specified *r.cpt2grass* assigns the color rules to the given raster map. Depending on the values of the original cpt file, it may be advantageous to use the **-s** to stretch the colors based on the range of values of the map.

## <span id="notes">NOTES</span>

RGB and HSV models are supported. The expected format of the cpt file is:

    # COLOR_MODEL = RGB
    value1 R G B value2 R G B
    value2 R G B value3 R G B
    ...

Named colors are not supported.

## <span id="examples">EXAMPLES</span>

From [cpt-city](http://soliton.vm.bytemark.co.uk/pub/cpt-city/) we download a [rainfall](http://soliton.vm.bytemark.co.uk/pub/cpt-city/jjg/misc/rainfall.cpt) color table and convert it to GRASS color table. If we don't specify output file, it is printed to standard output:

<div class="code">

    r.cpt2grass input=rainfall.cpt

</div>

    0.000 229:180:44
    20.000 229:180:44
    20.000 242:180:100
    40.000 242:180:100
    40.000 243:233:119
    60.000 243:233:119
    60.000 145:206:126
    80.000 145:206:126
    80.000 67:190:135
    100.000 67:190:135
    100.000 52:180:133
    120.000 52:180:133
    120.000 6:155:66
    140.000 6:155:66

We set two different elevation color tables - continuous and discrete gradients. We have to stretch the color tables to fit the raster map range:

<div class="code">

    r.cpt2grass url=http://soliton.vm.bytemark.co.uk/pub/cpt-city/td/DEM_screen.cpt map=elevation -s
    r.cpt2grass url=http://soliton.vm.bytemark.co.uk/pub/cpt-city/cb/seq/YlOrBr_09.cpt map=elevation -s

</div>

We can display legend:

<div class="code">

    d.legend raster=elevation labelnum=10 at=5,50,7,10

</div>

![DEM color table](r_cpt2grass_color_table_DEM_screen.png) ![yellow to brown color table](r_cpt2grass_color_table_YlOrBr_09.png)

## <span id="see-also">SEE ALSO</span>

*[r.colors](https://grass.osgeo.org/grass-stable/manuals/r.colors.html)*

## <span id="authors">AUTHORS</span>

Anna Petrasova, [NCSU OSGeoREL](http://gis.ncsu.edu/osgeorel/)  
Hamish Bowman (original Bash script)

## SOURCE CODE

Available at: [r.cpt2grass source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.cpt2grass) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.cpt2grass))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
