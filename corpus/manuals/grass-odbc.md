<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

## ODBC DATABASE DRIVER

<div class="toc">

#### Table of contents

- <a href="#supported-sql-commands" class="toc">Supported SQL commands</a>
- <a href="#operators-available-in-conditions" class="toc">Operators available in conditions</a>
- <a href="#example" class="toc">EXAMPLE</a>
  - <a href="#defining-the-odbc-connection" class="toc">Defining the ODBC connection</a>
  - <a href="#using-the-odbc-driver" class="toc">Using the ODBC driver</a>
- <a href="#see-also" class="toc">SEE ALSO</a>

</div>

Communication between GRASS and ODBC database for attribute management:

|                     |                   |                |                   |                  |
|:-------------------:|:-----------------:|:--------------:|:-----------------:|:----------------:|
| GRASS module \<-\>  |      \<--\>       | ODBC Interface |      \<--\>       |      RDBMS       |
|     ***GRASS***     | ***DBMI driver*** | ***unixODBC*** | ***ODBC driver*** | ***PostgreSQL*** |
|                     |                   |                |                   |   ***Oracle***   |
|                     |                   |                |                   |    ***...***     |

## <span id="supported-sql-commands">Supported SQL commands</span>

All SQL commands supported by ODBC.

## <span id="operators-available-in-conditions">Operators available in conditions</span>

All SQL operators supported by ODBC.

## <span id="example">EXAMPLE</span>

In this example we copy the dbf file of a SHAPE map into ODBC, then connect GRASS to the ODBC DBMS. Usually the table will be already present in the DBMS.

### <span id="defining-the-odbc-connection">Defining the ODBC connection</span>

#### MS-Windows

On MS-Windows, in order to be able to connect, the ODBC connection needs to be configured using dedicated tools (tool called "ODBC Data Source Administrator") and give a name to that connection. This name is then used as database name when accessing from a client via ODBC.

#### Linux

Configure ODBC driver for selected database (manually or with 'ODBCConfig'). ODBC drivers are defined in /etc/odbcinst.ini. Here an example:

<div class="code">

     [PostgreSQL]
     Description     = ODBC for PostgreSQL
     Driver          = /usr/lib/libodbcpsql.so
     Setup           = /usr/lib/libodbcpsqlS.so
     FileUsage       = 1

</div>

Create DSN (data source name). The DSN is used as database name in db.\* modules. Then DSN must be defined in \$HOME/.odbc.ini (for this user only) or in /etc/odbc.ini for (for all users) \[watch out for the database name which appears twice and also for the PostgreSQL protocol version\]. Omit blanks at the beginning of lines:

<div class="code">

     [grass6test]
     Description             = PostgreSQL
     Driver                  = PostgreSQL
     Trace                   = No
     TraceFile               =

     Database                = grass6test
     Servername              = localhost
     UserName                = neteler
     Password                =
     Port                    = 5432
     Protocol                = 8.0

     ReadOnly                = No
     RowVersioning           = No
     ShowSystemTables        = No
     ShowOidColumn           = No
     FakeOidIndex            = No
     ConnSettings            =

</div>

Configuration of an DSN without GUI is described on <https://www.unixodbc.org/odbcinst.html>, but odbc.ini and .odbc.ini may be created by the 'ODBCConfig' tool. You can easily view your DSN structure by 'DataManager'. Configuration with GUI is described on <https://www.unixodbc.org/doc/UserManual/>

To find out about your PostgreSQL protocol, run:  

<div class="code">

    psql -V

</div>

### <span id="using-the-odbc-driver">Using the ODBC driver</span>

Now create a new database if not yet existing:

<div class="code">

    db.createdb driver=odbc database=grass6test

</div>

To store a table 'mytable.dbf' (here: in current directory) into PostgreSQL through ODBC, run:

<div class="code">

    db.connect driver=odbc database=grass6test
    db.copy from_driver=dbf from_database=./ from_table=mytable \
            to_driver=odbc to_database=grass6test to_table=mytable

</div>

Next link the map to the attribute table (now the ODBC table is used, not the dbf file):

<div class="code">

    v.db.connect map=mytable.shp table=mytable key=ID \
                 database=grass6test driver=odbc
    v.db.connect -p

</div>

Finally a test: Here we should see the table columns (if the ODBC connection works):

<div class="code">

    db.tables -p
    db.columns table=mytable

</div>

Now the table name 'mytable' should appear.  
Doesn't work? Check with 'isql \<databasename\>' if the ODBC-PostgreSQL connection is really established.

Note that you can also connect mySQL, Oracle etc. through ODBC to GRASS.

You can also check the vector map itself concerning a current link to a table:

<div class="code">

    v.db.connect -p mytable.shp

</div>

which should print the database connection through ODBC to the defined RDBMS.

## <span id="see-also">SEE ALSO</span>

*[db.connect](db.connect.html), [v.db.connect](v.db.connect.html), [unixODBC web site](https://www.unixodbc.org), [SQL support in GRASS](sql.html)*

## SOURCE CODE

Available at: [ODBC DATABASE DRIVER source code](https://github.com/OSGeo/grass/tree/main/db/drivers/odbc) ([history](https://github.com/OSGeo/grass/commits/main/db/drivers/odbc))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
