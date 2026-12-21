<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***db.execute*** - Executes any SQL statement.  
For SELECT statements use 'db.select'.

## KEYWORDS

[database](database.html), [attribute table](topic_attribute_table.html), [SQL](keywords.html#SQL)

## SYNOPSIS

<div id="name">

**db.execute**  

</div>

**db.execute --help**  

<div id="synopsis">

**db.execute** \[-**i**\] \[**sql**=*sql_query*\] \[**input**=*name*\] \[**driver**=*name*\] \[**database**=*name*\] \[**schema**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-i**  
Ignore SQL errors and continue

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

**sql**=*sql_query*  
SQL statement

Example: update rybniky set kapri = 'hodne' where kapri = 'malo'

**input**=*name*  
Name of file containing SQL statement(s)

'-' for standard input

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

*db.execute* allows the user to execute SQL statements.

## <span id="notes">NOTES</span>

*db.execute* only executes SQL statements and does not return any data. If you need data returned from the database, use *[db.select](db.select.html)*.

If parameters for database connection are already set with *[db.connect](db.connect.html)*, they are taken as default values and do not need to be specified each time.

If you have a large number of SQL commands to process, it is much faster to place all the SQL statements into a text file and use **input** file parameter than it is to process each statement individually in a loop. If multiple instruction lines are given, each SQL line must end with a semicolon.

Please see the individual *[GRASS SQL interface](sql.html)* for how to create a new database.

## <span id="examples">EXAMPLES</span>

Create a new table with columns 'cat' and 'soiltype':

<div class="code">

    db.execute sql="CREATE TABLE soils (cat integer, soiltype varchar(10))"

</div>

Create a new table using a file with SQL statements

<div class="code">

    db.execute driver=odbc database=grassdb input=file.sql

</div>

Insert new row into attribute table:

<div class="code">

    db.execute sql="INSERT INTO mysites (id,name,east,north) values (30,'Ala',1657340,5072301)"

</div>

Update attribute entries to new value based on SQL rule:

<div class="code">

    db.execute sql="UPDATE roads SET travelcost=5 WHERE cat=1"

</div>

Update attribute entries to new value based on SQL rule:

<div class="code">

    db.execute sql="UPDATE dourokukan SET testc=50 WHERE testc is NULL"

</div>

Delete selected rows from attribute table:

<div class="code">

    db.execute sql="DELETE FROM gsod_stationlist WHERE latitude < -91"

</div>

Add new column to attribute table:

<div class="code">

    db.execute sql="ALTER TABLE roads ADD COLUMN length double"

</div>

Column type conversion - update new column from existing column (all drivers except for DBF):

<div class="code">

    # 'z_value' is varchar and 'z' is double precision:
    echo "UPDATE geodetic_pts SET z = CAST(z_value AS numeric)" | db.execute input=-

</div>

Drop column from attribute table:

<div class="code">

    db.execute sql="ALTER TABLE roads DROP COLUMN length"

</div>

Drop table (not supported by all drivers):

<div class="code">

    db.execute sql="DROP TABLE fmacopy"

</div>

Update attribute with multiple SQL instructions in file (e.g., `file.sql`, instruction line must end with a semicolon):

<div class="code">

    UPDATE roads SET travelcost=5 WHERE cat=1;
    UPDATE roads SET travelcost=2 WHERE cat=2;

    db.execute input=file.sql

</div>

Join table 'myroads' to table 'extratab' based on common 'cat' column values (not supported by DBF driver):

<div class="code">

    db.execute sql="UPDATE extratab SET names=(SELECT label FROM myroads WHERE extratab.cat=myroads.cat)"

</div>

## <span id="see-also">SEE ALSO</span>

*[db.columns](db.columns.html), [db.describe](db.describe.html), [db.drivers](db.drivers.html), [db.droptable](db.droptable.html), [db.login](db.login.html), [db.select](db.select.html), [db.tables](db.tables.html),*

*[GRASS SQL interface](sql.html)*

## <span id="author">AUTHOR</span>

CERL

## SOURCE CODE

Available at: [db.execute source code](https://github.com/OSGeo/grass/tree/main/db/db.execute) ([history](https://github.com/OSGeo/grass/commits/main/db/db.execute))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Database index](database.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
