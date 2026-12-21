<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***db.drivers*** - Lists all database drivers.

## KEYWORDS

[database](database.html), [connection settings](topic_connection_settings.html)

## SYNOPSIS

<div id="name">

**db.drivers**  

</div>

**db.drivers --help**  

<div id="synopsis">

**db.drivers** \[-**fp**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-f**  
Full output

**-p**  
Print drivers and exit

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

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*db.drivers* lists all database drivers (DBMI backends).

## <span id="example">EXAMPLE</span>

Show all installed GRASS database drivers:

<div class="code">

    db.drivers -p
    pg
    ogr
    sqlite
    dbf

</div>

## <span id="see-also">SEE ALSO</span>

*[db.connect](db.connect.html), [db.describe](db.describe.html), [db.droptable](db.droptable.html), [db.execute](db.execute.html), [db.login](db.login.html), [db.tables](db.tables.html), [GRASS SQL interface](sql.html)*

## <span id="author">AUTHOR</span>

Radim Blazek, ITC-Irst, Trento, Italy

## SOURCE CODE

Available at: [db.drivers source code](https://github.com/OSGeo/grass/tree/main/db/db.drivers) ([history](https://github.com/OSGeo/grass/commits/main/db/db.drivers))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Database index](database.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
