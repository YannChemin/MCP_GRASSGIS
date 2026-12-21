<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

## SQLite DATABASE DRIVER

<div class="toc">

#### Table of contents

- <a href="#creating-a-sqlite-database" class="toc">Creating a SQLite database</a>
- <a href="#connecting-grass-to-sqlite" class="toc">Connecting GRASS to SQLite</a>
- <a href="#supported-sql-commands" class="toc">Supported SQL commands</a>
- <a href="#operators-available-in-conditions" class="toc">Operators available in conditions</a>
- <a href="#browsing-table-data-in-db" class="toc">Browsing table data in DB</a>
- <a href="#see-also" class="toc">SEE ALSO</a>

</div>

The SQLite driver is the default DBMI backend.

## <span id="creating-a-sqlite-database">Creating a SQLite database</span>

GRASS is automatically creating the SQLite database if it is not yet existing when the first table is created in the SQLite database. It is sufficient to define the connection (see next step).

## <span id="connecting-grass-to-sqlite">Connecting GRASS to SQLite</span>

The database name 'sqlite.db' is at user's choice. Also the file storage location can be freely chosen. If the database does not exist, it will be automatically created when database content is created:

<div class="code">

    # example for storing DB in mapset directory (keep single quotes):
    db.connect driver=sqlite database='$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db'
    db.connect -p

</div>

## <span id="supported-sql-commands">Supported SQL commands</span>

All SQL commands supported by SQLite (for limitations, see SQLite help page: [SQL As Understood By SQLite](https://www.sqlite.org/lang.html) and [Unsupported SQL](https://www.sqlite.org/omitted.html)).

## <span id="operators-available-in-conditions">Operators available in conditions</span>

All SQL operators supported by SQLite.

## <span id="browsing-table-data-in-db">Browsing table data in DB</span>

A convenient SQLite front-end is [sqlitebrowser](https://sqlitebrowser.org/). To open a DB file stored within the current mapset, the following way is suggested (corresponds to above database connection):

<div class="code">

    # fetch GRASS variables as shell environment variables:
    eval `g.gisenv`
    # use double quotes:
    sqlitebrowser "$GISDBASE/$LOCATION_NAME/$MAPSET"/sqlite/sqlite.db

</div>

## <span id="see-also">SEE ALSO</span>

*[db.connect](db.connect.html), [db.execute](db.execute.html), [db.select](db.select.html)*  
  
*[SQL support in GRASS](sql.html)*  
  
*[SQLite web site](https://www.sqlite.org), [SQLite manual](https://www.sqlite.org/quickstart.html), [sqlite - Management Tools](https://www2.sqlite.org/cvstrac/wiki?p=ManagementTools)*

## SOURCE CODE

Available at: [SQLite DATABASE DRIVER source code](https://github.com/OSGeo/grass/tree/main/db/drivers/sqlite) ([history](https://github.com/OSGeo/grass/commits/main/db/drivers/sqlite))

Latest change: Saturday Oct 10 08:59:59 2026 in commit: 9c7baf5c41a8f22e2856d8b7ec3f4e03abf50fe1

------------------------------------------------------------------------

[Main index](index.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
