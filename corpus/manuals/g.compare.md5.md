<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.compare.md5*** - Checks if two GRASS GIS maps are identical.

## KEYWORDS

[general](general.html), [map management](topic_map_management.html), [list](keywords.html#list)

## SYNOPSIS

<div id="name">

**g.compare.md5**  

</div>

**g.compare.md5 --help**  

<div id="synopsis">

**g.compare.md5** \[-**gct**\] **ainput**=*name* **binput**=*string* **type**=*datatype*\[,*datatype*,...\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-g**  
Return output in shell script style (0 fail, 1 success)

**-c**  
Does not consider the color table for raster

**-t**  
Does not consider the topology for vector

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

**ainput**=*name* **\[required\]**  
Name of first map to check

**binput**=*string* **\[required\]**  
Name of second map to check

**type**=*datatype\[,*datatype*,...\]* **\[required\]**  
Data type(s)

Options: *raster, vector*

Default: *raster*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*g.compare.md5* is a module that checks if two GRASS maps are identical. It uses the MD5 cryptographic hash function. For vector map layers it does not check if the attribute table(s) are identical, too.

## <span id="example">EXAMPLE</span>

North Carolina example, with elevation map:

<div class="code">

    # copy a raster map
    g.copy raster=elevation,dem

    # now check and return TRUE
    g.compare.md5 ainput=elevation binput=dem

    # now change the color table
    r.colors map=dem color=srtm

    # check again and it should return FALSE
    g.compare.md5 ainput=elevation binput=dem

    # but when adding the -c flag (ignore color table), TRUE is returned
    g.compare.md5 -c ainput=elevation binput=dem

</div>

## <span id="author">AUTHOR</span>

Luca Delucchi, Fondazione Edmund Mach, Research and Innovation Centre, Department of Biodiversity and Molecular Ecology, [GIS and Remote Sensing Unit](https://web.archive.org/web/20151217025426/https://gis.cri.fmach.it/), Italy

## SOURCE CODE

Available at: [g.compare.md5 source code](https://github.com/OSGeo/grass-addons/tree/src/general/g.compare.md5) ([history](https://github.com/OSGeo/grass-addons/commits/src/general/g.compare.md5))

Latest change: Saturday Feb 28 09:16:42 2026 in commit: 911fb31e84a75ec9192a43f6e7118295636f5bdc

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
