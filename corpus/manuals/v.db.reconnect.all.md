<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.db.reconnect.all*** - Reconnects attribute tables for all vector maps from the current mapset to a new database.

## KEYWORDS

[vector](vector.html), [attribute table](topic_attribute_table.html), [database](keywords.html#database), [DBF](keywords.html#DBF), [SQLite](keywords.html#SQLite)

## SYNOPSIS

<div id="name">

**v.db.reconnect.all**  

</div>

**v.db.reconnect.all --help**  

<div id="synopsis">

**v.db.reconnect.all** \[-**cd**\] \[**old_database**=*name*\] \[**old_schema**=*name*\] \[**new_driver**=*string*\] \[**new_database**=*name*\] \[**new_schema**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Copy attribute tables to the target database if not exist

**-d**  
Delete attribute tables from the source database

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

**old_database**=*name*  
Name of source database

**old_schema**=*name*  
Name of source database schema

Do not use this option if schemas are not supported by driver/database server

**new_driver**=*string*  
Name for target driver

**new_database**=*name*  
Name for target database

**new_schema**=*name*  
Name for target database schema

Do not use this option if schemas are not supported by driver/database server

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#reconnect-dbf-attribute-tables-to-sqlite-database" class="toc">Reconnect DBF attribute tables to SQLite database</a>
  - <a href="#convert-dbf-attribute-tables-to-sqlite-database" class="toc">Convert DBF attribute tables to SQLite database</a>
  - <a href="#convert-grass-6-vector-map-to-grass-7-including-attribute-transfer-from-dbf-to-sqlite" class="toc">Convert GRASS 6 vector map to GRASS 7 including attribute transfer from DBF to SQLite</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.db.reconnect.all* changes database connection of all layers of all vector maps in the current mapset from the source (**old_database**) to the target (**new_database**) database. If a link does not match the **old_database** it is left untouched.

If no new database is given, the default datase of the mapset is used as printed by `db.connect -g`. If no old database is given, all layers without a link in the new database will be liniked to the new database. If an old database is given, only links in the old database will be changed.

Optionally attribute tables in **new_database** can be created if not exist by **-c** flag. In this case *v.db.reconnect.all* also tries to create an index on key column (usually "cat" column).

## <span id="notes">NOTES</span>

The value of the **old_database** option needs to be the exact string which appears as the fourth field printed by `v.db.connect -g`.

<div class="code">

    v.db.connect -g map=census
    1/census|census|cat|/home/user/grassdata/nc_spm_base/PERMANENT/dbf/|dbf

</div>

*v.db.reconnect.all* respect also variables to be substituted. In the example above, database `/home/user/grassdata/nc_spm_base/PERMANENT/dbf/` can be also defined as `'$GISDBASE/$LOCATION_NAME/$MAPSET/dbf/'` (see examples).

Attribute tables from **old_database** are after reconnecting left untouched. *v.db.reconnect.all* deletes those tables automatically only when **-d** flag is given.

Also note that *v.db.reconnect.all* doesn't change default database driver or database (`db.connect -p`). Default database connection settings for newly created attribute data can be defined by *[db.connect](db.connect.html)*.

## <span id="examples">EXAMPLES</span>

In the examples below are assumed, that attribute tables are linked to the vector maps through [DBF](grass-dbf.html) database driver.

### <span id="reconnect-dbf-attribute-tables-to-sqlite-database">Reconnect DBF attribute tables to SQLite database</span>

Reconnect [DBF](grass-dbf.html) attribute tables linked to the vector maps in the current mapset to [SQLite](grass-sqlite.html) database:

<div class="code">

    v.db.reconnect.all old_database='$GISDBASE/$LOCATION_NAME/$MAPSET/dbf/' \
     new_driver=sqlite new_database='$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db'

</div>

If attribute table doesn't exist in the target database (**new_database**) then the module prints an error message.

### <span id="convert-dbf-attribute-tables-to-sqlite-database">Convert DBF attribute tables to SQLite database</span>

For coping DBF tables to SQLite database and reconnecting them for all vector maps in the current mapset must be defined also **-c** flag.

<div class="code">

    v.db.reconnect.all -c old_database='$GISDBASE/$LOCATION_NAME/$MAPSET/dbf/' \
     new_driver=sqlite new_database='$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db'

</div>

or alternatively

<div class="code">

    # set default connection (sqlite)
    db.connect -d
    # verify default connection
    db.connect -g
    # reconnect
    v.db.reconnect.all -c old_database='$GISDBASE/$LOCATION_NAME/$MAPSET/dbf/'

</div>

To automatically remove original DBF attribute tables after reconnecting the vector maps use **-d** flag. Note that attribute tables will be deleted *permanently* from the source database. This option should be used very carefully!

### <span id="convert-grass-6-vector-map-to-grass-7-including-attribute-transfer-from-dbf-to-sqlite">Convert GRASS 6 vector map to GRASS 7 including attribute transfer from DBF to SQLite</span>

To become usable in GRASS 7, all vector maps in a mapset need to be updated:

<div class="code">

    # first rebuild topology for all vector maps
    v.build.all

    # set new default db connection (to SQLite default)
    db.connect -d

    # copy attribute tables from old DB to new SQLite DB, delete old tables in DBF format
    v.db.reconnect.all -cd

</div>

## <span id="see-also">SEE ALSO</span>

*[v.db.connect](v.db.connect.html), [db.connect](db.connect.html), [db.copy](db.copy.html), [db.createdb](db.createdb.html), [db.droptable](db.droptable.html)*

*[GRASS SQL interface](sql.html)*

## <span id="authors">AUTHORS</span>

Radim Blazek  
Major update by Martin Landa, Czech Technical University in Prague, Czech Republic

## SOURCE CODE

Available at: [v.db.reconnect.all source code](https://github.com/OSGeo/grass/tree/main/scripts/v.db.reconnect.all) ([history](https://github.com/OSGeo/grass/commits/main/scripts/v.db.reconnect.all))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
