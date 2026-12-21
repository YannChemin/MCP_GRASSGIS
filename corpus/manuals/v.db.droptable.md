<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.db.droptable*** - Removes existing attribute table of a vector map.

## KEYWORDS

[vector](vector.html), [attribute table](topic_attribute_table.html), [database](keywords.html#database)

## SYNOPSIS

<div id="name">

**v.db.droptable**  

</div>

**v.db.droptable --help**  

<div id="synopsis">

**v.db.droptable** \[-**f**\] **map**=*name* \[**table**=*name*\] \[**layer**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-f**  
Force removal (required for actual deletion of table)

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

**map**=*name* **\[required\]**  
Name of vector map

Or data source for direct OGR access

**table**=*name*  
Table name (default: vector map name)

**layer**=*string*  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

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

*v.db.droptable* removes an existing attribute table from a given vector map linked at given layer. If the **-f** force flag is not given then nothing is removed.

## <span id="notes">NOTES</span>

*v.db.droptable* is a front-end to *db.execute* to allow easier usage.

The existing database connection(s) can be verified with *v.db.connect*.

## <span id="example">EXAMPLE</span>

Removing attribute table connected to layer 1:  

<div class="code">

    g.copy vect=roadsmajor,myroads
    v.db.droptable myroads
    v.db.droptable myroads -f
    v.db.connect -p myroads

</div>

## <span id="see-also">SEE ALSO</span>

*[db.connect](db.connect.html), [db.execute](db.execute.html), [v.db.addtable](v.db.addtable.html), [v.db.connect](v.db.connect.html), [v.db.dropcolumn](v.db.dropcolumn.html), [v.db.select](v.db.select.html), [v.db.update](v.db.update.html)*

*[GRASS SQL interface](sql.html)*

## <span id="author">AUTHOR</span>

Markus Neteler

## SOURCE CODE

Available at: [v.db.droptable source code](https://github.com/OSGeo/grass/tree/main/scripts/v.db.droptable) ([history](https://github.com/OSGeo/grass/commits/main/scripts/v.db.droptable))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
