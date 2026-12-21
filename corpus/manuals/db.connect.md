<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***db.connect*** - Prints/sets general DB connection for current mapset.

## KEYWORDS

[database](database.html), [attribute table](topic_attribute_table.html), [connection settings](keywords.html#connection%20settings)

## SYNOPSIS

<div id="name">

**db.connect**  

</div>

**db.connect --help**  

<div id="synopsis">

**db.connect** \[-**pgcd**\] \[**driver**=*name*\] \[**database**=*name*\] \[**schema**=*name*\] \[**group**=*string*\] **format**=*name* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-p**  
Print current connection parameters and exit

**-g**  
Print current connection parameters using shell style and exit \[deprecated\]

This flag is deprecated and will be removed in a future release. Use format=shell instead.

**-c**  
Check connection parameters, set if uninitialized, and exit

**-d**  
Set from default settings and exit

Overwrite current settings if already initialized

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

**schema**=*name*  
Database schema

Do not use this option if schemas are not supported by driver/database server

**group**=*string*  
Default group of database users to which select privilege is granted

**format**=*name* **\[required\]**  
Output format

Options: *plain, shell, json*

Default: *plain*

**plain**: Plain text output

**shell**: shell script style output

**json**: JSON (JavaScript Object Notation)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#sqlite-(default-backend)" class="toc">SQLite (default backend)</a>
  - <a href="#postgresql-(local-connection)" class="toc">PostgreSQL (local connection)</a>
  - <a href="#postgresql-(network-connection)" class="toc">PostgreSQL (network connection)</a>
  - <a href="#mysql-(local-connection)" class="toc">MySQL (local connection)</a>
  - <a href="#mysql-(network-connection)" class="toc">MySQL (network connection)</a>
  - <a href="#odbc" class="toc">ODBC</a>
  - <a href="#dbf-(local,-not-recommended)" class="toc">DBF (local, not recommended)</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*db.connect* allows the user to set database connection parameters. These parameters are then taken as default values by modules so that the user does not need to enter the parameters each time.

The default database backend in GRASS is [SQLite](grass-sqlite.html) (since version 7).

## <span id="notes">NOTES</span>

Values are stored in the mapset's `VAR` file; the connection is not tested for validity.

The **-p** flag will display the current connection parameters.

The **-c** flag will silently check if the connection parameters have been set, and if not will set them to use GRASS's default values. (useful in scripts before you attempt to create a new database table)

To connect a vector map to a database table, use *[v.db.connect](v.db.connect.html)* or *[v.db.addtable](v.db.addtable.html)*.

## <span id="examples">EXAMPLES</span>

### <span id="sqlite-(default-backend)">SQLite (default backend)</span>

Local storage:  

<div class="code">

    db.connect -d
    db.connect -p
    db.tables -p

</div>

The SQLite database file is created automatically when used the first time.

See [SQLite](grass-sqlite.html) database driver for details.

### <span id="postgresql-(local-connection)">PostgreSQL (local connection)</span>

Local storage, database tables stored in database "mydb" (may require the use of *[db.login](db.login.html)*):  

<div class="code">

    db.connect driver=pg database=mydb
    db.login user=myname pass=secret
    db.connect -p
    db.tables -p

</div>

See [PostgreSQL](grass-pg.html) database driver for details.

### <span id="postgresql-(network-connection)">PostgreSQL (network connection)</span>

Network storage, database tables stored in database "mydb" (may require the use of *[db.login](db.login.html)*):  

<div class="code">

    db.connect driver=pg database=mydb
    db.login user=myname pass=secret host=myserver.com port=6666
    db.connect -p
    db.tables -p

</div>

See [PostgreSQL](grass-pg.html) database driver for details.

### <span id="mysql-(local-connection)">MySQL (local connection)</span>

Local storage, database tables stored in database "mydb" (may require the use of *[db.login](db.login.html)*):  

<div class="code">

    db.connect driver=mysql database=mydb
    db.login user=myname pass=secret
    db.connect -p
    db.tables -p

</div>

See [MySQL](grass-mysql.html) database driver for details.

### <span id="mysql-(network-connection)">MySQL (network connection)</span>

Network storage, database tables stored in database "mydb" (may require the use of *[db.login](db.login.html)*):  

<div class="code">

    db.connect driver=mysql database=mydb
    db.login user=myname pass=secret host=myserver.com
    db.connect -p
    db.tables -p

</div>

See [MySQL](grass-mysql.html) database driver for details.

### <span id="odbc">ODBC</span>

Network storage, database tables stored in database "mydb" (may require the use of *[db.login](db.login.html)*):  

<div class="code">

    db.connect driver=odbc database=mydb
    db.login user=myname pass=secret
    db.connect -p
    db.tables -p

</div>

See [ODBC](grass-odbc.html) database driver for details.

### <span id="dbf-(local,-not-recommended)">DBF (local, not recommended)</span>

Local storage (the dbf/ subdirectory in the mapset must exist or must be created by the user):  

<div class="code">

    db.connect driver=dbf database='$GISDBASE/$LOCATION_NAME/$MAPSET/dbf/'
    db.tables -p

</div>

See [DBF](grass-dbf.html) database driver for details.

## <span id="see-also">SEE ALSO</span>

*[db.columns](db.columns.html), [db.copy](db.copy.html), [db.drivers](db.drivers.html), [db.login](db.login.html), [db.tables](db.tables.html), [v.db.addtable](v.db.addtable.html), [v.db.connect](v.db.connect.html)*

[GRASS SQL interface](sql.html)

## <span id="authors">AUTHORS</span>

Main author: Radim Blazek, ITC-Irst, Trento, Italy  
GRASS 7 improvements: Martin Landa, Markus Metz

## SOURCE CODE

Available at: [db.connect source code](https://github.com/OSGeo/grass/tree/main/db/db.connect) ([history](https://github.com/OSGeo/grass/commits/main/db/db.connect))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Database index](database.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
