<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.db.univar*** - Calculates univariate statistics on selected table column for a GRASS vector map.

## KEYWORDS

[vector](vector.html), [statistics](topic_statistics.html), [attribute table](keywords.html#attribute%20table)

## SYNOPSIS

<div id="name">

**v.db.univar**  

</div>

**v.db.univar --help**  

<div id="synopsis">

**v.db.univar** \[-**eg**\] **map**=*name* \[**layer**=*string*\] **column**=*name* \[**where**=*sql_query*\] \[**percentile**=*float*\[,*float*,...\]\] **format**=*name* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**map**=*name* **\[required\]**  
Name of vector map

Or data source for direct OGR access

**layer**=*string*  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**column**=*name* **\[required\]**  
Name of attribute column on which to calculate statistics (must be numeric)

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
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#univariate-statistics-on-attribute-table-column" class="toc">Univariate statistics on attribute table column</a>
  - <a href="#univariate-statistics-on-randomly-sampled-data-points" class="toc">Univariate statistics on randomly sampled data points</a>
  - <a href="#json-output" class="toc">JSON output</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.db.univar* calculates basic univariate statistics for numeric attributes in a vector attribute table. It will calculate minimum, maximum, range, mean, standard deviation, variance, coefficient of variation, quartiles, median, and 90th percentile.

*v.db.univar* uses *db.univar* which in turn uses *db.select* to get the attribute values on which it calculates the statistics. This means that statistics are calculated based on the entries in the attribute table, not based on the features in the map. One attribute value is read from each line in the attribute table, whether there are no, one or several features with the category value referenced by that line, or whether any features have more than one category value. For feature-based, instead of attribute table-based, univariate statistics on attributes see [v.univar](v.univar.html).

## <span id="notes">NOTES</span>

A database connection must be defined for the selected vector layer.

## <span id="examples">EXAMPLES</span>

### <span id="univariate-statistics-on-attribute-table-column">Univariate statistics on attribute table column</span>

In this example, the 30 years precipitation data table is statistically analysed (North Carolina sample dataset) and univariate statistics performed:

<div class="code">

    # show columns of attribute table connected to precipitation map
    v.info -c precip_30ynormals

    # univariate statistics on 30 years annual precipitation in NC
    v.db.univar precip_30ynormals column=annual
     Number of values: 136
     Minimum: 947.42
     Maximum: 2329.18
     Range: 1381.76
     Mean: 1289.31147058823
     [...]

</div>

### <span id="univariate-statistics-on-randomly-sampled-data-points">Univariate statistics on randomly sampled data points</span>

In this example, random points are sampled from the elevation map (North Carolina sample dataset) and univariate statistics performed:

<div class="code">

    g.region raster=elevation -p
    v.random output=samples n=100
    v.db.addtable samples column="heights double precision"
    v.what.rast samples raster=elevation column=heights
    v.db.select samples

    v.db.univar samples column=heights

</div>

### <span id="json-output">JSON output</span>

This uses the JSON output of the module which is passed using a pipe (in Bash or other unix-like shell) to the *jq* tool which selects just the relevant statistic.

<div class="code">

    v.db.univar precip_30ynormals column=annual format=json | jq .statistics.mean

</div>

## <span id="see-also">SEE ALSO</span>

*[db.univar](db.univar.html), [r.univar](r.univar.html), [v.univar](v.univar.html), [db.select](db.select.html), [d.vect.thematic](d.vect.thematic.html), [v.random](v.random.html)*

*[GRASS SQL interface](sql.html)*

## <span id="authors">AUTHORS</span>

Michael Barton, Arizona State University

and authors of *r.univar.sh* (Markus Neteler et al.)

## SOURCE CODE

Available at: [v.db.univar source code](https://github.com/OSGeo/grass/tree/main/scripts/v.db.univar) ([history](https://github.com/OSGeo/grass/commits/main/scripts/v.db.univar))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
