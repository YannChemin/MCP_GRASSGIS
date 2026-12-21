<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.db.renamecolumn*** - Renames a column in the attribute table connected to a given vector map.

## KEYWORDS

[vector](vector.html), [attribute table](topic_attribute_table.html), [database](keywords.html#database), [rename](keywords.html#rename)

## SYNOPSIS

<div id="name">

**v.db.renamecolumn**  

</div>

**v.db.renamecolumn --help**  

<div id="synopsis">

**v.db.renamecolumn** **map**=*name* \[**layer**=*string*\] **column**=*oldcol,newcol* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**column**=*oldcol,newcol* **\[required\]**  
Old and new name of the column (old,new)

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

*v.db.renamecolumn* renames a column in the attribute table connected to a given vector map. It automatically checks the connection for the specified layer.

## <span id="notes">NOTES</span>

If the map table is connected through the DBF or SQLite drivers, the renaming is internally done by adding a new column with new name, transferring the contents of the old column to the new column and dropping the old column. This is needed as DBF or SQLite do not support "ALTER TABLE" command to rename columns. Due to this the renamed column is found as last column of the table, it's original position cannot be maintained.

The SQLite driver will exit with an error if the column rename involves only a change of case, i.e., upper-to-lowercase, or lower-to-uppercase. The SQLite protocol considers "NAME" and "name" to be identical column names. In cases like these, the user should rename the original column to an intermediary name, then rename the intermediary to the final name.

## <span id="examples">EXAMPLES</span>

Renaming a column:  

<div class="code">

    g.copy vect=roadsmajor,myroads
    v.info -c myroads
    v.db.renamecolumn myroads column=ROAD_NAME,roadname
    v.info -c myroads

</div>

## <span id="see-also">SEE ALSO</span>

*[db.execute](db.execute.html), [v.db.addcolumn](v.db.addcolumn.html), [v.db.addtable](v.db.addtable.html), [v.db.connect](v.db.connect.html), [v.db.dropcolumn](v.db.dropcolumn.html), [v.db.droptable](v.db.droptable.html), [v.db.select](v.db.select.html), [v.db.update](v.db.update.html)*

*[GRASS SQL interface](sql.html)*

## <span id="author">AUTHOR</span>

Markus Neteler

## SOURCE CODE

Available at: [v.db.renamecolumn source code](https://github.com/OSGeo/grass/tree/main/scripts/v.db.renamecolumn) ([history](https://github.com/OSGeo/grass/commits/main/scripts/v.db.renamecolumn))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
