<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***db.dropcolumn*** - Drops a column from selected attribute table.

## KEYWORDS

[database](database.html), [attribute table](topic_attribute_table.html)

## SYNOPSIS

<div id="name">

**db.dropcolumn**  

</div>

**db.dropcolumn --help**  

<div id="synopsis">

**db.dropcolumn** \[-**f**\] **table**=*name* **column**=*name* \[**database**=*name*\] \[**driver**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-f**  
Force removal (required for actual deletion of files)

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
Name of attribute table

**column**=*name* **\[required\]**  
Name of attribute column

**database**=*name*  
Name of database

**driver**=*name*  
Name of database driver

Options: *dbf, odbc, ogr, sqlite, pg*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*db.dropcolumn* drops a column from an attribute table. If the **-f** force flag is not given then nothing is removed, instead a preview of the action to be taken is printed.

## <span id="notes">NOTES</span>

*db.dropcolumn* is a front-end to *db.execute* to allow easier usage with a special workaround for the SQLite driver to support column drop also for SQLite tables.

## <span id="example">EXAMPLE</span>

Dropping a column (North Carolina sample dataset):

<div class="code">

    # work on own copy
    g.copy vect=roadsmajor,myroads
    db.describe -c myroads

    # only shows what would happen:
    db.dropcolumn myroads column=SHAPE_LEN

    # actually drops the column
    db.dropcolumn -f myroads column=SHAPE_LEN

    db.describe -c myroads

</div>

## <span id="see-also">SEE ALSO</span>

*[db.describe](db.describe.html), [db.droptable](db.droptable.html), [db.execute](db.execute.html), [v.db.dropcolumn](v.db.dropcolumn.html), [GRASS SQL interface](sql.html)*

## <span id="author">AUTHOR</span>

Markus Neteler

## SOURCE CODE

Available at: [db.dropcolumn source code](https://github.com/OSGeo/grass/tree/main/scripts/db.dropcolumn) ([history](https://github.com/OSGeo/grass/commits/main/scripts/db.dropcolumn))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Database index](database.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
