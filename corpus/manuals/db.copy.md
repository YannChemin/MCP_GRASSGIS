<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***db.copy*** - Copy a table.  
Either 'from_table' (optionally with 'where') can be used or 'select' option, but not 'from_table' and 'select' at the same time.

## KEYWORDS

[database](database.html), [attribute table](topic_attribute_table.html), [SQL](keywords.html#SQL)

## SYNOPSIS

<div id="name">

**db.copy**  

</div>

**db.copy --help**  

<div id="synopsis">

**db.copy** \[**from_driver**=*name*\] \[**from_database**=*name*\] \[**from_table**=*name*\] \[**to_driver**=*name*\] \[**to_database**=*name*\] **to_table**=*name* \[**where**=*sql_query*\] \[**select**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**from_driver**=*name*  
Input driver name

Options: *dbf, odbc, ogr, sqlite*

Default: *sqlite*

**from_database**=*name*  
Input database name

Default: *\$GISDBASE/\$LOCATION_NAME/\$MAPSET/sqlite/sqlite.db*

**from_table**=*name*  
Input table name (only, if 'select' is not used)

**to_driver**=*name*  
Output driver name

Options: *dbf, odbc, ogr, sqlite*

Default: *sqlite*

**to_database**=*name*  
Output database name

Default: *\$GISDBASE/\$LOCATION_NAME/\$MAPSET/sqlite/sqlite.db*

**to_table**=*name* **\[required\]**  
Output table name

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

**select**=*string*  
Full select statement (only, if 'from_table' and 'where' is not used)

E.g.: SELECT dedek FROM starobince WHERE obec = 'Frimburg'

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#from-dbf-to-postgresql" class="toc">From DBF to PostgreSQL</a>
  - <a href="#from-postgresql-to-dbf" class="toc">From PostgreSQL to DBF</a>
  - <a href="#from-postgresql-to-postgresql-with-condition" class="toc">From PostgreSQL to PostgreSQL with condition</a>
  - <a href="#from-dbf-to-sqlite" class="toc">From DBF to SQLite</a>
  - <a href="#from-sqlite-to-dbf" class="toc">From SQLite to DBF</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*db.copy* allows the user to copy a table between two databases. Databases can be connected through different drivers (see examples below).

## <span id="notes">NOTES</span>

Attribute tables can be copied using *db.copy* and, when to be associated to a vector map, assigned to the map with *[v.db.connect](v.db.connect.html)*. Current connection settings are saved in the file *\$LOCATION/vector_map/dbln*.

## <span id="examples">EXAMPLES</span>

### <span id="from-dbf-to-postgresql">From DBF to PostgreSQL</span>

*Storing table 'geonames.dbf' (in current directory) into PostgreSQL through ODBC:*  

<div class="code">

    db.copy from_driver=dbf from_database='$GISDBASE/$LOCATION_NAME/PERMANENT/dbf' \
      from_table=geonames to_driver=pg to_database="host=pgserver,dbname=testdb" \
      to_table=geonames

</div>

### <span id="from-postgresql-to-dbf">From PostgreSQL to DBF</span>

<div class="code">

    db.copy from_driver=pg  from_database="host=pgserver.example.org,dbname=testdb" \
      from_table=origtable to_driver=dbf \
      to_database='$GISDBASE/$LOCATION_NAME/$MAPSET/dbf' to_table=origtable

</div>

### <span id="from-postgresql-to-postgresql-with-condition">From PostgreSQL to PostgreSQL with condition</span>

<div class="code">

    db.copy from_driver=pg  from_database="host=localhost,dbname=testdb" \
      from_table=geonames to_driver=pg to_database="host=localhost,dbname=testdb" \
      to_table=selection where="cat < 500"

</div>

### <span id="from-dbf-to-sqlite">From DBF to SQLite</span>

<div class="code">

    db.copy from_driver=dbf from_database='$GISDBASE/$LOCATION_NAME/PERMANENT/dbf' \
       from_table=geonames_features to_driver=sqlite \
       to_database='$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db' to_table=geonames_features

    # convenient viewer:
    sqlitebrowser $HOME/grassdata/nc_spm_08/user1/sqlite/sqlite.db

</div>

### <span id="from-sqlite-to-dbf">From SQLite to DBF</span>

<div class="code">

    db.copy from_driver=sqlite from_database='$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db' \
       from_table=ammprv to_driver=dbf to_database='$GISDBASE/$LOCATION_NAME/$MAPSET/dbf/' \
       to_table=ammprv

</div>

## <span id="see-also">SEE ALSO</span>

*[db.connect](db.connect.html), [db.drivers](db.drivers.html), [db.login](db.login.html), [v.db.connect](v.db.connect.html), [v.clean](v.clean.html)*

[GRASS SQL interface](sql.html)

## <span id="author">AUTHOR</span>

Radim Blazek, ITC-irst, Trento, Italy

## SOURCE CODE

Available at: [db.copy source code](https://github.com/OSGeo/grass/tree/main/db/db.copy) ([history](https://github.com/OSGeo/grass/commits/main/db/db.copy))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Database index](database.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
