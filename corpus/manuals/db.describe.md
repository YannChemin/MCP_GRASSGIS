<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***db.describe*** - Describes a table in detail.

## KEYWORDS

[database](database.html), [json](topic_json.html), [attribute table](keywords.html#attribute%20table)

## SYNOPSIS

<div id="name">

**db.describe**  

</div>

**db.describe --help**  

<div id="synopsis">

**db.describe** \[-**c**\] **table**=*name* \[**driver**=*name*\] \[**database**=*name*\] **format**=*name* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Print column names only instead of full column descriptions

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

**driver**=*name*  
Name of database driver

Options: *dbf, odbc, ogr, sqlite*

Default: *sqlite*

**database**=*name*  
Name of database

Default: *\$GISDBASE/\$LOCATION_NAME/\$MAPSET/sqlite/sqlite.db*

**format**=*name* **\[required\]**  
Output format

Options: *plain, json*

Default: *plain*

**plain**: Plain text output

**json**: JSON (JavaScript Object Notation)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#note" class="toc">NOTE</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#dbf-example" class="toc">DBF example</a>
  - <a href="#json-output" class="toc">JSON Output</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*db.describe* displays table information. If parameter **-c** is used only column names instead of full column descriptions is given.

## <span id="note">NOTE</span>

If parameters for database connection are already set with [db.connect](db.connect.html), they are taken as default values and do not need to be specified each time.

## <span id="examples">EXAMPLES</span>

*List column descriptions of table in SQLite database (note that this is the default setting)*  

<div class="code">

    db.describe driver=sqlite table=hospitals \
       database='$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db'

    # or simply
    db.describe myarchsites

</div>

### <span id="dbf-example">DBF example</span>

<div class="code">

    db.describe -c table=hospitals database='$GISDBASE/$LOCATION_NAME/PERMANENT/dbf/' \
                driver=dbf
    ncols: 16
    nrows: 160
    Column 1: cat:INTEGER:11
    Column 2: OBJECTID:INTEGER:11
    Column 3: AREA:DOUBLE PRECISION:20
    [...]

</div>

<div class="code">

    db.describe table=hospitals database='$GISDBASE/$LOCATION_NAME/PERMANENT/dbf/' \
                driver=dbf
    table:hospitals
    description:
    insert:yes
    delete:yes
    ncols:16
    nrows:160

    column:cat
    description:
    type:INTEGER
    len:11
    scale:0
    precision:10
    default:
    nullok:yes
    select:yes
    update:yes

    column:OBJECTID
    description:
    type:INTEGER
    [...]

</div>

### <span id="json-output">JSON Output</span>

<div class="code">

    db.describe table=hospitals format=json

</div>

<div class="code">

    {
        "table": "hospitals",
        "description": "",
        "insert": null,
        "delete": null,
        "ncols": 16,
        "nrows": 160,
        "columns": [
            {
                "position": 1,
                "column": "cat",
                "description": "",
                "type": "INTEGER",
                "length": 20,
                "scale": 0,
                "precision": 0,
                "default": null,
                "nullok": true,
                "select": null,
                "update": null
            },
            {
                "position": 2,
                "column": "OBJECTID",
                "description": "",
                "type": "INTEGER",
                "length": 20,
                "scale": 0,
                "precision": 0,
                "default": null,
                "nullok": true,
                "select": null,
                "update": null
            },
            {
                "position": 3,
                "column": "AREA",
                "description": "",
                "type": "DOUBLE PRECISION",
                "length": 20,
                "scale": 0,
                "precision": 0,
                "default": null,
                "nullok": true,
                "select": null,
                "update": null
            },
            {
                "position": 4,
                "column": "PERIMETER",
                "description": "",
                "type": "DOUBLE PRECISION",
                "length": 20,
                "scale": 0,
                "precision": 0,
                "default": null,
                "nullok": true,
                "select": null,
                "update": null
            },
            {
                "position": 5,
                "column": "HLS_",
                "description": "",
                "type": "INTEGER",
                "length": 20,
                "scale": 0,
                "precision": 0,
                "default": null,
                "nullok": true,
                "select": null,
                "update": null
            },
            {
                "position": 6,
                "column": "HLS_ID",
                "description": "",
                "type": "INTEGER",
                "length": 20,
                "scale": 0,
                "precision": 0,
                "default": null,
                "nullok": true,
                "select": null,
                "update": null
            },
            {
                "position": 7,
                "column": "NAME",
                "description": "",
                "type": "CHARACTER",
                "length": 45,
                "scale": 0,
                "precision": 0,
                "default": null,
                "nullok": true,
                "select": null,
                "update": null
            },
            {
                "position": 8,
                "column": "ADDRESS",
                "description": "",
                "type": "CHARACTER",
                "length": 35,
                "scale": 0,
                "precision": 0,
                "default": null,
                "nullok": true,
                "select": null,
                "update": null
            },
            {
                "position": 9,
                "column": "CITY",
                "description": "",
                "type": "CHARACTER",
                "length": 16,
                "scale": 0,
                "precision": 0,
                "default": null,
                "nullok": true,
                "select": null,
                "update": null
            },
            {
                "position": 10,
                "column": "ZIP",
                "description": "",
                "type": "CHARACTER",
                "length": 5,
                "scale": 0,
                "precision": 0,
                "default": null,
                "nullok": true,
                "select": null,
                "update": null
            },
            {
                "position": 11,
                "column": "COUNTY",
                "description": "",
                "type": "CHARACTER",
                "length": 12,
                "scale": 0,
                "precision": 0,
                "default": null,
                "nullok": true,
                "select": null,
                "update": null
            },
            {
                "position": 12,
                "column": "PHONE",
                "description": "",
                "type": "CHARACTER",
                "length": 14,
                "scale": 0,
                "precision": 0,
                "default": null,
                "nullok": true,
                "select": null,
                "update": null
            },
            {
                "position": 13,
                "column": "CANCER",
                "description": "",
                "type": "CHARACTER",
                "length": 4,
                "scale": 0,
                "precision": 0,
                "default": null,
                "nullok": true,
                "select": null,
                "update": null
            },
            {
                "position": 14,
                "column": "POLYGONID",
                "description": "",
                "type": "INTEGER",
                "length": 20,
                "scale": 0,
                "precision": 0,
                "default": null,
                "nullok": true,
                "select": null,
                "update": null
            },
            {
                "position": 15,
                "column": "SCALE",
                "description": "",
                "type": "DOUBLE PRECISION",
                "length": 20,
                "scale": 0,
                "precision": 0,
                "default": null,
                "nullok": true,
                "select": null,
                "update": null
            },
            {
                "position": 16,
                "column": "ANGLE",
                "description": "",
                "type": "DOUBLE PRECISION",
                "length": 20,
                "scale": 0,
                "precision": 0,
                "default": null,
                "nullok": true,
                "select": null,
                "update": null
            }
        ]
    }

</div>

## <span id="see-also">SEE ALSO</span>

*[db.columns](db.columns.html), [db.droptable](db.droptable.html), [db.execute](db.execute.html), [db.login](db.login.html), [db.tables](db.tables.html), [GRASS SQL interface](sql.html)*

## <span id="author">AUTHOR</span>

Radim Blazek, ITC-Irst, Trento, Italy

## SOURCE CODE

Available at: [db.describe source code](https://github.com/OSGeo/grass/tree/main/db/db.describe) ([history](https://github.com/OSGeo/grass/commits/main/db/db.describe))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Database index](database.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
