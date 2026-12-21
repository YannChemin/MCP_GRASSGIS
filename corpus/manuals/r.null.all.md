<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.null.all*** - Manages NULL values of raster maps in a mapset or their subset.

## KEYWORDS

[raster](raster.html), [map management](topic_map_management.html), [null data](keywords.html#null%20data), [no-data](keywords.html#no-data)

## SYNOPSIS

<div id="name">

**r.null.all**  

</div>

**r.null.all --help**  

<div id="synopsis">

**r.null.all** \[-**fincrzd**\] \[**setnull**=*val\[-val\]*\[,*val\[-val\]*,...\]\] \[**null**=*float*\] \[**pattern**=*expression*\[,*expression*,...\]\] \[**exclude**=*string*\[,*string*,...\]\] \[**matching**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-f**  
Only do the work if the map is floating-point

**-i**  
Only do the work if the map is integer

**-n**  
Only do the work if the map doesn't have a NULL-value bitmap file

**-c**  
Create NULL-value bitmap file validating all data cells

**-r**  
Remove NULL-value bitmap file

**-z**  
Re-create NULL-value bitmap file (to compress or uncompress)

**-d**  
Dry run

Map names to be checked or processed will be printed (does not take into account other flags)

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

**setnull**=*val\[-val\]\[,*val\[-val\]*,...\]*  
List of cell values to be set to NULL

**null**=*float*  
The value to replace the null value by

**pattern**=*expression\[,*expression*,...\]*  
Map name search pattern (default: all)

**exclude**=*string\[,*string*,...\]*  
Map name exclusion pattern (default: none)

**matching**=*string*  
Search pattern syntax

Options: *all, wildcards, basic, extended*

Default: *all*

**all**: Match all (no pattern needed)

**wildcards**: Use wildcards (glob pattern)

**basic**: Use basic regular expressions

**extended**: Use extended regular expressions

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.null.all* manages NULL (no-data) values in all raster maps in the current mapset. Selection can be modified using **pattern** and **exclude** options. The option **matching** specifies the type of search pattern use. Python users will find the extended regular expression syntax (marked as *extended*) as most familiar, while Bash users may want to use *wildcards* (glob patterns).

## <span id="examples">EXAMPLES</span>

All the following examples are using the **-d** flag to run in a *dry run* mode so that no maps are actually modified. Set all values 1 to NULL in all raster maps in the current mapset:

<div class="code">

    r.null.all setnull=1 -d

</div>

Change all NULL to zero in all raster maps in the current mapset which begin with letter t and their name contains at least one other character (using the extended regular expressions):

<div class="code">

    r.null.all null=0 pattern="^t.+" matching=extended -d

</div>

Set all values 0 to NULL in raster maps in the current mapset which do not end with the digit 1 (using the wildcards syntax):

<div class="code">

    r.null.all setnull=0 exclude="*1" matching=wildcards -d

</div>

Set all values 0 to NULL in raster maps in the current mapset which do not end with the digit 1 (using extended regular expressions):

<div class="code">

    r.null.all setnull=0 exclude=".*1" matching=extended -d

</div>

## <span id="see-also">SEE ALSO</span>

*[r.null](https://grass.osgeo.org/grass-stable/manuals/r.null.html), [g.proj.all](g.proj.all.html), [g.copyall](g.copyall.html), [g.rename.many](g.rename.many.html)*

## <span id="author">AUTHOR</span>

Vaclav Petras, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)

## SOURCE CODE

Available at: [r.null.all source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.null.all) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.null.all))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
