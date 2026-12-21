<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***db.columns*** - List all columns for a given table.

## KEYWORDS

[database](database.html), [attribute table](topic_attribute_table.html)

## SYNOPSIS

<div id="name">

**db.columns**  

</div>

**db.columns --help**  

<div id="synopsis">

**db.columns** \[-**e**\] **table**=*name* \[**driver**=*name*\] \[**database**=*name*\] \[**separator**=*character*\] **format**=*name* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-e**  
Print type information about the columns

Print the name and the type of all the columns for a given table.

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

**table**=*name* **\[required\]**  
Name of attribute table

**driver**=*name*  
Name of database driver

Options: *dbf, odbc, ogr, sqlite*

Default: *sqlite*

**database**=*name*  
Name of database

Default: *\$GISDBASE/\$LOCATION_NAME/\$MAPSET/sqlite/sqlite.db*

**separator**=*character*  
Field separator

Special characters: pipe, comma, space, tab, newline

**format**=*name* **\[required\]**  
Output format

Options: *plain, csv, json, list*

Default: *plain*

**plain**: Configurable plain text output

**csv**: CSV (Comma Separated Values)

**json**: JSON (JavaScript Object Notation)

**list**: Output in list format

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#note" class="toc">NOTE</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#list-columns-of-a-postgresql-attribute-table" class="toc">List columns of a PostgreSQL attribute table</a>
  - <a href="#list-columns-from-shape-file-with-dbf-attribute-table" class="toc">List columns from Shape file with DBF attribute table</a>
  - <a href="#list-columns-of-table-in-sqlite-database" class="toc">List columns of table in SQLite database</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*db.columns* lists all columns for a give table. Connection to databases are supported through dbf, shp, odbc and pg drivers.

## <span id="note">NOTE</span>

If parameters for database connection are already set with [db.connect](db.connect.html), they are taken as default values and do not need to be specified each time.

## <span id="examples">EXAMPLES</span>

### <span id="list-columns-of-a-postgresql-attribute-table">List columns of a PostgreSQL attribute table</span>

<div class="code">

    db.columns table=zipcodes_wake driver=pg database=grassdb

</div>

*If the database parameters are already set, the columns can be listed directly*  

<div class="code">

    db.columns table=zipcodes_wake

</div>

### <span id="list-columns-from-shape-file-with-dbf-attribute-table">List columns from Shape file with DBF attribute table</span>

<div class="code">

    db.columns table=zipcodes_wake driver=dbf database=/grassdata/nc_spm_08/PERMANENT/dbf/

</div>

### <span id="list-columns-of-table-in-sqlite-database">List columns of table in SQLite database</span>

Note that the SQLite backend is the default setting.

<div class="code">

    db.columns driver=sqlite table=archsites database='$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db'

</div>

## <span id="see-also">SEE ALSO</span>

*[db.connect](db.connect.html), [db.describe](db.describe.html), [db.drivers](db.drivers.html), [db.droptable](db.droptable.html), [db.execute](db.execute.html), [db.login](db.login.html), [db.tables](db.tables.html), [GRASS SQL interface](sql.html)*

[GRASS SQL interface](sql.html)

## <span id="author">AUTHOR</span>

Radim Blazek, ITC-Irst, Trento, Italy

## SOURCE CODE

Available at: [db.columns source code](https://github.com/OSGeo/grass/tree/main/db/db.columns) ([history](https://github.com/OSGeo/grass/commits/main/db/db.columns))

Latest change: Friday Oct 16 06:49:33 2026 in commit: cbb8ab27f4de90e98b934442c9ee23562786b39e

------------------------------------------------------------------------

[Main index](index.html) \| [Database index](database.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
