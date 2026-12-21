<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***db.droptable*** - Drops an attribute table.

## KEYWORDS

[database](database.html), [attribute table](topic_attribute_table.html)

## SYNOPSIS

<div id="name">

**db.droptable**  

</div>

**db.droptable --help**  

<div id="synopsis">

**db.droptable** \[-**f**\] \[**driver**=*name*\] \[**database**=*name*\] **table**=*name* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-f**  
Force removal (required for actual deletion of files)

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

**driver**=*name*  
Name of database driver

If not given then default driver is used

**database**=*name*  
Name of database

If not given then default database is used

**table**=*name* **\[required\]**  
Name of table to drop

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#removing-an-attribute-table-from-default-database" class="toc">Removing an attribute table from default database</a>
  - <a href="#removing-an-attribute-table-from-given-database" class="toc">Removing an attribute table from given database</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*db.droptable* drops an attribute table. If the **-f** force flag is not given then nothing is removed, instead a preview of the action to be taken is printed.

## <span id="notes">NOTES</span>

*db.droptable* is a front-end to *[db.execute](db.execute.html)* to allow easier usage. To some extent it is verified if the table is connected to a vector map to avoid accidental table removal.

## <span id="examples">EXAMPLES</span>

### <span id="removing-an-attribute-table-from-default-database">Removing an attribute table from default database</span>

<div class="code">

    # show default database
    db.connect -p

    # show available tables
    db.tables -p

    # this will show what would happen
    db.droptable table=sometable

    # actually drop the table
    db.droptable -f table=sometable

</div>

### <span id="removing-an-attribute-table-from-given-database">Removing an attribute table from given database</span>

*db.droptable* allows defining optionally **driver** and **database** options different from default connection settings (`db.connect -p`).

<div class="code">

    # drop the table from SQLite database
    db.droptable -f table=sometable driver=sqlite database=/opt/sqlite.db

</div>

## <span id="see-also">SEE ALSO</span>

*[db.dropdb](db.dropdb.html), [db.dropcolumn](db.dropcolumn.html), [db.execute](db.execute.html), [db.login](db.login.html), [db.connect](db.connect.html), [db.tables](db.tables.html), [db.describe](db.describe.html), [v.db.droptable](v.db.droptable.html),*

[GRASS SQL interface](sql.html)

## <span id="authors">AUTHORS</span>

Markus Neteler  
Driver and database options added by Martin Landa, Czech Technical University in Prague, Czech Republic

## SOURCE CODE

Available at: [db.droptable source code](https://github.com/OSGeo/grass/tree/main/scripts/db.droptable) ([history](https://github.com/OSGeo/grass/commits/main/scripts/db.droptable))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Database index](database.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
