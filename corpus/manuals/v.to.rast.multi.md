<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.to.rast.multi*** - Create raster maps for multiple numeric attribute columns of a vector map

## KEYWORDS

[vector](vector.html), [conversion](topic_conversion.html), [raster](keywords.html#raster), [rasterization](keywords.html#rasterization), [reclassify](keywords.html#reclassify), [multiple](keywords.html#multiple)

## SYNOPSIS

<div id="name">

**v.to.rast.multi**  

</div>

**v.to.rast.multi --help**  

<div id="synopsis">

**v.to.rast.multi** \[-**d**\] **input**=*name* \[**layer**=*string*\] \[**type**=*string*\[,*string*,...\]\] \[**cats**=*range*\] \[**where**=*sql_query*\] **output**=*prefix* **key_column**=*name* **attribute_columns**=*names*\[,*names*,...\] \[**label_columns**=*names*\[,*names*,...\]\] \[**memory**=*memory in MB*\] \[**ndigits**=*number of digits*\[,*number of digits*,...\]\] \[**separator**=*Separator*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-d**  
Create densified lines (default: thin lines)

All cells touched by the line will be set, not only those on the render path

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

**input**=*name* **\[required\]**  
Name of input vector map

Or data source for direct OGR access

**layer**=*string*  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**type**=*string\[,*string*,...\]*  
Input feature type

Options: *point, line, boundary, centroid, area*

Default: *point,line,area*

**cats**=*range*  
Category values

Example: 1,3,7-9,13

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

**output**=*prefix* **\[required\]**  
Prefix for output raster maps

**key_column**=*name* **\[required\]**  
Name of the key column (default: cat, data type must be integer)

Default: *cat*

**attribute_columns**=*names\[,*names*,...\]* **\[required\]**  
Names of columns for 'attr' parameter (data type must be numeric)

**label_columns**=*names\[,*names*,...\]*  
Names of columns used as raster category labels

**memory**=*memory in MB*  
Maximum memory to be used (in MB)

Cache size for raster rows

Default: *300*

**ndigits**=*number of digits\[,*number of digits*,...\]*  
Number of significant digits per attribute column

Number of significant digits per attribute column (for columns with floating point data)

**separator**=*Separator*  
Separator used for parsing attribute table (it should not occur in any selected column)

Default: *pipe*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.to.rast.multi* creates a raster map for each selected numeric column of the attribute table of a vector map. The purpose is to provide a simple and efficient way to rasterize different attributes of vector maps with multiple numeric value columns.

It is a simple wrapper around *v.to.rast* and most of the options from that module are available. *v.to.rast.multi* works as follows: First, (only) the key column is rasterized with *v.to.rast*. Then reclassification rules are generated for all selected attribute columns and the **key_column** and reclass maps are created with *r.reclass*.

Because *r.relass* only handles integer data and rounds data with floating point precision, the number of significant digits to preserve during reclassification can be defined with the **ndigits** option. Also text labels can be provided in the **label_columns** option.

If the **label_columns** or **ndigits** are given, the number and order of provided values has to correspond to the number and order of the selected **attribute_columns**.

## <span id="example">EXAMPLE</span>

This example is based on the North Carolina sample location (nc_spm_08_grass7) which can be downloaded from the [GRASS GIS website](https://grass.osgeo.org/download/data/).

<div class="code">

    # Create raster maps for RINGS_OK amd TRACT attribute of the census_wake2000 map
    # Note: RINGS_OK is of type integer, so 0 digits need to be preserved
    v.to.rast.multi --o --v input=census_wake2000 type=area \
    output=vrastmulti attribute_columns="RINGS_OK,TRACT" \
    label_columns="ID,TRACTID" memory=3000 ndigits="0,4" separator=","

</div>

## <span id="see-also">SEE ALSO</span>

*[v.to.rast](https://grass.osgeo.org/grass-stable/manuals/v.to.rast.html), [r.reclass](https://grass.osgeo.org/grass-stable/manuals/v.what.strds.html)*

## <span id="author">AUTHOR</span>

Stefan Blumentrath, Norwegian Institute for Nature Research (NINA)

## SOURCE CODE

Available at: [v.to.rast.multi source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.to.rast.multi) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.to.rast.multi))

Latest change: Thursday Sep 17 09:20:44 2026 in commit: 5a189aa7e61e459174e3c122c305ca0b7883c462

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
