<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.vect.db.select*** - Prints attributes of vector maps registered in a space time vector dataset.

## KEYWORDS

[temporal](temporal.html), [attribute table](topic_attribute_table.html), [vector](keywords.html#vector), [database](keywords.html#database), [select](keywords.html#select), [time](keywords.html#time)

## SYNOPSIS

<div id="name">

**t.vect.db.select**  

</div>

**t.vect.db.select --help**  

<div id="synopsis">

**t.vect.db.select** **input**=*name* \[**columns**=*name*\[,*name*,...\]\] **format**=*name* \[**separator**=*character*\] \[**layer**=*string*\] \[**where**=*sql_query*\] \[**t_where**=*sql_query*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*name* **\[required\]**  
Name of the input space time vector dataset

**columns**=*name\[,*name*,...\]*  
Name of attribute column(s)

**format**=*name* **\[required\]**  
Output format

Options: *plain, csv, json*

Default: *plain*

**plain**: Plain text output

**csv**: CSV (Comma Separated Values)

**json**: JSON (JavaScript Object Notation)

**separator**=*character*  
Field separator character between the output columns

Special characters: pipe, comma, space, tab, newline

Default:

**layer**=*string*  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

**t_where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword used in the temporal GIS framework

Example: start_time \> '2001-01-01 12:30:00'

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The module *t.vect.db.select* prints attributes of vector maps registered in a space time vector dataset.

## <span id="example">EXAMPLE</span>

The example is querying the *shoreline* space time dataset:

<div class="code">

    t.vect.db.select input=shoreline
    start_time|end_time|cat|DESCR|SOURCE|DATE
    1849|1873|1|T-736|NOAA/USGS|01/01/1858
    1849|1873|2|T-657|NOAA/USGS|01/01/1857
    1849|1873|3|T-381(2)|NOAA/USGS|01/01/1852
    1849|1873|4|T-381(1)|NOAA/USGS|01/01/1852
    1849|1873|5|T-381(1)|NOAA/USGS|01/01/1852
    ...
    2009||44|2009 USDA NAIP|2009-07-11|VA, SAND, Wet / Dry
    2009||45|2009 USDA NAIP|2009-07-11|Carolina Beach, SAND, Wet / Dry
    2009||46|2009 USDA NAIP|2009-07-11|Carolina Beach, REVETMENT-ROCK, Hard Structure
    2009||47|2009 USDA NAIP|2009-07-11|Fort Fisher, REVETMENT-ROCK, Hard Structure

</div>

In the following example it print only DATE and SOURCE columns for data before 1900-01-01.

<div class="code">

    t.vect.db.select input=shoreline column=DATE,SOURCE t_where="start_time < 1900"
    start_time|end_time|DATE|SOURCE
    1849|1873|01/01/1858|NOAA/USGS
    1849|1873|01/01/1857|NOAA/USGS
    1849|1873|01/01/1852|NOAA/USGS
    1849|1873|01/01/1852|NOAA/USGS
    ...
    1849|1873|01/01/1860|NOAA/USGS
    1849|1873|01/01/1860|NOAA/USGS
    1849|1873|01/01/1873|Coastal Carolina University
    1849|1873|01/01/1873|Coastal Carolina University
    1849|1873|01/01/1873|Coastal Carolina University

</div>

## <span id="see-also">SEE ALSO</span>

*[t.create](t.create.html), [t.info](t.info.html)*

## <span id="author">AUTHOR</span>

Sören Gebbert, Thünen Institute of Climate-Smart Agriculture

## SOURCE CODE

Available at: [t.vect.db.select source code](https://github.com/OSGeo/grass/tree/main/temporal/t.vect.db.select) ([history](https://github.com/OSGeo/grass/commits/main/temporal/t.vect.db.select))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
