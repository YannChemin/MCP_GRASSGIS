<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***db.login*** - Sets user/password for DB driver/database.

## KEYWORDS

[database](database.html), [connection settings](topic_connection_settings.html)

## SYNOPSIS

<div id="name">

**db.login**  

</div>

**db.login --help**  

<div id="synopsis">

**db.login** \[-**p**\] **driver**=*name* **database**=*name* \[**user**=*string*\] \[**password**=*string*\] \[**host**=*string*\] \[**port**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-p**  
Print connection settings and exit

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

**driver**=*name* **\[required\]**  
Name of database driver

Options: *dbf, odbc, ogr, sqlite*

Default: *sqlite*

**database**=*name* **\[required\]**  
Name of database

Default: *\$GISDBASE/\$LOCATION_NAME/\$MAPSET/sqlite/sqlite.db*

**user**=*string*  
Username

**password**=*string*  
Password

**host**=*string*  
Hostname

Relevant only for pg and mysql driver

**port**=*string*  
Port

Relevant only for pg and mysql driver

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#note" class="toc">NOTE</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*db.login* sets login parameters such an user name and optionally also a password, a hostname or a port for the connection to the selected **database** through the DB **driver**.

## <span id="note">NOTE</span>

Options **host** and **port** are related to only SQL database backends like [PostgreSQL](grass-pg.html), [MySQL](grass-mysql.html) or [ODBC](grass-odbc.html).

Note that the passwords are stored in a hidden, *unencrypted* file in the user account, specifically

- in the 'home' directory, i.e. `$HOME/.grass8/dblogin` (Unix-like systems)
- `%APPDATA%\Roaming\GRASS8\dblogin` (MS-Windows)

Only the file owner can access this file.

## <span id="examples">EXAMPLES</span>

Only username specified (assuming locally accessible PostgreSQL DB without password):

<div class="code">

    db.login driver=pg database=mydb

</div>

Username, password and hostname specified (note that the command lines history will store the password in this way):

<div class="code">

    db.login driver=pg database=mydb user=bacava password=secret host=db.example.com

</div>

Username and empty password specified:

<div class="code">

    db.login driver=pg database=mydb user=bacava password=""

</div>

## <span id="see-also">SEE ALSO</span>

*[db.connect](db.connect.html), [db.test](db.test.html), [db.tables](db.tables.html)*

[SQL support in GRASS](sql.html)

## <span id="author">AUTHOR</span>

Radim Blazek  
Support for hostname and port by Martin Landa, OSGeoREL, Czech Technical University in Prague, Czech Republic (GRASS 7.1)

## SOURCE CODE

Available at: [db.login source code](https://github.com/OSGeo/grass/tree/main/db/db.login) ([history](https://github.com/OSGeo/grass/commits/main/db/db.login))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Database index](database.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
