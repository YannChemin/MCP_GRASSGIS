<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.db.droprow*** - Removes a vector feature from a vector map through attribute selection.

## KEYWORDS

[vector](vector.html), [attribute table](topic_attribute_table.html), [database](keywords.html#database)

## SYNOPSIS

<div id="name">

**v.db.droprow**  

</div>

**v.db.droprow --help**  

<div id="synopsis">

**v.db.droprow** **input**=*name* \[**layer**=*string*\] **where**=*sql_query* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**--overwrite**  
Allow output files to overwrite existing files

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
Name of input vector map

Or data source for direct OGR access

**layer**=*string*  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**where**=*sql_query* **\[required\]**  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

**output**=*name* **\[required\]**  
Name for output vector map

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

*v.db.droprow* removes vector object(s) (point, line, area, face etc.) from a vector map through attribute selection in the table connected to the given vector map. It automatically checks the connection for the specified layer.

## <span id="notes">NOTES</span>

v.db.droprow is a front-end to *v.extract* (reverse selection) to allow easier usage. The existing database connection(s) can be verified with *v.db.connect*.

## <span id="examples">EXAMPLES</span>

Dropping all vector points without elevation attribute (North Carolina data set):  

<div class="code">

    g.region raster=elevation -p
    v.random output=rand5k_elev n=5000

    v.db.addtable map=rand5k_elev column="elevation double precision"
    v.what.rast vect=rand5k_elev rast=elevation column=elevation

    # verify absence of some elevation attributes ("number of NULL attributes"):
    v.univar rand5k_elev type=point column=elevation

    # Remove all vector points lacking elevation attribute
    v.db.droprow rand5k_elev output=rand5k_elev_filt where="elevation IS NULL"

    # verify:
    v.univar rand5k_elev_filt type=point column=elevation

</div>

## <span id="see-also">SEE ALSO</span>

*[db.droptable](db.droptable.html), [db.execute](db.execute.html), [v.db.addcolumn](v.db.addcolumn.html), [v.db.addtable](v.db.addtable.html), [v.db.connect](v.db.connect.html), [v.db.dropcolumn](v.db.dropcolumn.html), [v.db.droptable](v.db.droptable.html), [v.db.select](v.db.select.html), [v.db.update](v.db.update.html)*

*[GRASS SQL interface](sql.html)*

## <span id="author">AUTHOR</span>

Markus Neteler

## SOURCE CODE

Available at: [v.db.droprow source code](https://github.com/OSGeo/grass/tree/main/scripts/v.db.droprow) ([history](https://github.com/OSGeo/grass/commits/main/scripts/v.db.droprow))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
