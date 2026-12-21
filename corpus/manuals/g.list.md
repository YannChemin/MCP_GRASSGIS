<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.list*** - Lists available GRASS data base files of the user-specified data type optionally using the search pattern.

## KEYWORDS

[general](general.html), [map management](topic_map_management.html), [list](keywords.html#list), [search](keywords.html#search)

## SYNOPSIS

<div id="name">

**g.list**  

</div>

**g.list --help**  

<div id="synopsis">

**g.list** \[-**iretmpf**\] **type**=*datatype*\[,*datatype*,...\] \[**pattern**=*string*\] \[**exclude**=*string*\] \[**mapset**=*name*\[,*name*,...\]\] \[**separator**=*character*\] \[**region**=*name*\] \[**output**=*name*\] \[**format**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-i**  
Ignore case

**-r**  
Use basic regular expressions instead of wildcards

**-e**  
Use extended regular expressions instead of wildcards

**-t**  
Print data types

**-m**  
Print fully-qualified map names (including mapsets)

**-p**  
Pretty printing in human readable format \[deprecated\]

This flag is deprecated and will be removed in a future release. The plain format will become the default. Use format="plain" to set it explicitly in a script.

**-f**  
Verbose listing (also list map titles) \[deprecated\]

This flag is deprecated and will be removed in a future release. Use the type-specific tool to obtain metadata, such as r.info and v.info.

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

**pattern**=*string*  
Map name search pattern (default: all)

**exclude**=*string*  
Map name exclusion pattern (default: none)

**mapset**=*name\[,*name*,...\]*  
Name of mapset to list (default: current search path)

'.' for current mapset; '\*' for all mapsets in location

**separator**=*character*  
Field separator

Special characters: pipe, comma, space, tab, newline

Default: *newline*

**region**=*name*  
Name of saved region for map search (default: not restricted)

'.' for current region; '\*' for default region

**output**=*name*  
Name for output file

If not given or '-' then standard output

**format**=*name*  
Output format

Options: *plain, shell, json*

**plain**: Human readable text output

**shell**: shell script style text output

**json**: JSON (JavaScript Object Notation)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#mapset-search-path" class="toc">Mapset search path</a>
  - <a href="#wildcards" class="toc">Wildcards</a>
  - <a href="#regular-expressions" class="toc">Regular expressions</a>
  - <a href="#extended-regular-expressions" class="toc">Extended regular expressions</a>
  - <a href="#maps-whose-region-overlaps-with-a-saved-region" class="toc">Maps whose region overlaps with a saved region</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*g.list* searches for data files matching a pattern given by wildcards or POSIX Extended Regular Expressions.

## <span id="notes">NOTES</span>

The output of *g.list* may be useful for other programs' parameter input (e.g. time series for *[r.series](r.series.html)*) when used with *separator=comma*.

## <span id="examples">EXAMPLES</span>

List all raster maps as continuous, sorted list:

<div class="code">

    g.list type=rast

</div>

List all vector maps as continuous, sorted list with MAPSET info (i.e. fully-qualified map names):

<div class="code">

    g.list type=vector -m

</div>

List all raster and vector maps ordered by mapset:

<div class="code">

    g.list type=raster -p

</div>

List all raster and vector maps as continuous, sorted list:

<div class="code">

    g.list type=rast,vect

</div>

List all available GRASS data base files:

<div class="code">

    g.list type=all

</div>

### <span id="mapset-search-path">Mapset search path</span>

If **mapset** is not specified, then *g.list* searches for data files in the mapsets that are included in the search path (defined by *[g.mapsets](g.mapsets.html)*). See `g.mapsets -p`.

<div class="code">

    g.list rast -p

    raster map(s) available in mapset <user1>:
    dmt
    ...
    raster map(s) available in mapset <PERMANENT>:
    aspect
    ...

</div>

Option **mapset**=. (one dot) lists only data files from the current mapset:

<div class="code">

    g.list rast mapset=.
    ...

</div>

Similarly, **mapset**=\* (one asterisk) prints data files from all available mapsets also including those that are not listed in the current search path (see `g.mapsets -l`).

<div class="code">

    g.list rast mapset=* -p

    raster map(s) available in mapset <landsat>:
    lsat5_1987_10
    ...
    raster map(s) available in mapset <user1>:
    dmt
    ...
    raster map(s) available in mapset <PERMANENT>:
    aspect
    ...

</div>

### <span id="wildcards">Wildcards</span>

List all vector maps starting with letter "r":

<div class="code">

    g.list type=vector pattern="r*"

</div>

List all vector maps starting with letter "r" or "a":

<div class="code">

    g.list type=vector pattern="[ra]*"

</div>

List all raster maps starting with "soil\_" or "landuse\_":

<div class="code">

    g.list type=raster pattern="{soil,landuse}_*"

</div>

List certain raster maps with one variable character/number:

<div class="code">

    g.list type=raster pattern="N45E00?.meters"

</div>

Use of **exclude** parameter:

<div class="code">

    # without exclude:
      g.list rast pat="r*" mapset=PERMANENT
      railroads
      roads
      rstrct.areas
      rushmore

    # exclude only complete word(s):
      g.list rast pat="r*" exclude=roads mapset=PERMANENT
      railroads
      rstrct.areas
      rushmore

    # exclude with wildcard:
      g.list rast pat="r*" exclude="*roads*" mapset=PERMANENT
      rstrct.areas
      rushmore

</div>

### <span id="regular-expressions">Regular expressions</span>

List all soil maps starting with "soils" in their name:

<div class="code">

    g.list -r type=raster pattern='^soils'

</div>

List "tmp" if "tmp" raster map exists:

<div class="code">

    g.list -r type=raster pattern='^tmp$'

</div>

List "tmp0" ..."tmp9" if corresponding vector map exists (each map name linewise):

<div class="code">

    g.list -r type=vector pattern='^tmp[0-9]$'

</div>

List "tmp0"..."tmp9" if corresponding vector map exists (each map name comma separated):

<div class="code">

    g.list -r type=vector separator=comma pattern='^tmp[0-9]$'

</div>

### <span id="extended-regular-expressions">Extended regular expressions</span>

List all precipitation maps for the years 1997-2012, comma separated:

<div class="code">

    g.list -e type=raster separator=comma pattern="precip_total.(199[7-9]|200[0-9]|201[0-2]).sum"

</div>

### <span id="maps-whose-region-overlaps-with-a-saved-region">Maps whose region overlaps with a saved region</span>

List all raster maps starting with "tmp\_" whose region overlaps with the region of "test" raster map:

<div class="code">

    g.region raster=test save=test_region
    g.list type=raster pattern='tmp_*' region=test_region

</div>

List "tmp0"..."tmp9" vector maps whose region overlaps with the current region:

<div class="code">

    g.list -r type=vector pattern='^tmp[0-9]$' region=.

</div>

List all raster and vector maps whose region overlaps with the default region of the PERMANENT mapset in the current project (DEFAULT_WIND):

<div class="code">

    g.list type=rast,vect region=*

</div>

Note that, without `region=*`, `g.list type=rast,vect` simply lists all available raster and vector maps from the current search path regardless of their region.

## <span id="see-also">SEE ALSO</span>

*[r.series](r.series.html), [t.list](t.list.html), [t.rast.list](t.rast.list.html), [t.vect.list](t.vect.list.html)*

[Regular expressions](https://en.wikipedia.org/wiki/Regular_expression) (aka regex) - from Wikipedia, the free encyclopedia

## <span id="author">AUTHOR</span>

Huidae Cho  
grass4u@gmail.com  
based on general/manage/cmd/list.c by Michael Shapiro

## SOURCE CODE

Available at: [g.list source code](https://github.com/OSGeo/grass/tree/main/general/g.list) ([history](https://github.com/OSGeo/grass/commits/main/general/g.list))

Latest change: Monday Oct 19 19:03:23 2026 in commit: 01eff84f8334af057c320de3d5bec179275dc9bc

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
