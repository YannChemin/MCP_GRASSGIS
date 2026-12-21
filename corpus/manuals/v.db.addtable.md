<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.db.addtable*** - Creates and connects a new attribute table to a given layer of an existing vector map.

## KEYWORDS

[vector](vector.html), [attribute table](topic_attribute_table.html), [database](keywords.html#database)

## SYNOPSIS

<div id="name">

**v.db.addtable**  

</div>

**v.db.addtable --help**  

<div id="synopsis">

**v.db.addtable** **map**=*name* \[**table**=*string*\] \[**layer**=*integer*\] \[**key**=*name*\] \[**columns**=*name type*\[,*name type*,...\]\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**table**=*string*  
Name of new attribute table (default: vector map name)

**layer**=*integer*  
Layer number where to add new attribute table

Default: *1*

**key**=*name*  
Name of key column

Must refer to an integer column

Default: *cat*

**columns**=*name type\[,*name type*,...\]*  
Name and type of the new column(s) ('name type \[,name type, ...\]')

Types depend on database backend, but all support VARCHAR(), INT, DOUBLE PRECISION and DATE. Example: 'label varchar(250), value integer'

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

*v.db.addtable* creates and adds a new attribute table to a given vector map. It links the table to the specified layer of the vector map. If the vector map is not yet linked to any table, new a database link is established based on the MAPSET database settings (see *db.connect*).

## <span id="notes">NOTES</span>

*v.db.addtable* is a front-end to *db.execute* to allow easier usage.

*v.db.addtable* will only insert category values into the table for those features which actually have a category value in the relevant layer. The user can add category values automatically by using *v.category* or manually with *[wxGUI vector digitizer](wxGUI.vdigit.html)* before running v.db.addtable. Or one can run v.db.addtable first and then use either a combinatino of *v.category* + *v.to.db* or *[wxGUI vector digitizer](wxGUI.vdigit.html)* to add the relevant lines to the table.

The supported types of columns depend on the database backend. However, all backends should support VARCHAR, INT, DOUBLE PRECISION and DATE.

The existing database connection(s) can be verified with *v.db.connect*.

## <span id="example">EXAMPLE</span>

Adding a new attribute table with a single column to default layer 1:  

<div class="code">

    g.copy vect=roadsmajor,myroads
    v.db.addtable myroads columns="slope double precision"
    v.db.connect -p myroads
    v.info -c myroads

</div>

Adding a new attribute table with two columns to layer 2:  

<div class="code">

    g.copy vect=roadsmajor,myroads
    v.db.addtable myroads columns="slope double precision, roadname varchar(15)" layer=2
    v.db.connect -p myroads
    v.info -c myroads
    v.info -c myroads layer=2

</div>

## <span id="see-also">SEE ALSO</span>

*[db.connect](db.connect.html), [db.droptable](db.droptable.html), [db.execute](db.execute.html), [v.db.connect](v.db.connect.html), [v.db.dropcolumn](v.db.dropcolumn.html), [v.db.droptable](v.db.droptable.html), [v.db.select](v.db.select.html), [v.db.update](v.db.update.html)*

*[GRASS SQL interface](sql.html)*

## <span id="author">AUTHOR</span>

Markus Neteler

## SOURCE CODE

Available at: [v.db.addtable source code](https://github.com/OSGeo/grass/tree/main/scripts/v.db.addtable) ([history](https://github.com/OSGeo/grass/commits/main/scripts/v.db.addtable))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
