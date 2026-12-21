<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***db.databases*** - Lists all databases for a given driver and location.

## KEYWORDS

[database](database.html), [attribute table](topic_attribute_table.html), [SQL](keywords.html#SQL)

## SYNOPSIS

<div id="name">

**db.databases**  

</div>

**db.databases --help**  

<div id="synopsis">

**db.databases** \[**driver**=*name*\] \[**location**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**driver**=*name*  
Name of database driver

Options: *dbf, odbc, ogr, sqlite*

Default: *sqlite*

**location**=*name*  
Location

Path for SQLite driver, or connection string for PostgreSQL driver

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*db.databases* lists all databases for a given **driver** and optionally **location**.

## <span id="notes">NOTES</span>

Currently supported database drivers are *[SQLite](grass-sqlite.html)*, *[PostgreSQL](grass-pg.html)*, and *[ODBC](grass-odbc.html)*.

Default **location** for SQLite driver is the full path for the current mapset. For PostgreSQL driver it's empty connection string.

## <span id="examples">EXAMPLES</span>

List SQLite databases in the current mapset:

<div class="code">

    db.databases driver=sqlite

</div>

List SQLite databases in a given directory:

<div class="code">

    db.databases driver=sqlite location=/opt/sqlite

</div>

List PostgreSQL databases from database server running on given port:

<div class="code">

    db.databases driver=pg location="host=server_name port=5333"

</div>

## <span id="see-also">SEE ALSO</span>

*[db.columns](db.columns.html), [db.describe](db.describe.html), [db.drivers](db.drivers.html), [db.execute](db.execute.html), [db.login](db.login.html), [db.tables](db.tables.html)*

[GRASS SQL interface](sql.html)

## <span id="authors">AUTHORS</span>

Radim Blazek, ITC-Irst, Trento, Italy  
Updated for GRASS 7 by Martin Landa, Czech Technical University in Prague, Czech Republic

## SOURCE CODE

Available at: [db.databases source code](https://github.com/OSGeo/grass/tree/main/db/db.databases) ([history](https://github.com/OSGeo/grass/commits/main/db/db.databases))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Database index](database.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
