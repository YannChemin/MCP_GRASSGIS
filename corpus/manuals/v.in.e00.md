<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.in.e00*** - Imports E00 file into a vector map.

## KEYWORDS

[vector](vector.html), [import](topic_import.html), [E00](keywords.html#E00)

## SYNOPSIS

<div id="name">

**v.in.e00**  

</div>

**v.in.e00 --help**  

<div id="synopsis">

**v.in.e00** **input**=*name* **type**=*string*\[,*string*,...\] **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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
Name of input E00 file

**type**=*string\[,*string*,...\]* **\[required\]**  
Input feature type

Options: *point, line, area*

Default: *point*

**output**=*name* **\[required\]**  
Name for output vector map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.in.e00* imports ASCII and binary E00 vector maps into GRASS.

## <span id="notes">NOTES</span>

Sometimes an .e00 coverage consists of multiple files, where a single data set is contained as a series of files named filename.e00, filename.e01, filename.e02 etc. The user must take care to download them all, the scripts automatically detects the presence of such multiple files.

## <span id="references">REFERENCES</span>

[AVCE00 library](http://avce00.maptools.org) (providing 'avcimport' and 'e00conv')  
[OGR vector library](https://gdal.org/)

## <span id="see-also">SEE ALSO</span>

*[v.in.ogr](v.in.ogr.html)*

## <span id="authors">AUTHORS</span>

Markus Neteler, Otto Dassau, [GDF Hannover bR](http://www.gdf-hannover.de/), Germany

## SOURCE CODE

Available at: [v.in.e00 source code](https://github.com/OSGeo/grass/tree/main/scripts/v.in.e00) ([history](https://github.com/OSGeo/grass/commits/main/scripts/v.in.e00))

Latest change: Wednesday Sep 16 22:07:42 2026 in commit: e8fd76f1e2baf4128da36c04e038643f45ddf6a3

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
