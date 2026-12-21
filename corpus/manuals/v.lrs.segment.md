<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.lrs.segment*** - Creates points/segments from input lines, linear reference system and positions read from stdin or a file.

## KEYWORDS

[vector](vector.html), [linear reference system](topic_linear_reference_system.html), [network](keywords.html#network)

## SYNOPSIS

<div id="name">

**v.lrs.segment**  

</div>

**v.lrs.segment --help**  

<div id="synopsis">

**v.lrs.segment** **input**=*name* **output**=*name* \[**llayer**=*string*\] \[**rsdriver**=*string*\] \[**rsdatabase**=*string*\] **rstable**=*string* \[**file**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of input vector map

Input vector map containing lines

**output**=*name* **\[required\]**  
Output vector map where segments will be written

**llayer**=*string*  
Layer number or name

Line layer

Default: *1*

**rsdriver**=*string*  
Driver name for reference system table

Options: *dbf, odbc, ogr, sqlite*

Default: *sqlite*

**rsdatabase**=*string*  
Database name for reference system table

Default: *\$GISDBASE/\$LOCATION_NAME/\$MAPSET/sqlite/sqlite.db*

**rstable**=*string* **\[required\]**  
Name of the reference system table

**file**=*name*  
Name of file containing segment rules. If not given, read from stdin.

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#todo" class="toc">TODO</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.lrs.segment* creates points/segments from input lines, linear reference system and positions read from `standard in` or a file.

The format is as follows:  

<div class="code">

    P <point_id> <line_id> <milepost>+<offset> [<side offset>]
    L <segment_id> <line_id> <milepost>+<offset> <milepost>+<offset> [<side offset>]

</div>

## <span id="notes">NOTES</span>

For more information and examples see the help page for *v.lrs.segment*'s sister module, *[v.segment](v.segment.html)*.

## <span id="example">EXAMPLE</span>

This example is written for the Spearfish dataset (it continues the example from *v.lrs.create*).

In this example, the 'route_lrs' shall be extended for a new position (point) along the LRS after bus stop 4:

<div class="code">

    # new point on LRS
    echo "P 7 22 4+180" | v.lrs.segment route_lrs out=route_lrs_new rstable=route_lrs

    g.region vector=route_lrs n=n+100 s=s-100 -p
    d.erase
    # existing LRS
    d.vect route_lrs
    d.vect busstops disp=attr attr=cat size=10 bg=white lcol=blue yref=bottom
    d.vect busstops icon=basic/circle fcol=blue
    db.select table=route_lrs

    # show modified map
    d.vect route_lrs_new col=red

</div>

## <span id="todo">TODO</span>

Figure out how to merge result into existing LRS map and table.

## <span id="see-also">SEE ALSO</span>

*[v.lrs.create](v.lrs.create.html), [v.lrs.where](v.lrs.where.html), [v.lrs.label](v.lrs.label.html), [v.segment](v.segment.html)*

*[LRS tutorial](lrs.html),  
[Introducing the Linear Reference System in GRASS](https://foss4g.asia/2004/Full%20Paper_PDF/Introducing%20the%20Linear%20Reference%20System%20in%20GRASS.pdf)*

## <span id="author">AUTHOR</span>

Radim Blazek

## SOURCE CODE

Available at: [v.lrs.segment source code](https://github.com/OSGeo/grass/tree/main/vector/v.lrs/v.lrs.segment) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.lrs/v.lrs.segment))

Latest change: Thursday Sep 03 22:10:13 2026 in commit: f80363fb6df198dc4e4e2f6e73d9f15382bb5ec6

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
