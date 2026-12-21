<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.db.update*** - Updates a column in the attribute table connected to a vector map.

## KEYWORDS

[vector](vector.html), [attribute table](topic_attribute_table.html), [database](keywords.html#database), [attribute update](keywords.html#attribute%20update), [type casting](keywords.html#type%20casting)

## SYNOPSIS

<div id="name">

**v.db.update**  

</div>

**v.db.update --help**  

<div id="synopsis">

**v.db.update** **map**=*name* **layer**=*string* **column**=*name* \[**value**=*string*\] \[**query_column**=*name*\] \[**where**=*sql_query*\] \[**sqliteextra**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**map**=*name* **\[required\]**  
Name of vector map

Or data source for direct OGR access

**layer**=*string* **\[required\]**  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**column**=*name* **\[required\]**  
Name of attribute column to update

**value**=*string*  
Literal value to update the column with

**query_column**=*name*  
Name of other attribute column to query, can be combination of columns (e.g. co1+col2)

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

**sqliteextra**=*name*  
Name of SQLite extension file for extra functions (SQLite backend only)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#replacing-of-null-values" class="toc">Replacing of NULL values</a>
  - <a href="#updating-of-columns-with-on-the-fly-calculation" class="toc">Updating of columns with on the fly calculation</a>
  - <a href="#type-casting" class="toc">Type casting</a>
  - <a href="#updating-of-columns-with-on-the-fly-calculation-(sqlite-extended-functions)" class="toc">Updating of columns with on the fly calculation (SQLite extended functions)</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.db.update* assigns a new value to a column in the attribute table connected to a given map. The *value* parameter allows updating with a literal value. Alternatively, with the *qcol* parameter values can be copied from another column in the table or be the result of a combination or transformation of other columns.

## <span id="notes">NOTES</span>

*v.db.update* is just a front-end to *db.execute* to allow easier usage.

For complex SQL UPDATE statements, *db.execute* should be used.

## <span id="examples">EXAMPLES</span>

### <span id="replacing-of-null-values">Replacing of NULL values</span>

In this example, selectively display lakes without (blue) and with NULL (red) are shown to find out which type is undefined. In the original map there are lakes missing FTYPE attribute which are wetlands along streams. These NULL attributes are replaced with the landuse type WETLAND:

<div class="code">

    g.copy vect=lakes,mylakes
    v.db.select mylakes
    v.db.select mylakes where="FTYPE IS NULL"

    # display the lakes, show undefined FTYPE lakes in red
    g.region vector=mylakes
    d.mon wx0
    d.vect mylakes where="FTYPE NOT NULL" type=area col=blue
    d.vect mylakes where="FTYPE IS NULL" type=area col=red

    # replace NULL with FTYPE WETLAND
    v.db.update mylakes col=FTYPE value=WETLAND \
                where="FTYPE IS NULL"
    v.db.select mylakes

</div>

### <span id="updating-of-columns-with-on-the-fly-calculation">Updating of columns with on the fly calculation</span>

Spearfish example: adding new column, copying values from another table column with on the fly calculation:

<div class="code">

    g.copy vect=fields,myfields
    v.db.addcolumn myfields col="polynum integer"
    v.db.update myfields col=polynum qcol="cat*2"
    v.db.select myfields

</div>

### <span id="type-casting">Type casting</span>

Type cast (type conversion) of strings to double precision (unsupported by DBF driver):

<div class="code">

    g.copy vect=geodetic_pts,mygeodetic_pts
    v.db.update mygeodetic_pts col=zval qcol="CAST(z_value AS double precision)" \
                where="z_value <> 'N/A'"

</div>

### <span id="updating-of-columns-with-on-the-fly-calculation-(sqlite-extended-functions)">Updating of columns with on the fly calculation (SQLite extended functions)</span>

Note: this requires SQLite extended functions. For details see the GRASS Wiki (compilation of [libsqlitefunctions.so](https://grasswiki.osgeo.org/wiki/Build_SQLite_extension_on_Linux) and [libsqlitefunctions.dll](https://grasswiki.osgeo.org/wiki/Build_SQLite_extension_on_windows)).

North Carolina data set example: adding new column, copying values from another table column with on the fly calculation:

<div class="code">

    g.copy vect=precip_30ynormals,myprecip_30ynormals
    v.db.addcolumn myprecip_30ynormals column="logjuly double precision"
    v.db.update myprecip_30ynormals column="logjuly" query_column="log(jul)" \
      sqliteextra=$HOME/sqlite_extensions/libsqlitefunctions.so

    v.db.select myprecip_30ynormals columns=jul,logjuly
    jul|logjuly
    132.842|4.88916045210132
    127|4.84418708645859
    124.206|4.82194147751127
    104.648|4.65060233738593
    98.298|4.58800368106618
    ...

</div>

## <span id="see-also">SEE ALSO</span>

*[db.execute](db.execute.html), [v.db.addcolumn](v.db.addcolumn.html), [v.db.addtable](v.db.addtable.html), [v.db.connect](v.db.connect.html), [v.db.droptable](v.db.droptable.html), [v.db.join](v.db.join.html), [v.db.select](v.db.select.html)*

*[GRASS SQL interface](sql.html)*

## <span id="author">AUTHOR</span>

Moritz Lennert (mlennert@club.worldonline.be)

## SOURCE CODE

Available at: [v.db.update source code](https://github.com/OSGeo/grass/tree/main/scripts/v.db.update) ([history](https://github.com/OSGeo/grass/commits/main/scripts/v.db.update))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
