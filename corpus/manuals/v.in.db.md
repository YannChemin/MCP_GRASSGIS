<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.in.db*** - Creates new vector (points) map from database table containing coordinates.

## KEYWORDS

[vector](vector.html), [import](topic_import.html), [database](keywords.html#database), [points](keywords.html#points)

## SYNOPSIS

<div id="name">

**v.in.db**  

</div>

**v.in.db --help**  

<div id="synopsis">

**v.in.db** \[-**t**\] **table**=*name* \[**driver**=*name*\] \[**database**=*name*\] **x**=*name* **y**=*name* \[**z**=*name*\] \[**key**=*name*\] \[**where**=*sql_query*\] **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-t**  
Use imported table as attribute table for new map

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

**table**=*name* **\[required\]**  
Input table name

**driver**=*name*  
Name of database driver

Options: *dbf, odbc, ogr, sqlite*

Default: *sqlite*

**database**=*name*  
Name of database

Default: *\$GISDBASE/\$LOCATION_NAME/\$MAPSET/sqlite/sqlite.db*

**x**=*name* **\[required\]**  
Name of column containing x coordinate

**y**=*name* **\[required\]**  
Name of column containing y coordinate

**z**=*name*  
Name of column containing z coordinate

**key**=*name*  
Name of column containing category number

Must refer to an integer column

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

**output**=*name* **\[required\]**  
Name for output vector map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#creating-a-map-from-postgresql-table" class="toc">Creating a map from PostgreSQL table</a>
  - <a href="#creating-a-map-from-postgis" class="toc">Creating a map from PostGIS</a>
  - <a href="#creating-a-map-from-open-document-spreadsheet-(ods)-file" class="toc">Creating a map from Open Document spreadsheet (ODS) file</a>
  - <a href="#creating-a-map-from-ms-excel-file" class="toc">Creating a map from MS Excel file</a>
  - <a href="#creating-a-map-from-dbf-table" class="toc">Creating a map from DBF table</a>
  - <a href="#creating-a-point-map-from-dbf-table-for-selected-records-only" class="toc">Creating a point map from DBF table for selected records only</a>
  - <a href="#creating-a-map-from-sqlite-table" class="toc">Creating a map from SQLite table</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.in.db* creates a new vector point map from database table or file containing coordinates.

## <span id="notes">NOTES</span>

If GRASS comes with [OGR](grass-ogr.html) support than *v.in.db* allows importing data from different input files, eg. CSV or MS Excel (assuming that GDAL/OGR library is compiled with this support).

*v.in.db* creates key column "cat" automatically when **key** option is not given. Note that this operation is possible to perform only when **-t** flag is not given. Currently, automated creation of key column is supported only when default DB driver for output vector map is [SQLite driver](grass-sqlite.html) otherwise **key** option must be specified by the user. Default DB driver is defined by *[db.connect](db.connect.html)*.

## <span id="examples">EXAMPLES</span>

### <span id="creating-a-map-from-postgresql-table">Creating a map from PostgreSQL table</span>

<div class="code">

    v.in.db driver=pg database="host=myserver.itc.it,dbname=mydb" \
            table=pat_stazioni x=east y=north z=quota key=id output=pat_stazioni

</div>

If an ID column is not present in the PostgreSQL table, a new column should be added. See [PostgreSQL DB driver](grass-pg.html) page for details.

### <span id="creating-a-map-from-postgis">Creating a map from PostGIS</span>

To extract coordinate values from PostGIS, functions have to be used:

<div class="code">

    v.in.db driver=pg database="host=myserver.itc.it,dbname=mydb" \
            table=station x="x(geom)" y="y(geom)" z="z(geom)" key=id out=meteostations

</div>

If an ID column is not present in the PostgreSQL table, a new column should be added. See [PostgreSQL DB driver](grass-pg.html) page for details.

Alternatively a vector point map can be imported from PostGIS database using *[v.in.ogr](v.in.ogr.html)*.

### <span id="creating-a-map-from-open-document-spreadsheet-(ods)-file">Creating a map from Open Document spreadsheet (ODS) file</span>

A new vector point map is created from given sheet in ODS file. The **database** option points to the ODS file. Option **table** is the name of selected spreadsheet list, the **key** option is the identifier column:

<div class="code">

    # preview table structure with OGR tool (table name is "Layer name" here):
    ogrinfo -al -so meteodata.ods

    # import sheet from ODS into map
    v.in.db key=ID table=mysheet x=long y=lat z=height output=meteodata \
             driver=ogr database=meteodata.ods

</div>

### <span id="creating-a-map-from-ms-excel-file">Creating a map from MS Excel file</span>

A new vector point map is created from given sheet in MS Excel file. The **database** option points to the file in MS Excel format. Option **table** is name of the selected spreadsheet "List1":

<div class="code">

    v.in.db table=List1 x=long y=lat z=height output=meteodata \
             driver=ogr database=meteodata.xls

</div>

Note that in this example the **key** option is omitted. In this case *v.in.db* tries to add key column automatically. This requires [SQLite](grass-sqlite.html) to be a default DB driver.

### <span id="creating-a-map-from-dbf-table">Creating a map from DBF table</span>

A new 3D point vector map is created from DBF table. Column 'idcol' contains unique row IDs. The **database** option is the directory where the DBF file is stored.

<div class="code">

    v.in.db driver=dbf database=/home/user/tables/ table=pointsfile x=x y=y z=z \
            key=idcol out=dtmpoints

</div>

To check result:

<div class="code">

    v.info dtmpoints
    v.info -c dtmpoints

</div>

If DB driver for output vector map is different from SQLite driver and an ID column is missing in the DBF file, it has to be added beforehand, e.g. with OpenOffice. Alternatively, import the table with *[db.in.ogr](db.in.ogr.html)* into GRASS and then with *v.in.db* from the imported table (*[db.in.ogr](db.in.ogr.html)* optionally adds an unique ID column).

### <span id="creating-a-point-map-from-dbf-table-for-selected-records-only">Creating a point map from DBF table for selected records only</span>

The user can import only selected vector points from a table using the **where** parameter (see above for general DBF handling):

<div class="code">

    v.in.db driver=dbf  database=/home/user/tables/ table=pointsfile x=x y=y z=z \
            key=idcol out=dtmpoints where="x NOT NULL and z > 100"

</div>

### <span id="creating-a-map-from-sqlite-table">Creating a map from SQLite table</span>

A new vector point map is created from table in SQLite database file. Column 'idcol' contains unique row IDs. The **database** option is the SQLite database file.

<div class="code">

    v.in.db driver=sqlite database=/home/user/tables/mysqlite.db table=pointsfile x=x y=y z=z \
            key=idcol out=dtmpoints

</div>

## <span id="see-also">SEE ALSO</span>

*[db.execute](db.execute.html), [db.in.ogr](db.in.ogr.html), [v.info](v.info.html), [v.in.geonames](v.in.geonames.html), [v.in.ogr](v.in.ogr.html), [v.to.db](v.to.db.html)*

[SQL support in GRASS](sql.html)

## <span id="authors">AUTHORS</span>

Radim Blazek  
Various updates for GRASS 7 by Martin Landa, Czech Technical University in Prague, Czech Republic

## SOURCE CODE

Available at: [v.in.db source code](https://github.com/OSGeo/grass/tree/main/vector/v.in.db) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.in.db))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
