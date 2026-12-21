<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.remove*** - Removes data base element files from the user's current mapset using the search pattern.

## KEYWORDS

[general](general.html), [map management](topic_map_management.html), [remove](keywords.html#remove)

## SYNOPSIS

<div id="name">

**g.remove**  

</div>

**g.remove --help**  

<div id="synopsis">

**g.remove** \[-**irefb**\] **type**=*datatype*\[,*datatype*,...\] \[**name**=*string*\[,*string*,...\]\] \[**ignore**=*string*\[,*string*,...\]\] \[**pattern**=*string*\] \[**exclude**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-i**  
Ignore case

**-r**  
Use basic regular expressions instead of wildcards

**-e**  
Use extended regular expressions instead of wildcards

**-f**  
Force removal (required for actual deletion of files)

**-b**  
Remove base raster maps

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

**type**=*datatype\[,*datatype*,...\]* **\[required\]**  
Data type(s)

Options: *raster, raster_3d, vector, label, region, group, all*

**raster**: raster map(s)

**raster_3d**: 3D raster map(s)

**vector**: vector map(s)

**label**: paint label file(s)

**region**: region definition(s)

**group**: imagery group(s)

**all**: all types

**name**=*string\[,*string*,...\]*  
Name of file(s) to remove

**ignore**=*string\[,*string*,...\]*  
Name of file(s) to ignore (default: none)

**pattern**=*string*  
File name search pattern

**exclude**=*string*  
File name exclusion pattern (default: none)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*g.remove* removes data files matching a pattern given by wildcards or POSIX Extended Regular Expressions. If the **-f** force flag is not given then nothing is removed, instead the list of selected file names is printed to `stdout` as a preview of the files to be deleted.

## <span id="examples">EXAMPLES</span>

Delete `map1` and `map2` raster maps in the current mapset:

<div class="code">

    g.remove -f type=raster name=tmp1,tmp2

</div>

Delete all raster and vector maps starting with "`tmp_`" in the current mapset:

<div class="code">

    # show matching raster and vector maps but do not delete yet (as verification)
    g.remove type=raster,vector pattern="tmp_*"

    # actually delete the matching raster and vector maps
    g.remove -f type=raster,vector pattern="tmp_*"

</div>

Delete all vector maps starting with "`stream_`" in the current mapset, but exclude those ending with "`_final`":

<div class="code">

    g.remove -f type=vector pattern="stream_*" exclude="*_final"

</div>

## <span id="author">AUTHOR</span>

Huidae Cho  
grass4u@gmail.com

## SOURCE CODE

Available at: [g.remove source code](https://github.com/OSGeo/grass/tree/main/general/g.remove) ([history](https://github.com/OSGeo/grass/commits/main/general/g.remove))

Latest change: Tuesday Sep 15 12:20:40 2026 in commit: 745b61fbf62bc74e3fc722754f386637b62a4d78

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
