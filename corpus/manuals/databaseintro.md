<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

## Database management in GRASS

<div class="toc">

#### Table of contents

- <a href="#attribute-management-in-general" class="toc">Attribute management in general</a>
- <a href="#available-drivers" class="toc">Available drivers</a>
- <a href="#db-connection-management" class="toc">DB connection management</a>
- <a href="#attribute-data-import-and-export" class="toc">Attribute data import and export</a>
- <a href="#sql-commands" class="toc">SQL commands</a>
- <a href="#managing-the-default-dbmi-settings" class="toc">Managing the default DBMI settings</a>
- <a href="#creating-a-database" class="toc">Creating a database</a>
- <a href="#metadata" class="toc">Metadata</a>
- <a href="#table-maintenance" class="toc">Table maintenance</a>
- <a href="#database-schema" class="toc">Database Schema</a>
- <a href="#migrating-to-a-different-database-engine" class="toc">Migrating to a different database engine</a>
- <a href="#see-also" class="toc">See also</a>

</div>

### <span id="attribute-management-in-general">Attribute management in general</span>

GRASS can be linked to one or many database management systems (DBMS). The *db.\** set of commands provides basic SQL support for attribute management, while the *v.db.\** set of commands operates on the vector map (see [Vector introduction](vectorintro.html)).

### <span id="available-drivers">Available drivers</span>

Available drivers are listed in [SQL support in GRASS](sql.html).

**Notes**:  
The DBF driver provides only very limited SQL support (as DBF is not an SQL DB) while the other DBMS backends (such as SQLite, PostgreSQL, MySQL etc) provide full SQL support since the SQL commands are sent directly to the DBMS. For this reason, the SQLite driver is the default DBMI backend.

### <span id="db-connection-management">DB connection management</span>

The current database management settings are shown or modified with [db.connect](db.connect.html) for current mapset. Available DBMI drivers are listed with [db.drivers](db.drivers.html). Some DBMI backends require a user/password for driver/database to be set with [db.login](db.login.html). In order to test a driver, run [db.test](db.test.html).

### <span id="attribute-data-import-and-export">Attribute data import and export</span>

Attribute data can be imported with [db.in.ogr](db.in.ogr.html) from various formats and exported with [db.out.ogr](db.out.ogr.html). To internally copy a full table or selectively parts of it, use [db.copy](db.copy.html).

Further conversion tools:

- [MDB Tools](https://github.com/mdbtools/mdbtools): Convert MS-Access data to SQL, DBF, etc.
- [Using OpenOffice.org with SQL Databases](https://grasswiki.osgeo.org/wiki/Openoffice.org_with_SQL_Databases)

### <span id="sql-commands">SQL commands</span>

GRASS supports two main SQL operations, execution of an SQL statement ([db.execute](db.execute.html)) and selection of data from a table ([db.select](db.select.html)). See the [SQL help page](sql.html) for examples.

### <span id="managing-the-default-dbmi-settings">Managing the default DBMI settings</span>

Per default vector map attributes are stored in SQLite tables. This default definition can be modified with [db.connect](db.connect.html). If an external DBMS is used, [db.login](db.login.html) may be required.

### <span id="creating-a-database">Creating a database</span>

Specific commands are explained on the individual driver pages (these pages are only available if driver was compiled in this installation):

- DBF: see [DBF](grass-dbf.html) page
- SQLite: [SQLite](grass-sqlite.html) page
- mySQL: [mySQL](grass-mysql.html) and [meSQL](grass-mesql.html) pages
- ODBC: [ODBC](grass-odbc.html) page (connect to Oracle, etc.)
- PostgreSQL: [PostgreSQL](grass-pg.html) and PostGIS page

### <span id="metadata">Metadata</span>

All columns for a given table are listed with [db.columns](db.columns.html). The command [db.describe](db.describe.html) describes a table in detail. To list all available tables for a given database, run [db.tables](db.tables.html).

### <span id="table-maintenance">Table maintenance</span>

To drop a column from a selected attribute table, use [db.dropcolumn](db.dropcolumn.html). With [db.droptable](db.droptable.html) an attribute table can be deleted.

### <span id="database-schema">Database Schema</span>

Currently schema support only works for PostgreSQL connections. Default schema can be set with [db.connect](db.connect.html). Note that the default schema will be used by all db.\* modules.

[db.tables](db.tables.html) returns 'schema.table' if schemas are available in the database.

### <span id="migrating-to-a-different-database-engine">Migrating to a different database engine</span>

To migrate a GRASS database table (or a GRASS vector map) to a different DBMI engine, the best solution is to create a new MAPSET, define the DBMI settings accordingly with [db.connect](db.connect.html) and if needed, [db.login](db.login.html). Then the table of interest can be copied over with [db.copy](db.copy.html) from the original MAPSET. Likewise, a vector map including its table(s) are copied from the original MAPSET to the current MAPSET with [g.copy](g.copy.html).

### <span id="see-also">See also</span>

- [Introduction into raster data processing](rasterintro.html)
- [Introduction into 3D raster data (voxel) processing](raster3dintro.html)
- [Introduction into vector data processing](vectorintro.html)
- [Introduction into image processing](imageryintro.html)
- [Introduction into temporal data processing](temporalintro.html)
- [Projections and spatial transformations](projectionintro.html)

## SOURCE CODE

Available at: [Database management in GRASS source code](https://github.com/OSGeo/grass/tree/main/db) ([history](https://github.com/OSGeo/grass/commits/main/db))

Latest change: Friday Oct 16 06:49:33 2026 in commit: cbb8ab27f4de90e98b934442c9ee23562786b39e

------------------------------------------------------------------------

[Main index](index.html) \| [Database index](database.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
