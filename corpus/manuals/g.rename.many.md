<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.rename.many*** - Renames multiple maps in the current mapset.

## KEYWORDS

[general](general.html), [map management](topic_map_management.html), [rename](keywords.html#rename)

## SYNOPSIS

<div id="name">

**g.rename.many**  

</div>

**g.rename.many --help**  

<div id="synopsis">

**g.rename.many** \[-**sd**\] \[**raster**=*name*\] \[**raster_3d**=*name*\] \[**vector**=*name*\] \[**separator**=*character*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-s**  
Skip file format and map existence checks

By default a file format check is performed and existence of map is checked before the actual renaming. This requires going through each file two times. It might be advantageous to disable the checks for renames of large number of maps. However, when this flag is used an error occurs, some maps might be renamed while some others not.

**-d**  
Do the checks only (dry run)

This will only perform the file format and map existence checks but it will not do the actual rename. This is useful when writing the file with renames.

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

**raster**=*name*  
File with rasters to be renamed

Format of the file is one raster map per line. Old name first, new name second (separated by comma by default)

**raster_3d**=*name*  
File with 3D rasters to be renamed

Format of the file is one raster map per line. Old name first, new name second (separated by comma by default)

**vector**=*name*  
File with vectors to be renamed

Format of the file is one vector map per line. Old name first, new name second (separated by comma by default)

**separator**=*character*  
Field separator

Special characters: pipe, comma, space, tab, newline

Default: *comma*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
  - <a href="#renaming-rasters" class="toc">Renaming rasters</a>
  - <a href="#creating-a-file-with-current-names" class="toc">Creating a file with current names</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*g.rename.many* renames multiple maps at once using *[g.rename](https://grass.osgeo.org/grass-stable/manuals/g.rename.html)* module. Old and new names are read from a text file. The file format is a simple CSV (comma separated values) format with no text delimiter (e.g. no quotes around cell content). Comma is a default cell delimiter but it can be changed to anything.

Possible use cases include:

- renaming maps named in a certain language to English when data were obtained at national level but the futher collaboration is international
- renaming provided sample maps with English names to a national language for educational purposes in case English is not appropriate
- preparation of a [GRASS GIS Standardized Sample Dataset](https://grasswiki.osgeo.org/wiki/GRASS_GIS_Standardized_Sample_Datasets) which requires a certain set of standardized names

## <span id="example">EXAMPLE</span>

### <span id="renaming-rasters">Renaming rasters</span>

First prepare a file with names of raster maps to be renamed. The file can be prepared in spreadsheet application (and saved as CSV with cell delimiter comma and no text delimiter) or as a text file in any (plain) text editor. In any case, the result should be a plain text file with format and content similar to the following sample:

<div class="code">

    landuse96_28m,landuse
    geology_30m,geology
    soilsID,soils

</div>

Once the file is prepared, the module can be called:

<div class="code">

    g.rename.many raster=raster_names.csv

</div>

This example worked only with raster maps. However multiple files, one for each map type, can be used at once.

### <span id="creating-a-file-with-current-names">Creating a file with current names</span>

A template for renaming can be prepared using *[g.list](https://grass.osgeo.org/grass-stable/manuals/g.list.html)* module, for example in command line (bash syntax):

<div class="code">

    g.list type=raster mapset=. sep=",
    " > raster_names.csv

</div>

Note that we are using only maps in a current Mapset because these are the only ones we can rename.

With some further processing file template can be made more complete by including map names twice (bash syntax):

<div class="code">

    g.list type=raster mapset=. | sed -e "s/\(.*\)/\1,\1/g" > raster_names.csv

</div>

The *sed* expression used here takes whatever is on a line on input and puts it twice on one line on the output separated by comma.

## <span id="see-also">SEE ALSO</span>

*[g.rename](https://grass.osgeo.org/grass-stable/manuals/g.rename.html), [g.list](https://grass.osgeo.org/grass-stable/manuals/g.list.html)*

## <span id="author">AUTHOR</span>

Vaclav Petras, [NCSU OSGeoREL](https://geospatial.ncsu.edu/osgeorel/)

## SOURCE CODE

Available at: [g.rename.many source code](https://github.com/OSGeo/grass-addons/tree/src/general/g.rename.many) ([history](https://github.com/OSGeo/grass-addons/commits/src/general/g.rename.many))

Latest change: Saturday Feb 28 09:16:42 2026 in commit: 911fb31e84a75ec9192a43f6e7118295636f5bdc

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
