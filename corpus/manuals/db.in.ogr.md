<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***db.in.ogr*** - Imports attribute tables in various formats.

## KEYWORDS

[database](database.html), [import](topic_import.html), [attribute table](keywords.html#attribute%20table)

## SYNOPSIS

<div id="name">

**db.in.ogr**  

</div>

**db.in.ogr --help**  

<div id="synopsis">

**db.in.ogr** **input**=*name* \[**gdal_config**=*string*\] \[**gdal_doo**=*string*\] \[**db_table**=*name*\] \[**output**=*name*\] \[**key**=*string*\] \[**encoding**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*name* **\[required\]**  
Table file to be imported or DB connection string

**gdal_config**=*string*  
GDAL configuration options

Comma-separated list of key=value pairs

**gdal_doo**=*string*  
GDAL dataset open options

Comma-separated list of key=value pairs

**db_table**=*name*  
Name of table from given DB to be imported

**output**=*name*  
Name for output table

**key**=*string*  
Name for auto-generated unique key column

**encoding**=*string*  
Encoding value for attribute data

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#import-csv-file" class="toc">Import CSV file</a>
  - <a href="#import-dbf-table" class="toc">Import DBF table</a>
  - <a href="#import-of-a-sqlite-table" class="toc">Import of a SQLite table</a>
  - <a href="#import-of-a-postgresql-table" class="toc">Import of a PostgreSQL table</a>
  - <a href="#import-xls-file" class="toc">Import XLS file</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*db.in.ogr* imports attribute tables in various formats as supported by the [OGR library](https://gdal.org/) on the local system (DBF, CSV, PostgreSQL, SQLite, MySQL, ODBC, etc.). Optionally a unique **key** (ID) column can be added to the table.

## <span id="examples">EXAMPLES</span>

### <span id="import-csv-file">Import CSV file</span>

Limited type recognition can be done for Integer, Real, String, Date, Time and DateTime columns through a descriptive file with same name as the CSV file, but .csvt extension (see details [here](https://gdal.org/en/stable/drivers/vector/csv.html)).

<div class="code">

    # NOTE: create koeppen_gridcode.csvt first for automated type recognition
    db.in.ogr input=koeppen_gridcode.csv output=koeppen_gridcode gdal_doo="AUTODETECT_TYPE=YES"
    db.describe koeppen_gridcode -c
    db.select table=koeppen_gridcode

</div>

### <span id="import-dbf-table">Import DBF table</span>

Import of a DBF table with additional unique key column (e.g., needed for *[v.in.db](v.in.db.html)*).

<div class="code">

    db.in.ogr input=/path/to/mydata.dbf output=census_raleigh key=myid
    db.describe -c census_raleigh

</div>

### <span id="import-of-a-sqlite-table">Import of a SQLite table</span>

<div class="code">

    db.in.ogr input=/path/to/sqlite.db db_table=census_raleigh output=census_raleigh

</div>

### <span id="import-of-a-postgresql-table">Import of a PostgreSQL table</span>

<div class="code">

    # HINT: if the database contains spatial tables, but you want to import a non-spatial
    table, set the environmental variable PG_LIST_ALL_TABLES to YES before importing

    db.in.ogr input="PG:host=localhost dbname=ecad user=neteler" \
              db_table=ecad_verona_tmean output=ecad_verona_tmean
    db.select table=ecad_verona_tmean
    db.describe -c ecad_verona_tmean

</div>

### <span id="import-xls-file">Import XLS file</span>

To force reading headers, define environmental variable `OGR_XLS_HEADERS='FORCE'`. Parameter **db_table** refers to the list within XLS file.

<div class="code">

    export OGR_XLS_HEADERS='FORCE'
    db.in.ogr input=address.xls db_table=address_data

</div>

## <span id="see-also">SEE ALSO</span>

*[db.select](db.select.html), [v.in.ogr](v.in.ogr.html), [v.in.db](v.in.db.html)*

[GRASS SQL interface](sql.html)

## <span id="author">AUTHOR</span>

Markus Neteler

## SOURCE CODE

Available at: [db.in.ogr source code](https://github.com/OSGeo/grass/tree/main/scripts/db.in.ogr) ([history](https://github.com/OSGeo/grass/commits/main/scripts/db.in.ogr))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Database index](database.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
