<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.in.gns*** - Imports US-NGA GEOnet Names Server (GNS) country files into a GRASS vector points map.

## KEYWORDS

[vector](vector.html), [import](topic_import.html), [gazetteer](keywords.html#gazetteer)

## SYNOPSIS

<div id="name">

**v.in.gns**  

</div>

**v.in.gns --help**  

<div id="synopsis">

**v.in.gns** **input**=*name* \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of input uncompressed GNS file from NGA (with .txt extension)

**output**=*name*  
Name for output vector map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.in.gns* imports US-NGA GEOnet Names Server (GNS) country files (Gazetteer data) into a GRASS vector points map. The country files can be downloaded from the NGA GNS Web Server (see below). The script generates a vector point map. Only original files can be processed (unzip compressed file first). These GNS files are encoded in UTF-8 which is maintained in the GRASS database.

## <span id="notes">NOTES</span>

The current DB connection is used to write the database table.

Generally, column names longer that 10 characters are shortened to 10 characters to meet the DBF column name restrictions. If this is a problem consider choosing another database driver with *db.connect*.

To filter outliers (points outside of a country), the *v.select* module can be used to perform point-in-polygon tests. *v.select* saves only the GNS points falling into a country polygon into the new points map.

## <span id="see-also">SEE ALSO</span>

*[db.connect](https://grass.osgeo.org/grass-stable/manuals/db.connect.html), [v.select](https://grass.osgeo.org/grass-stable/manuals/v.select.html)*

## <span id="references">REFERENCES</span>

[GEOnet Names Server files for countries and territories](http://earth-info.nga.mil/gns/html/)  
[Column names explanations](http://earth-info.nga.mil/gns/html/help.htm)

## <span id="author">AUTHOR</span>

Markus Neteler, MPBA Group, ITC-irst, Trento, Italy

## SOURCE CODE

Available at: [v.in.gns source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.in.gns) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.in.gns))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
