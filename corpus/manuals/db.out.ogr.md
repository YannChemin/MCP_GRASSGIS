<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***db.out.ogr*** - Exports attribute tables into various formats.

## KEYWORDS

[database](database.html), [export](topic_export.html), [output](keywords.html#output), [attribute table](keywords.html#attribute%20table)

## SYNOPSIS

<div id="name">

**db.out.ogr**  

</div>

**db.out.ogr --help**  

<div id="synopsis">

**db.out.ogr** **input**=*name* **output**=*name* \[**layer**=*string*\] **format**=*string* \[**table**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
GRASS table name

Or data source for direct OGR access

**output**=*name* **\[required\]**  
Output table file name or DB connection string

**layer**=*string*  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**format**=*string* **\[required\]**  
Table format

Options: *CSV, DBF, GML, MySQL, PostgreSQL, SQLite*

Default: *CSV*

**table**=*name*  
Name for output table (default: input name)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#export-of-grass-attribute-table-to-a-csv-table-file-(default-format)" class="toc">Export of GRASS attribute table to a CSV table file (default format)</a>
  - <a href="#export-of-a-grass-attribute-table-to-a-dbf-table" class="toc">Export of a GRASS attribute table to a DBF table</a>
  - <a href="#export-of-grass-attribute-table-into-a-postgresql-table" class="toc">Export of GRASS attribute table into a PostgreSQL table</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*db.out.ogr* exports GRASS attribute tables into various formats as supported by the OGR driver on the local system (CSV, DBF, PostgreSQL, SQLite, MySQL, ODBC, etc.).

The *output* parameter is used to define the output file name (if the path is not defined, the module will attempt to write to the current directory). In case of a database connection as output, the connection string has to be specified.

The *layer* parameter is needed if the attribute table to be exported is linked as non-default layer to a vector map.

## <span id="examples">EXAMPLES</span>

### <span id="export-of-grass-attribute-table-to-a-csv-table-file-(default-format)">Export of GRASS attribute table to a CSV table file (default format)</span>

<div class="code">

    db.out.ogr input=precip_30ynormals output=precip_30ynormals.csv

</div>

### <span id="export-of-a-grass-attribute-table-to-a-dbf-table">Export of a GRASS attribute table to a DBF table</span>

<div class="code">

    db.out.ogr input=precip_30ynormals output=precip_30ynormals.dbf format=DBF

</div>

### <span id="export-of-grass-attribute-table-into-a-postgresql-table">Export of GRASS attribute table into a PostgreSQL table</span>

<div class="code">

    db.out.ogr input=precip_30ynormals \
               output="PG:host=localhost dbname=meteo user=neteler" \
               format=PostgreSQL
    # verify
    echo "SELECT * FROM precip_30ynormals" | psql meteo

</div>

## <span id="see-also">SEE ALSO</span>

*[db.tables](db.tables.html)*

*[GRASS SQL interface](sql.html)*

## <span id="authors">AUTHORS</span>

Markus Neteler  
Converted to Python by Glynn Clements

## SOURCE CODE

Available at: [db.out.ogr source code](https://github.com/OSGeo/grass/tree/main/scripts/db.out.ogr) ([history](https://github.com/OSGeo/grass/commits/main/scripts/db.out.ogr))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Database index](database.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
