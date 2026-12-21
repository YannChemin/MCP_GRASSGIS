<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***db.test*** - Test database driver, database must exist and set by db.connect.

## KEYWORDS

[database](database.html), [attribute table](topic_attribute_table.html)

## SYNOPSIS

<div id="name">

**db.test**  

</div>

**db.test --help**  

<div id="synopsis">

**db.test** **test**=*string* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**test**=*string* **\[required\]**  
Test name

Options: *test1*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*db.test* tests database driver and database server running set of SQL queries. Database must exist and connection must be set by *db.connect*.

## <span id="example">EXAMPLE</span>

Test current SQL backend driver:

<div class="code">

    db.connect -p
    db.test test=test1

</div>

## <span id="see-also">SEE ALSO</span>

*[GRASS SQL interface](sql.html), [db.connect](db.connect.html), [db.describe](db.describe.html), [db.drivers](db.drivers.html)*

## <span id="author">AUTHOR</span>

Radim Blazek

## SOURCE CODE

Available at: [db.test source code](https://github.com/OSGeo/grass/tree/main/scripts/db.test) ([history](https://github.com/OSGeo/grass/commits/main/scripts/db.test))

Latest change: Saturday Nov 14 16:24:34 2026 in commit: 369ad745aff1f424fb57e26d266d3738709a8ac5

------------------------------------------------------------------------

[Main index](index.html) \| [Database index](database.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
