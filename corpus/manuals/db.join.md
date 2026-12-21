<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***db.join*** - Joins a database table to another database table.

## KEYWORDS

[database](database.html), [attribute table](topic_attribute_table.html)

## SYNOPSIS

<div id="name">

**db.join**  

</div>

**db.join --help**  

<div id="synopsis">

**db.join** **table**=*name* **column**=*name* \[**database**=*name*\] \[**driver**=*name*\] **other_table**=*name* **other_column**=*name* \[**subset_columns**=*name*\[,*name*,...\]\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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
Table to which to join other table

**column**=*name* **\[required\]**  
Identifier column (e.g.: cat) in the table to be used for join

**database**=*name*  
Name of database

**driver**=*name*  
Name of database driver

Options: *dbf, odbc, ogr, sqlite, pg*

**other_table**=*name* **\[required\]**  
Other table name

**other_column**=*name* **\[required\]**  
Identifier column (e.g.: id) in the other table used for join

**subset_columns**=*name\[,*name*,...\]*  
Subset of columns from the other table

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*db.join* joins the content of one attribute table into another attribute table through common attributes.

## <span id="notes">NOTES</span>

*db.join* is a front-end to *db.execute* to allow easier usage. The attribute table must be stored in a SQL database (SQLite, PostgreSQL, MySQL, ODBC, ...). The DBF backend is not supported. Tables can be imported with *db.in.ogr*.

## <span id="examples">EXAMPLES</span>

<div class="code">

    # join soils_legend into mysoils attribute table
    db.join mysoils col=label otable=soils_legend ocol=shortname

    # verification of join
    db.select mysoils
    cat|label|id|shortname|longname
    1|Aab|||
    2|Ba|2|Ba|Barnum silt loam
    3|Bb|3|Bb|Barnum silt loam, channeled
    4|BcB|4|BcB|Boneek silt loam, 2 to 6
    5|BcC|5|BcC|Boneek silt loam, 6 to 9
    ...

</div>

## <span id="see-also">SEE ALSO</span>

*[db.execute](https://grass.osgeo.org/grass-stable/manuals/db.execute.html), [db.in.ogr](https://grass.osgeo.org/grass-stable/manuals/db.in.ogr.html), [db.select](https://grass.osgeo.org/grass-stable/manuals/db.select.html), [v.db.join](https://grass.osgeo.org/grass-stable/manuals/v.db.join.html), [v.db.update](https://grass.osgeo.org/grass-stable/manuals/v.db.update.html)  
[GRASS SQL interface](https://grass.osgeo.org/grass-stable/manuals/sql.html)*

## <span id="author">AUTHOR</span>

Markus Neteler

## SOURCE CODE

Available at: [db.join source code](https://github.com/OSGeo/grass-addons/tree/src/db/db.join) ([history](https://github.com/OSGeo/grass-addons/commits/src/db/db.join))

Latest change: Sunday Feb 15 05:33:58 2026 in commit: 14d04cbe0b53f8b0d1bebaf743ffc99bd151648a

------------------------------------------------------------------------

[Main index](index.html) \| [Database index](database.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
