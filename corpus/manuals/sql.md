<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

## SQL support in GRASS

<div class="toc">

#### Table of contents

- <a href="#database-drivers" class="toc">Database drivers</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#database-table-name-restrictions" class="toc">Database table name restrictions</a>
  - <a href="#database-table-column-types" class="toc">Database table column types</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#display-of-vector-feature-selected-by-attribute-query" class="toc">Display of vector feature selected by attribute query</a>
  - <a href="#example-of-pattern-matching" class="toc">Example of pattern matching</a>
  - <a href="#example-of-null-handling" class="toc">Example of null handling</a>
  - <a href="#update-of-attributes" class="toc">Update of attributes</a>
  - <a href="#example-of-changing-a-sql-type-(type-casting)" class="toc">Example of changing a SQL type (type casting)</a>
  - <a href="#example-of-concatenation-of-fields" class="toc">Example of concatenation of fields</a>
  - <a href="#example-of-conditions" class="toc">Example of conditions</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

Vector points, lines and areas usually have attribute data that are stored in DBMS. The attributes are linked to each vector object using a category number (attribute ID, usually the "cat" integer column). The category numbers are stored both in the vector geometry and the attribute table.

GRASS supports various RDBMS ([Relational database management system](https://en.wikipedia.org/wiki/Relational_database_management_system)) and embedded databases. SQL ([Structured Query Language](https://en.wikipedia.org/wiki/Sql)) queries are directly passed to the underlying database system. The set of supported SQL commands depends on the RDMBS and database driver selected.

## <span id="database-drivers">Database drivers</span>

The default database driver used by GRASS 8 is SQLite. GRASS handles multiattribute vector data by default. The *db.\** set of commands provides basic SQL support for attribute management, while the *v.db.\** set of commands operates on vector maps.

Note: The list of available database drivers can vary in various binary distributions of GRASS:

|                             |                                                            |                                             |
|-----------------------------|------------------------------------------------------------|---------------------------------------------|
| [sqlite](grass-sqlite.html) | Data storage in SQLite database files (default DB backend) | <https://sqlite.org/>                       |
| [dbf](grass-dbf.html)       | Data storage in DBF files                                  | <http://shapelib.maptools.org/dbf_api.html> |
| [pg](grass-pg.html)         | Data storage in PostgreSQL RDBMS                           | <https://postgresql.org/>                   |
| [mysql](grass-mysql.html)   | Data storage in MySQL RDBMS                                | <https://www.mysql.com/>                    |
| [odbc](grass-odbc.html)     | Data storage via UnixODBC (PostgreSQL, Oracle, etc.)       | <https://www.unixodbc.org/>                 |
| [ogr](grass-ogr.html)       | Data storage in OGR files                                  | [https://gdal.org/](https://gdal.org)       |

## <span id="notes">NOTES</span>

### <span id="database-table-name-restrictions">Database table name restrictions</span>

- No dots are allowed as SQL does not support '.' (dots) in table names.
- Supported table name characters are only:  
  <div class="code">

      [A-Za-z][A-Za-z0-9_]*

  </div>
- A table name must start with a character, not a number.
- Text-string matching requires the text part to be 'single quoted'. When run from the command line multiple queries should be contained in "double quotes". e.g.  
  <div class="code">

      d.vect map where="individual='juvenile' and area='beach'"

  </div>
- Attempts to use a reserved SQL word (depends on database backend) as column or table name will cause a "SQL syntax error".
- An error message such as "`dbmi: Protocol error`" either indicates an invalid column name or an unsupported column type (then the GRASS SQL parser needs to be extended).
- DBF column names are limited to 10 characters (DBF API definition).

### <span id="database-table-column-types">Database table column types</span>

The supported types of columns depend on the database backend. However, all backends should support VARCHAR, INT, DOUBLE PRECISION and DATE.

## <span id="examples">EXAMPLES</span>

### <span id="display-of-vector-feature-selected-by-attribute-query">Display of vector feature selected by attribute query</span>

Display all vector points except for *LAMAR* valley and *extensive trapping* (brackets are superfluous in this example):

<div class="code">

    g.region vector=schools_wake -p
    d.mon wx0
    d.vect roadsmajor

    # all schools
    d.vect schools_wake fcol=black icon=basic/diamond col=white size=13

    # numerical selection: show schools with capacity of above 1000 kids:
    d.vect schools_wake fcol=blue icon=basic/diamond col=white size=13 \
        where="CAPACITYTO > 1000"

    # string selection: all schools outside of Raleigh
    #   along with higher level schools in Raleigh
    d.vect schools_wake fcol=red icon=basic/diamond col=white size=13 \
        where="ADDRCITY <> 'Raleigh' OR (ADDRCITY = 'Raleigh' AND GLEVEL = 'H')"

</div>

Select all attributes from table where *CORECAPACI* column values are smaller than 200 (children):

<div class="code">

    # must be run from the mapset which contains the table
    echo "SELECT * FROM schools_wake WHERE CORECAPACI < 200" | db.select input=-

</div>

Example of subquery expressions from a list (not supported for DBF driver):

<div class="code">

    v.db.select schools_wake where="ADDRCITY IN ('Apex', 'Wendell')"

</div>

### <span id="example-of-pattern-matching">Example of pattern matching</span>

<div class="code">

    # field contains string:
    #  for DBF driver:
    v.extract schools_wake out=elementary_schools where="NAMELONG LIKE 'ELEM'"
    #  for SQLite driver:
    v.extract schools_wake out=rivers_noce where="DES LIKE '%NOCE%'"
    v.extract schools_wake out=elementary_schools where="NAMELONG LIKE '%ELEM%'"

    # match exactly number of characters (here: 2), does not work for DBF driver:
    v.db.select mysites where="id LIKE 'P__'"

    #define wildcard:
    v.db.select mysites where="id LIKE 'P%'"

</div>

### <span id="example-of-null-handling">Example of null handling</span>

<div class="code">

    v.db.addcolumn map=roads col="nulltest int"
    v.db.update map=roads col=nulltest value=1 where="cat > 2"
    d.vect roads where="nulltest is null"
    v.db.update map=roads col=nulltest value=2 where="cat <= 2"

</div>

### <span id="update-of-attributes">Update of attributes</span>

Examples of complex expressions in updates (using `v.db.*` modules):

<div class="code">

    v.db.addcolumn map=roads column="exprtest double precision"
    v.db.update map=roads column=exprtest value="cat/nulltest"
    v.db.update map=roads column=exprtest value="cat/nulltest+cat" where="cat=1"

    # using data from another column
    v.db.update map=roads column=exprtest qcolumn="(cat*100.)/SHAPE_LEN."

</div>

Examples of more complex expressions in updates (using `db.*` modules):

<div class="code">

    echo "UPDATE roads SET exprtest=null"
    echo "UPDATE roads SET exprtest=cat/2" | db.execute
    echo "UPDATE roads SET exprtest=cat/2+cat/3" | db.execute
    echo "UPDATE roads SET exprtest=NULL WHERE cat>2" | db.execute
    echo "UPDATE roads SET exprtest=cat/3*(cat+1) WHERE exprtest IS NULL" | db.execute"

</div>

Instead of creating and updating new columns with an expression, you can use the expression directly in a command:

<div class="code">

    d.vect roads where="(cat/3*(cat+1))>8"
    d.vect roads where="cat>exprtest"

</div>

### <span id="example-of-changing-a-sql-type-(type-casting)">Example of changing a SQL type (type casting)</span>

*Note: not supported for [DBF driver](grass-dbf.html).*

North Carolina data set: convert string column to double precision:

<div class="code">

    # first copy map into current mapset
    g.copy vect=geodetic_pts,mygeodetic_pts
    v.db.addcolumn mygeodetic_pts col="zval double precision"

    # the 'z_value' col contains 'N/A' strings, not to be converted
    v.db.update mygeodetic_pts col=zval \
                qcol="CAST(z_value AS double precision)" \
                where="z_value <> 'N/A'"

</div>

### <span id="example-of-concatenation-of-fields">Example of concatenation of fields</span>

*Note: not supported for [DBF driver](grass-dbf.html).*

<div class="code">

    v.db.update vectormap column=column3 qcolumn="column1 || column2"

</div>

### <span id="example-of-conditions">Example of conditions</span>

Conditions (like if statements) are usually written as CASE statement in SQL:

<div class="code">

    v.db.update vectormap column=species qcolumn="CASE WHEN col1 >= 12 THEN cat else NULL end"

    # a more complex example with nested conditions
    v.db.update vectormap column=species qcolumn="CASE WHEN col1 >= 1 THEN cat WHEN row = 13 then 0 ELSE NULL end"

</div>

## <span id="see-also">SEE ALSO</span>

*[db.connect](db.connect.html), [db.select](db.select.html), [db.execute](db.execute.html), [v.db.connect](v.db.connect.html), [v.db.select](v.db.select.html), [v.db.update](v.db.update.html)*

[Database management in GRASS](databaseintro.html), [Help pages for database modules](database.html)

## <span id="author">AUTHOR</span>

Radim Blazek

## SOURCE CODE

Available at: [SQL support in GRASS source code](https://github.com/OSGeo/grass/tree/main/lib/db/sqlp) ([history](https://github.com/OSGeo/grass/commits/main/lib/db/sqlp))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
