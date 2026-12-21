<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.db.dropcolumn*** - Drops a column from the attribute table connected to a given vector map.

## KEYWORDS

[vector](vector.html), [attribute table](topic_attribute_table.html), [database](keywords.html#database)

## SYNOPSIS

<div id="name">

**v.db.dropcolumn**  

</div>

**v.db.dropcolumn --help**  

<div id="synopsis">

**v.db.dropcolumn** **map**=*name* \[**layer**=*string*\] **columns**=*name*\[,*name*,...\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**layer**=*string*  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**columns**=*name\[,*name*,...\]* **\[required\]**  
Name of attribute column(s) to drop

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.db.dropcolumn* drops a column from the attribute table connected to a given vector map. It automatically checks the connection for the specified layer. *v.db.dropcolumn* omits to delete the 'cat' column which is relevant to keep the connection between vector map and table.

## <span id="notes">NOTES</span>

*v.db.dropcolumn* is a front-end to *db.execute* to allow easier usage.

The existing database connection(s) can be verified with *v.db.connect*.

## <span id="examples">EXAMPLES</span>

Dropping a column:  

<div class="code">

    g.copy vect=roadsmajor,myroads
    v.info -c myroads
    v.db.dropcolumn myroads column=SHAPE_LEN
    v.info -c myroads

</div>

## <span id="see-also">SEE ALSO</span>

*[db.connect](db.connect.html), [db.dropcolumn](db.dropcolumn.html), [db.execute](db.execute.html), [v.db.addcolumn](v.db.addcolumn.html), [v.db.connect](v.db.connect.html), [v.db.droptable](v.db.droptable.html), [v.db.select](v.db.select.html), [v.db.update](v.db.update.html)*

*[GRASS SQL interface](sql.html)*

## <span id="author">AUTHOR</span>

Markus Neteler

## SOURCE CODE

Available at: [v.db.dropcolumn source code](https://github.com/OSGeo/grass/tree/main/scripts/v.db.dropcolumn) ([history](https://github.com/OSGeo/grass/commits/main/scripts/v.db.dropcolumn))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
