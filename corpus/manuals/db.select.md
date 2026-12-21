<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***db.select*** - Selects data from attribute table.  
Performs SQL query statement(s).

## KEYWORDS

[database](database.html), [attribute table](topic_attribute_table.html), [SQL](keywords.html#SQL)

## SYNOPSIS

<div id="name">

**db.select**  

</div>

**db.select --help**  

<div id="synopsis">

**db.select** \[-**cdvt**\] \[**sql**=*sql_query*\] \[**input**=*name*\] \[**table**=*name*\] \[**driver**=*name*\] \[**database**=*name*\] \[**separator**=*character*\] \[**vertical_separator**=*character*\] \[**null_value**=*string*\] \[**format**=*name*\] \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Do not include column names in output

**-d**  
Describe query only (don't run it)

**-v**  
Vertical output instead of horizontal \[deprecated\]

Use format=vertical instead.

**-t**  
Only test query, do not execute

**--overwrite**  
Allow output files to overwrite existing files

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
SQL SELECT statement

Example: select \* from towns where population \> 10000

**input**=*name*  
Name of file containing SQL select statement(s)

'-' for standard input

**table**=*name*  
Name of table to query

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

**vertical_separator**=*character*  
Vertical record separator (requires -v flag \[deprecated\] or format=vertical)

Special characters: pipe, comma, space, tab, newline

**null_value**=*string*  
String representing NULL value

**format**=*name*  
Output format

Options: *plain, csv, json, vertical*

**plain**: Configurable plain text output

**csv**: CSV (Comma Separated Values)

**json**: JSON (JavaScript Object Notation)

**vertical**: Plain text vertical output (instead of horizontal)

**output**=*name*  
Name for output file (if omitted or "-" output to stdout)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#note" class="toc">NOTE</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#basic-usage" class="toc">Basic usage</a>
  - <a href="#execute-multiple-sql-statements" class="toc">Execute multiple SQL statements</a>
  - <a href="#count-number-of-cases-falling-into-same-position" class="toc">Count number of cases falling into same position</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*db.select* prints result of selection from database based on SQL statement read from input file or from standard input to standard output. Each individual query has to be written on one single line and different queries have to be written on separate lines.

## <span id="note">NOTE</span>

If parameters for database connection are already set with *[db.connect](db.connect.html)*, they are taken as default values and do not need to be specified each time. Output will be displayed to standard output or can be directed to a file (option **output**).

## <span id="examples">EXAMPLES</span>

### <span id="basic-usage">Basic usage</span>

<div class="code">

    db.select sql="select * from roads"

</div>

or

<div class="code">

    echo "select * from roads" | db.select input=-

</div>

or

<div class="code">

    db.select input=file.sql

</div>

or

<div class="code">

    cat file.sql | db.select input=-

</div>

Select all from table roads:

<div class="code">

    db.select -c driver=odbc database=mydb table=hospitals \
              input=file.sql output=result.csv

</div>

Select some string attribute, exclude others:

<div class="code">

    db.select sql="SELECT * FROM archsites WHERE str1 <> 'No Name'"

</div>

Select some string attribute with ZERO length:

<div class="code">

    db.select sql="SELECT * FROM archsites WHERE str1 IS NULL"

</div>

Select coordinates from PostGIS table:

<div class="code">

    db.select sql="SELECT x(geo),y(geo) FROM localizzazione"

</div>

### <span id="execute-multiple-sql-statements">Execute multiple SQL statements</span>

<div class="code">

    cat file.sql
    SELECT * FROM busstopsall WHERE cat = 1
    SELECT cat FROM busstopsall WHERE cat > 4 AND cat < 8

    db.select input=file.sql

</div>

### <span id="count-number-of-cases-falling-into-same-position">Count number of cases falling into same position</span>

When multiple observation have the spatial coordinates, they can still be counted (if needed, coordinates can be uploaded to the attribute table by *v.to.db*:

<div class="code">

    db.select sql="SELECT long,lat,site_id,department,obs,COUNT(long) as count_cases \
                   FROM diseases GROUP BY long,lat"

</div>

## <span id="see-also">SEE ALSO</span>

*[db.connect](db.connect.html), [db.describe](db.describe.html), [db.drivers](db.drivers.html), [db.droptable](db.droptable.html), [db.execute](db.execute.html), [db.login](db.login.html), [db.tables](db.tables.html)*

*[GRASS SQL interface](sql.html)*

## <span id="authors">AUTHORS</span>

Original author unknown (probably CERL)  
Modifications by Radim Blazek, ITC-Irst, Trento, Italy  
Support for multiple statements by Martin Landa, Czech Technical University in Prague

## SOURCE CODE

Available at: [db.select source code](https://github.com/OSGeo/grass/tree/main/db/db.select) ([history](https://github.com/OSGeo/grass/commits/main/db/db.select))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Database index](database.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
