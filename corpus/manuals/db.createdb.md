<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***db.createdb*** - Creates an empty database.

## KEYWORDS

[database](database.html), [attribute table](topic_attribute_table.html), [SQL](keywords.html#SQL)

## SYNOPSIS

<div id="name">

**db.createdb**  

</div>

**db.createdb --help**  

<div id="synopsis">

**db.createdb** **driver**=*name* **database**=*name* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
  - <a href="#create-a-new-sqlite-file-based-database" class="toc">Create a new SQLite file-based database</a>
  - <a href="#create-a-new-postgresql-database" class="toc">Create a new PostgreSQL database</a>
- <a href="#todo" class="toc">TODO</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*db.createdb* allows the user to create a new empty database through different drivers. A working database connection needs to be established, see *[db.login](db.login.html)*.

Currently only [SQLite](grass-sqlite.html) and [PostgreSQL](grass-pg.html) database drivers are supported.

## <span id="examples">EXAMPLES</span>

### <span id="create-a-new-sqlite-file-based-database">Create a new SQLite file-based database</span>

Note that the standard GRASS SQLite database is by default generated in the user's current mapset. This example shows an out-of-mapset database file creation:

<div class="code">

    db.createdb driver=sqlite database=/opt/sqlite.db

</div>

### <span id="create-a-new-postgresql-database">Create a new PostgreSQL database</span>

Create a new PostgreSQL database (after the PostgreSQL connection got established through the *pg* driver):

<div class="code">

    db.createdb driver=pg database=grassdb

</div>

Create a new PostgreSQL database (after the PostgreSQL connection got established through the *odbc* driver):

<div class="code">

    db.createdb driver=odbc database=grassdb

</div>

## <span id="todo">TODO</span>

Support other database drivers, too.

## <span id="see-also">SEE ALSO</span>

*[db.columns](db.columns.html), [db.connect](db.connect.html), [db.describe](db.describe.html), [db.drivers](db.drivers.html), [db.dropdb](db.dropdb.html), [db.droptable](db.droptable.html), [db.execute](db.execute.html), [db.login](db.login.html), [db.tables](db.tables.html)*

[GRASS SQL interface](sql.html)

## <span id="authors">AUTHORS</span>

Radim Blazek, ITC-Irst, Trento, Italy  
SQLite and PostgreSQL support by Martin Landa, Czech Technical University in Prague, Czech Republic

## SOURCE CODE

Available at: [db.createdb source code](https://github.com/OSGeo/grass/tree/main/db/db.createdb) ([history](https://github.com/OSGeo/grass/commits/main/db/db.createdb))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Database index](database.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
