<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.db.connect*** - Prints/sets DB connection for a vector map to attribute table.

## KEYWORDS

[vector](vector.html), [attribute table](topic_attribute_table.html), [database](keywords.html#database), [layer](keywords.html#layer)

## SYNOPSIS

<div id="name">

**v.db.connect**  

</div>

**v.db.connect --help**  

<div id="synopsis">

**v.db.connect** \[-**pgcd**\] **map**=*name* \[**driver**=*name*\] \[**database**=*name*\] \[**table**=*name*\] \[**key**=*name*\] \[**layer**=*string*\] \[**separator**=*character*\] \[**format**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-p**  
Print all map connection parameters and exit

**-g**  
Print all map connection parameters in a legacy format \[deprecated\]

Order: layer\[/layer name\] table key database driverThis flag is deprecated and will be removed in a future release. Use format=csv instead.

**-c**  
Print types/names of table columns for specified layer and exit

**-d**  
Delete connection for certain layer (not the table)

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

**map**=*name* **\[required\]**  
Name of vector map

Or data source for direct OGR access

**driver**=*name*  
Name of database driver

Options: *dbf, odbc, ogr, sqlite*

Default: *sqlite*

**database**=*name*  
Name of database

Default: *\$GISDBASE/\$LOCATION_NAME/\$MAPSET/sqlite/sqlite.db*

**table**=*name*  
Name of attribute table

**key**=*name*  
Name of key column

Must refer to an integer column

Default: *cat*

**layer**=*string*  
Layer number or name

Format: layer number\[/layer name\]

Default: *1*

**separator**=*character*  
Field separator for printing output

Special characters: pipe, comma, space, tab, newline

**format**=*name*  
Output format

Options: *plain, csv, json*

**plain**: Human readable text output

**csv**: CSV (Comma Separated Values)

**json**: JSON (JavaScript Object Notation)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#note" class="toc">NOTE</a>
- <a href="#example" class="toc">EXAMPLE</a>
  - <a href="#print-database-connection" class="toc">Print database connection</a>
  - <a href="#connect-vector-map-to-database-(dbf-driver)" class="toc">Connect vector map to database (DBF driver)</a>
  - <a href="#connect-vector-map-to-database-(sqlite-driver)" class="toc">Connect vector map to database (SQLite driver)</a>
  - <a href="#connect-vector-map-to-database-(mysql-driver)" class="toc">Connect vector map to database (MySQL driver)</a>
  - <a href="#connect-vector-map-to-database-(postgresql-driver)" class="toc">Connect vector map to database (PostgreSQL driver)</a>
  - <a href="#store-geometry-in-grass-but-attributes-in-postgresql" class="toc">Store geometry in GRASS but attributes in PostgreSQL</a>
  - <a href="#store-geometry-in-grass-but-attributes-in-postgis" class="toc">Store geometry in GRASS but attributes in PostGIS</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.db.connect* prints or sets database connection for a vector map. The user can add or remove link to attribute table on the certain layer.

## <span id="note">NOTE</span>

Connection information (driver, database, table, key) is stored for each map, in the file

<div class="code">

    <database>/<project>/<mapset>/vector/<map>/dbln

</div>

If parameters for database connection are already set with [db.connect](db.connect.html), they are taken as default values and do not need to be specified each time.

When printing database connection (*p* or *g* flag) the parameter *layer* is ignored, i.e. **all** connections are printed to the output.

**Attention:** Removing a vector map will also delete all tables linked to it! If you use [v.db.connect](db.connect.html) to link further tables to your map, it is advisable to make a copy from those tables first and connect the copied tables to the vector map (see also [v.overlay](v.overlay.html)).

## <span id="example">EXAMPLE</span>

Note: The default database backend setting is SQLite.

### <span id="print-database-connection">Print database connection</span>

Print all database connection parameters for vector map.

<div class="code">

    v.db.connect -p map=roads

</div>

Print column types and names of table linked to vector map.

<div class="code">

    v.db.connect -c map=roads

</div>

### <span id="connect-vector-map-to-database-(dbf-driver)">Connect vector map to database (DBF driver)</span>

Connect vector map to DBF table without or with variables.  

Using default DB connection:

<div class="code">

    v.db.connect map=vectormap table=table

</div>

Using hardcoded path to DBF directory (not recommended):  

<div class="code">

    v.db.connect map=vectormap table=table \
                 database=/home/user/grassdata/spearfish60/PERMANENT/dbf

</div>

Using variable as DBF directory definition, single quotes must be used:  

<div class="code">

    v.db.connect map=vectormap table=table \
                 database='$GISDBASE/$LOCATION_NAME/$MAPSET/dbf/'

</div>

Connect vector map layer 2 and key ID to database with variables (note: if needed, single quotes must be used for the *database* parameter):

<div class="code">

    v.db.connect map=vectormap table=table layer=2 key=ID

</div>

### <span id="connect-vector-map-to-database-(sqlite-driver)">Connect vector map to database (SQLite driver)</span>

Very similar to DBF driver example above.

<div class="code">

    db.connect driver=sqlite database='$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db'
    db.tables -p
    v.db.connect map=vectormap table=table driver=sqlite \
                 database='$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db'
    v.db.connect -p map=vectormap

</div>

### <span id="connect-vector-map-to-database-(mysql-driver)">Connect vector map to database (MySQL driver)</span>

<div class="code">

    # note: connection which requires password
    db.connect driver=mysql database="host=dbserver.foo.org,dbname=my_database"
    db.login user=joshua [password=xxx]
    # ... or enter password interactively.

    db.tables -p

    # connect external table to layer 2:
    v.db.connect map=my_map table=my_mysql_table key=baz layer=2
    v.db.connect -p my_map

</div>

### <span id="connect-vector-map-to-database-(postgresql-driver)">Connect vector map to database (PostgreSQL driver)</span>

<div class="code">

    # note: connection without password being asked
    v.db.connect map=vectormap table=table layer=1 key=oid driver=pg \
                 database="host=myserver.itc.it,dbname=mydb,user=name" \
                 table=mytable key=id

</div>

### <span id="store-geometry-in-grass-but-attributes-in-postgresql">Store geometry in GRASS but attributes in PostgreSQL</span>

This example illustrates a mixed data storage with possibility to update attributes in an external PostgreSQL database:

<div class="code">

    # Check current settings for attribute storage:
    db.connect -p

    # Import table from PostgreSQL to new map
    # (NOTE: output map name needs to be different from table name in
    #        case that GRASS is connected to PostgreSQL):
    v.in.db driver=pg database="host=localhost,dbname=meteo" \
            table=mytable x=lon y=lat key=cat out=mytable

    v.db.connect map=mytable -p

    # Cancel table connection between map and attribute table:
    v.db.connect map=mytable -d
    v.db.connect map=mytable -p

    # Drop table which was replicated due to import:
    db.tables -p
    echo "DROP TABLE mytable" | db.execute
    db.tables -p

    # reconnect map to table in PostgreSQL:
    v.db.connect map=mytable driver=pg database="host=localhost,dbname=meteo" \
            table=mytable key=cat

    # Now the geometry is stored in GRASS while the attributes are stored
    # in PostgreSQL.

</div>

An alternative is to create a "view" of only ID, x, y \[,z\] columns and to use [v.in.db](v.in.db.html) on this view, then connect the original table to the geometry. This will be faster if the original table is very large.

### <span id="store-geometry-in-grass-but-attributes-in-postgis">Store geometry in GRASS but attributes in PostGIS</span>

This example illustrated a mixed data storage with possibility top update attributes in external PostGIS database:

<div class="code">

    # Check current settings for attribute storage:
    db.connect -p

    # Import table from PostGIS to new map
    # (NOTE: output map name needs to be different from table name in
    #        case that GRASS is connected to PostGIS):
    v.in.db driver=pg database="host=localhost,dbname=meteo" \
            table=mytable x="x(geom)" y="y(geom)" key=cat out=mytable

    v.db.connect map=mytable -p

    # Cancel table connection between map and attribute table:
    v.db.connect map=mytable -d
    v.db.connect map=mytable -p

    # Drop table which was replicated due to import:
    db.tables -p
    echo "DROP TABLE mytable" | db.execute
    db.tables -p

    # reconnect map to table in PostGIS:
    v.db.connect map=mytable driver=pg database="host=localhost,dbname=meteo" \
            table=mytable key=cat

    # Now the geometry is stored in GRASS while the attributes are stored
    # in PostGIS.

</div>

## <span id="see-also">SEE ALSO</span>

*[db.connect](db.connect.html), [db.copy](db.copy.html), [db.tables](db.tables.html), [v.db.addtable](v.db.addtable.html), [v.db.droptable](v.db.droptable.html), [v.db.addcolumn](v.db.addcolumn.html), [v.db.dropcolumn](v.db.dropcolumn.html), [v.external](v.external.html), [v.in.db](v.in.db.html), [v.overlay](v.overlay.html)*

*[GRASS SQL interface](sql.html)*

## <span id="author">AUTHOR</span>

Radim Blazek, ITC-Irst, Trento, Italy

## SOURCE CODE

Available at: [v.db.connect source code](https://github.com/OSGeo/grass/tree/main/vector/v.db.connect) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.db.connect))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
