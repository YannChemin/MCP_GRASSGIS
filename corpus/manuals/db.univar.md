<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***db.univar*** - Calculates univariate statistics on selected table column.

## KEYWORDS

[database](database.html), [statistics](topic_statistics.html), [attribute table](keywords.html#attribute%20table)

## SYNOPSIS

<div id="name">

**db.univar**  

</div>

**db.univar --help**  

<div id="synopsis">

**db.univar** \[-**eg**\] **table**=*name* **column**=*name* \[**database**=*name*\] \[**driver**=*name*\] \[**where**=*sql_query*\] \[**percentile**=*float*\[,*float*,...\]\] **format**=*name* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-e**  
Extended statistics (quartiles and 90th percentile)

**-g**  
Print stats in shell script style \[deprecated\]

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

**table**=*name* **\[required\]**  
Name of attribute table

**column**=*name* **\[required\]**  
Name of attribute column on which to calculate statistics (must be numeric)

**database**=*name*  
Name of database

**driver**=*name*  
Name of database driver

Options: *dbf, odbc, ogr, sqlite, pg*

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

**percentile**=*float\[,*float*,...\]*  
Percentile to calculate (requires extended statistics flag)

Options: *0-100*

Default: *90*

**format**=*name* **\[required\]**  
Output format

Options: *plain, json, shell*

Default: *plain*

**plain**: Plain text output

**json**: JSON (JavaScript Object Notation)

**shell**: Shell script style for Bash eval

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*db.univar* calculates basic univariate statistics for numeric attributes in a data table. It will calculate minimum, maximum, range, mean, standard deviation, variance, coefficient of variation, quartiles, median, and 90th percentile. It uses *db.select* to create list values for statistical calculations. *NOTES* If the database and driver are not specified, the default values set in *db.connect* will be used.

## <span id="example">EXAMPLE</span>

In this example, random points are sampled from the elevation map (North Carolina sample dataset) and univariate statistics performed:

<div class="code">

    g.region raster=elevation -p
    v.random output=samples n=100
    v.db.addtable samples column="heights double precision"
    v.what.rast samples raster=elevation column=heights
    v.db.select samples

    db.univar samples column=heights

</div>

## <span id="see-also">SEE ALSO</span>

*[v.db.univar](v.db.univar.html), [r.univar](r.univar.html), [v.univar](v.univar.html), [db.select](db.select.html), [d.vect.thematic](d.vect.thematic.html)*

## <span id="authors">AUTHORS</span>

Michael Barton, Arizona State University

and authors of *r.univar.sh*

## SOURCE CODE

Available at: [db.univar source code](https://github.com/OSGeo/grass/tree/main/scripts/db.univar) ([history](https://github.com/OSGeo/grass/commits/main/scripts/db.univar))

Latest change: Sunday Sep 06 06:13:13 2026 in commit: ed8cfd4343d33336e89ee89d341e747b7ba93b05

------------------------------------------------------------------------

[Main index](index.html) \| [Database index](database.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
