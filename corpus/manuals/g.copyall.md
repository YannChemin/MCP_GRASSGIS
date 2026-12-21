<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.copyall*** - Copies all or a filtered subset of files of selected type from another mapset to the current working mapset.

## KEYWORDS

[copy](copy.html), [general](topic_general.html)

## SYNOPSIS

<div id="name">

**g.copyall**  

</div>

**g.copyall --help**  

<div id="synopsis">

**g.copyall** \[-**t**\] **mapset**=*name* **datatype**=*string* \[**filter**=*string*\] \[**filter_type**=*string*\] \[**output_prefix**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-t**  
Update vector topology to match current GRASS version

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

**mapset**=*name* **\[required\]**  
Name of mapset (default: current search path)

Mapset to copy files from

**datatype**=*string* **\[required\]**  
Choose type of GRASS data to copy

Options: *rast, vect, labels, rast3d, region, group*

Default: *rast*

**filter**=*string*  
Search pattern to filter data files to copy

**filter_type**=*string*  
Type of search pattern to use

Options: *select all, wildcards, regular expressions, extended regular expressions*

Default: *select all*

**output_prefix**=*string*  
Optional prefix for output raster maps

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

***g.copyall*** copies maps/files of a specified from a selected mapset to the current working mapset. All maps/files can be copied or a subset of maps/files specified by a wildcard pattern or regular expression. Optionally, a prefix can be added to all files copied and vector topology can be rebuilt to match currently running version of GRASS.

## <span id="examples">EXAMPLES</span>

Copy all raster maps from mapset "test" to current mapset and prefix them with "fromtest":

<div class="code">

    g.copyall mapset=test output_prefix=fromtest

</div>

Copy all vector maps beginning with "s" from mapset "test" to current mapset:

<div class="code">

    g.copyall mapset=test datatype=vect filter="s*"

</div>

## <span id="see-also">SEE ALSO</span>

*[g.list](https://grass.osgeo.org/grass-stable/manuals/g.list.html), [g.copy](https://grass.osgeo.org/grass-stable/manuals/g.copy.html)*

## <span id="author">AUTHOR</span>

Michael Barton (Arizona State University, USA)

## SOURCE CODE

Available at: [g.copyall source code](https://github.com/OSGeo/grass-addons/tree/src/general/g.copyall) ([history](https://github.com/OSGeo/grass-addons/commits/src/general/g.copyall))

Latest change: Saturday Feb 28 09:16:42 2026 in commit: 911fb31e84a75ec9192a43f6e7118295636f5bdc

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
