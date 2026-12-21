<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.connect*** - Prints/sets general temporal GIS database connection for current mapset.

## KEYWORDS

[temporal](temporal.html), [settings](topic_settings.html), [metadata](keywords.html#metadata)

## SYNOPSIS

<div id="name">

**t.connect**  

</div>

**t.connect --help**  

<div id="synopsis">

**t.connect** \[-**pcdg**\] \[**format**=*name*\] \[**driver**=*name*\] \[**database**=*name*\] \[**mapset**=*name*\[,*name*,...\]\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-p**  
Print current connection parameters and exit

**-c**  
Check connection parameters, set if uninitialized, and exit

**-d**  
Set from default settings and exit

Overwrite current settings if initialized

**-g**  
Print current connection parameters using shell style and exit \[deprecated\]

This flag is deprecated and will be removed in a future release. Use format=shell instead.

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

**format**=*name*  
Output format

Options: *plain, shell, json*

Default: *plain*

**plain**: Plain text output

**shell**: Shell script style output

**json**: JSON (JavaScript Object Notation)

**driver**=*name*  
Name of database driver

Options: *sqlite, pg*

Default: *sqlite*

**database**=*name*  
Name of database

Default: *\$GISDBASE/\$LOCATION_NAME/\$MAPSET/tgis/sqlite.db*

**mapset**=*name\[,*name*,...\]*  
Name of the mapset(s) to print the connection info for

'.' for current mapset; '\*' for all mapsets in the project. Requires format=json.

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#sqlite" class="toc">SQLite</a>
  - <a href="#postgresql" class="toc">PostgreSQL</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*t.connect* allows the user to set or print the temporal database connection.

The default setting is that the temporal database uses the *sqlite* backend, where the path to the SQLite database is set to "tgis/sqlite.db" in the current mapset directory. That way it will not interfere with the *sqlite* database used for vector attribute storage.

The **-p** flag will display the current temporal database connection parameters.

The **-pg** flag will display the current temporal database connection parameters using shell style.

The **-c** flag will silently check if the temporal database connection parameters have been set, and if not will set them to use GRASS's default values.

The **-d** flag will set the default TGIS connection parameters.

## <span id="notes">NOTES</span>

Setting the connection with *t.connect* will only store connection values in the mapset's \`VAR\` file. It will not test the connection for validity. Hence a database connection will not be established. Neither will *t.connect* create the temporal database. The temporal database will be created by the first run of a tool that creates SpaceTimeDataSets (STDS), either based on connection values set by *t.connect* or - if not defined - the global default (sqlite).

In case you have tens of thousands of maps to register in the temporal database or you need concurrent read and write access in the temporal database, consider to use a PostgreSQL connection instead.

Be aware that you have to set the PostgreSQL connection explicitly in every mapset that should store temporal information in the temporal database.

PostgreSQL and SQLite databases can not be mixed in a project.

## <span id="examples">EXAMPLES</span>

### <span id="sqlite">SQLite</span>

The SQLite database is created automatically when used the first time.

<div class="code">

    # use single quotes here
    t.connect driver=sqlite database='$GISDBASE/$LOCATION_NAME/PERMANENT/tgis/sqlite.db'
    t.connect -p
    t.info -s

</div>

### <span id="postgresql">PostgreSQL</span>

When using a PostgreSQL database, the user will need to specify the TGIS database connection for each mapset.

<div class="code">

    t.connect driver=pg database="dbname=grass_test user=soeren password=abcdefgh"
    t.connect -p
    t.info -s

</div>

## <span id="author">AUTHOR</span>

Soeren Gebbert, Thünen Institute of Climate-Smart Agriculture

## SOURCE CODE

Available at: [t.connect source code](https://github.com/OSGeo/grass/tree/main/temporal/t.connect) ([history](https://github.com/OSGeo/grass/commits/main/temporal/t.connect))

Latest change: Thursday Sep 03 22:11:51 2026 in commit: 985dd2421bb43d3805b709cd98cc06ee2ebae31a

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
