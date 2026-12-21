<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.rast.import*** - Imports space time raster dataset.

## KEYWORDS

[temporal](temporal.html), [import](topic_import.html), [raster](keywords.html#raster), [time](keywords.html#time), [create project](keywords.html#create%20project)

## SYNOPSIS

<div id="name">

**t.rast.import**  

</div>

**t.rast.import --help**  

<div id="synopsis">

**t.rast.import** \[-**rleoc**\] **input**=*name* **output**=*name* \[**basename**=*string*\] \[**directory**=*name*\] \[**title**=*string*\] \[**description**=*string*\] \[**project**=*string*\] \[**memory**=*memory in MB*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Set the current region from the last map that was imported

**-l**  
Link the raster files using r.external

**-e**  
Extend project extents based on new dataset

**-o**  
Override projection check (use current projects's CRS)

Assume that the dataset has same coordinate reference system as the current location

**-c**  
Create the project specified by the "project" parameter and exit. Do not import the space time raster datasets.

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
Name of input file

**output**=*name* **\[required\]**  
Name of the output space time raster dataset

**basename**=*string*  
Basename of the new generated output maps

A numerical suffix separated by an underscore will be attached to create a unique identifier

**directory**=*name*  
Path to the extraction directory (default is .tmp in the current mapset)

**title**=*string*  
Title of the new space time dataset

**description**=*string*  
Description of the new space time dataset

**project**=*string*  
Create a new project and import the data into it.

**memory**=*memory in MB*  
Maximum memory to be used (in MB)

Cache size for raster rows

Default: *300*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*t.rast.import* imports a space time raster dataset archive that was exported with [t.rast.export](t.rast.export.html).

## <span id="notes">NOTES</span>

Optionally a base map name can be provided to avoid that existing raster maps are overwritten by the map names that are used in the STRDS archive.

The **directory** is used as work directory in case of import but can also be used as a data directory when using GeoTIFF for the data exchange.

## <span id="example">EXAMPLE</span>

The North Carolina space time dataset contains a data package called *lst_daily.tar.bzip2* with daily data from MODIS LST. Import it by running:

<div class="code">

    t.rast.import input=lst_daily.tar.bzip2 output=lst_daily \
                  basename=lst directory=/tmp

</div>

## <span id="see-also">SEE ALSO</span>

*[t.rast.export](t.rast.export.html), [t.create](t.create.html), [t.info](t.info.html), [r.in.gdal](r.in.gdal.html), [r.unpack](r.unpack.html), [t.vect.import](t.vect.import.html)*

## <span id="author">AUTHOR</span>

Sören Gebbert, Thünen Institute of Climate-Smart Agriculture

## SOURCE CODE

Available at: [t.rast.import source code](https://github.com/OSGeo/grass/tree/main/temporal/t.rast.import) ([history](https://github.com/OSGeo/grass/commits/main/temporal/t.rast.import))

Latest change: Thursday Sep 03 22:11:51 2026 in commit: 985dd2421bb43d3805b709cd98cc06ee2ebae31a

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
