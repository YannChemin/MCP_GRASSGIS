<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***db.tables*** - Lists all tables for a given database.

## KEYWORDS

[database](database.html), [attribute table](topic_attribute_table.html)

## SYNOPSIS

<div id="name">

**db.tables**  

</div>

**db.tables --help**  

<div id="synopsis">

**db.tables** \[-**ps**\] \[**driver**=*name*\] \[**database**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-p**  
Print tables and exit

**-s**  
System tables instead of user tables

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

**database**=*name*  
Name of database

Default: *\$GISDBASE/\$LOCATION_NAME/\$MAPSET/sqlite/sqlite.db*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#note" class="toc">NOTE</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#list-all-tables-if-database-connection-is-already-set" class="toc">List all tables if database connection is already set</a>
  - <a href="#list-all-dbf-tables" class="toc">List all DBF tables</a>
  - <a href="#list-all-tables-in-sqlite-database-(note-that-this-is-the-default-setting)" class="toc">List all tables in SQLite database (note that this is the default setting)</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*db.tables* lists all tables for a given database.

## <span id="note">NOTE</span>

If parameters for database connection are already set with [db.connect](db.connect.html), they are taken as default values and do not need to be specified each time.

## <span id="examples">EXAMPLES</span>

### <span id="list-all-tables-if-database-connection-is-already-set">List all tables if database connection is already set</span>

<div class="code">

    db.tables -p

</div>

### <span id="list-all-dbf-tables">List all DBF tables</span>

<div class="code">

    db.tables driver=dbf database=/grassdata/nc_spm_08/user1/PERMANENT/dbf

</div>

### <span id="list-all-tables-in-sqlite-database-(note-that-this-is-the-default-setting)">List all tables in SQLite database (note that this is the default setting)</span>

<div class="code">

    db.tables -p driver=sqlite database='$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db'

</div>

## <span id="see-also">SEE ALSO</span>

*[db.columns](db.columns.html), [db.droptable](db.droptable.html), [db.login](db.login.html), [db.execute](db.execute.html), [GRASS SQL interface](sql.html)*

## <span id="author">AUTHOR</span>

Unknown

## SOURCE CODE

Available at: [db.tables source code](https://github.com/OSGeo/grass/tree/main/db/db.tables) ([history](https://github.com/OSGeo/grass/commits/main/db/db.tables))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Database index](database.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
