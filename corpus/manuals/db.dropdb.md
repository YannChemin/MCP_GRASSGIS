<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***db.dropdb*** - Removes an existing database.

## KEYWORDS

[database](database.html), [attribute table](topic_attribute_table.html), [SQL](keywords.html#SQL)

## SYNOPSIS

<div id="name">

**db.dropdb**  

</div>

**db.dropdb --help**  

<div id="synopsis">

**db.dropdb** **driver**=*name* **database**=*name* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**driver**=*name* **\[required\]**  
Name of database driver

Options: *dbf, odbc, ogr, sqlite*

Default: *sqlite*

**database**=*name* **\[required\]**  
Name of database

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#drop-(delete)-an-existing-database-connected-through-sqlite-driver" class="toc">Drop (delete) an existing database connected through SQLite driver</a>
  - <a href="#drop-an-existing-database-connected-through-postgresql-driver" class="toc">Drop an existing database connected through PostgreSQL driver</a>
- <a href="#todo" class="toc">TODO</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*db.dropdb* removes an existing database using given database **driver**. Currently only [SQLite](grass-sqlite.html) and [PostgreSQL](grass-pg.html) database drivers are supported.

## <span id="examples">EXAMPLES</span>

### <span id="drop-(delete)-an-existing-database-connected-through-sqlite-driver">Drop (delete) an existing database connected through SQLite driver</span>

Note that the standard GRASS SQLite database is by default found in the user's current mapset. This example shows an out-of-mapset database removal:

<div class="code">

    db.dropdb driver=sqlite database=/opt/sqlite.db

</div>

### <span id="drop-an-existing-database-connected-through-postgresql-driver">Drop an existing database connected through PostgreSQL driver</span>

<div class="code">

    db.dropdb driver=pg database=grassdb

</div>

## <span id="todo">TODO</span>

Support other database drivers, too.

## <span id="see-also">SEE ALSO</span>

*[db.createdb](db.createdb.html), [db.describe](db.describe.html), [db.droptable](db.droptable.html), [db.execute](db.execute.html), [db.login](db.login.html), [db.tables](db.tables.html)*

[GRASS SQL interface](sql.html)

## <span id="authors">AUTHORS</span>

Radim Blazek, ITC-Irst, Trento, Italy  
SQLite and PostgreSQL support by Martin Landa, Czech Technical University in Prague, Czech Republic

## SOURCE CODE

Available at: [db.dropdb source code](https://github.com/OSGeo/grass/tree/main/db/db.dropdb) ([history](https://github.com/OSGeo/grass/commits/main/db/db.dropdb))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Database index](database.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
