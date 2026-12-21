<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

## DBF DATABASE DRIVER

<div class="toc">

#### Table of contents

- <a href="#defining-the-dbf-driver" class="toc">Defining the DBF driver</a>
- <a href="#creating-a-dbf-table" class="toc">Creating a DBF table</a>
- <a href="#supported-sql-commands-by-dbf-driver" class="toc">Supported SQL commands by DBF driver</a>
- <a href="#operators-available-in-conditions" class="toc">Operators available in conditions</a>
- <a href="#limitations-of-the-dbf-driver" class="toc">LIMITATIONS OF THE DBF DRIVER</a>
- <a href="#error-messages" class="toc">ERROR MESSAGES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>

</div>

The DBF driver is a file based attribute table driver.

## <span id="defining-the-dbf-driver">Defining the DBF driver</span>

The DBF driver is a file based driver, in theory no user interaction is required. However, if the settings should be set back from a different driver to the DBF driver, the following step is required:

<div class="code">

    # keep single quotes:
    db.connect driver=dbf database='$GISDBASE/$LOCATION_NAME/$MAPSET/dbf/'
    db.connect -p

</div>

The dbf/ subdirectory in the mapset must exist or must be created by the user.

## <span id="creating-a-dbf-table">Creating a DBF table</span>

DBF tables are created by GRASS when generating a vector map with attributes and having defined the DBF as attribute driver.

If a DBF table has to be created manually, [db.execute](db.execute.html) can be used or a spreadsheet application. Also [db.copy](db.copy.html) is sometimes useful as well as [db.in.ogr](db.in.ogr.html) to import external tables.

## <span id="supported-sql-commands-by-dbf-driver">Supported SQL commands by DBF driver</span>

<div class="code">

      ALTER TABLE table ADD [COLUMN] columndef
      ALTER TABLE table DROP COLUMN colname
      CREATE TABLE table ( columndefs )
      DROP TABLE table
      SELECT columns FROM table
      SELECT columns FROM table WHERE condition
      SELECT columns FROM table ORDER BY column
      DELETE FROM table
      DELETE FROM table WHERE condition
      INSERT INTO table VALUES (value1[,value2,...])
      INSERT INTO table ( column1[,column2,...] ) VALUES (value1[,value2,...])
      UPDATE table SET assignment1[,assignment2,...]
      UPDATE table SET assignment1[,assignment2,...] WHERE condition

</div>

## <span id="operators-available-in-conditions">Operators available in conditions</span>

<div class="code">

      "="  : equal
      "<"  : smaller than
      "<=" : smaller/equal than
      ">"  : larger than
      ">=" : larger/equal than
      "<>" : not equal
      "~"  : Substring matching  (non-standard SQL)
      "%"  : Substring matching  (limited functionality)

</div>

Arithmetic expressions using constants and field values are allowed in condition clauses and in the RHS of assignments.  
Usual precedence rules and bracketing (using '(' and ')') are supported.  
Type conversion is performed if necessary (experimental).

Conditions allow boolean expressions using the AND, OR and NOT operators, with the usual precedence rules.

NULLs can be tested by 'colname IS NULL' in conditions. The negation is 'colname NOT NULL'.

Sorting: Empty fields in a character column are sorted to the end.

## <span id="limitations-of-the-dbf-driver">LIMITATIONS OF THE DBF DRIVER</span>

The DBF driver supports only a **few SQL statements** since the DBF tables are intended for simple table storage. DBF column names are limited to 10 characters (as defined in the DBF specifications). For example,

- aggregate functions (sum, count, min, max,...) are **not** supported in SELECT clauses;
- mathematic functions (sin, cos, exp, log,...) are **not** supported in expressions;
- SQL query with IN are **not** supported.

## <span id="error-messages">ERROR MESSAGES</span>

An error message such as:

<div class="code">

    DBMI-DBF driver error:
    SQL parser error: syntax error, unexpected NAME processing 'IN'..

</div>

indicates that an unsupported SQL statement (here, 'IN') was used. The only solution is to switch the DBMI backend to a real SQL engine (SQLite, PostgreSQL, MySQL etc.). See [SQL support in GRASS](sql.html).

An error message such as:

<div class="code">

    DBMI-DBF driver error:
    SQL parser error: syntax error, unexpected DESC, expecting NAME processing 'DESC'

</div>

indicates that a column name corresponds to a reserved SQL word (here: 'DESC'). A different column name should be used. If this happens during import with *v.in.ogr*, the *cnames* parameter can be used to assign different column names on the fly.

## <span id="see-also">SEE ALSO</span>

*[db.connect](db.connect.html), [SQL support in GRASS](sql.html)  
[DBF Specifications](http://shapelib.maptools.org/dbf_api.html) (Shapelib)*

## SOURCE CODE

Available at: [DBF DATABASE DRIVER source code](https://github.com/OSGeo/grass/tree/main/db/drivers/dbf) ([history](https://github.com/OSGeo/grass/commits/main/db/drivers/dbf))

Latest change: Saturday Oct 10 08:59:59 2026 in commit: 9c7baf5c41a8f22e2856d8b7ec3f4e03abf50fe1

------------------------------------------------------------------------

[Main index](index.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
