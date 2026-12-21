<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.extract*** - Selects vector features from an existing vector map and creates a new vector map containing only the selected features.

## KEYWORDS

[vector](vector.html), [extract](topic_extract.html), [select](keywords.html#select), [dissolve](keywords.html#dissolve), [random](keywords.html#random)

## SYNOPSIS

<div id="name">

**v.extract**  

</div>

**v.extract --help**  

<div id="synopsis">

**v.extract** \[-**dtr**\] **input**=*name* \[**layer**=*string*\] \[**type**=*string*\[,*string*,...\]\] \[**cats**=*range*\] \[**where**=*sql_query*\] **output**=*name* \[**file**=*name*\] \[**random**=*integer*\] \[**new**=*integer*\] \[**dissolve_column**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-d**  
Dissolve common boundaries (default is no)

**-t**  
Do not copy attributes (see also 'new' parameter)

**-r**  
Reverse selection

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
Layer number or name ('-1' for all layers)

A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name.

Default: *1*

**type**=*string\[,*string*,...\]*  
Types to be extracted

Input feature type

Options: *point, line, boundary, centroid, area, face*

Default: *point,line,boundary,centroid,area,face*

**cats**=*range*  
Category values

Example: 1,3,7-9,13

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

**output**=*name* **\[required\]**  
Name for output vector map

**file**=*name*  
Input text file with category numbers/number ranges to be extracted

If '-' given reads from standard input

**random**=*integer*  
Number of random categories matching vector objects to extract

Number must be smaller than unique cat count in layer

**new**=*integer*  
Desired new category value (enter -1 to keep original categories)

If new \>= 0, attributes is not copied

Default: *-1*

**dissolve_column**=*name*  
Name of attribute column for dissolving areas

Preserves category values

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#extract-areas-by-category-number-with-dissolving-#1:" class="toc">Extract areas by category number with dissolving #1:</a>
  - <a href="#extract-areas-by-category-number-with-dissolving-#2:" class="toc">Extract areas by category number with dissolving #2:</a>
  - <a href="#extract-all-areas-and-assign-the-same-category-to-all:" class="toc">Extract all areas and assign the same category to all:</a>
  - <a href="#extract-vectors-with-sql:" class="toc">Extract vectors with SQL:</a>
  - <a href="#extract-vector-features-which-have-the-given-field-empty:" class="toc">Extract vector features which have the given field empty:</a>
  - <a href="#extract-vector-features-which-have-the-given-field-not-empty:" class="toc">Extract vector features which have the given field not empty:</a>
  - <a href="#reverse-extracting-(behaves-like-selective-vector-objects-deleting):" class="toc">Reverse extracting (behaves like selective vector objects deleting):</a>
  - <a href="#dissolving-based-on-column-attributes:" class="toc">Dissolving based on column attributes:</a>
  - <a href="#extract-3-random-areas-from-geology-map" class="toc">Extract 3 random areas from geology map</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.extract* allows a user to select vector objects from an existing vector map and creates a new map containing only the selected objects. Database tables can be queried with SQL statements, if a connection is established. Dissolving (optional) is based on the output categories. If 2 adjacent areas have the same output category, the boundary is removed.

If **cats**, **file**, **random** or **where** options are not specified, all features of given type and layer are extracted. Categories are not changed in that case.

## <span id="notes">NOTES</span>

Only features with a category number in the selected layer will be extracted. So if you want to extract boundaries (which are usually without category, as that information is normally held in the area's centroid) you must first use *[v.category](v.category.html)* to add them, or use **layer=-1**.

## <span id="examples">EXAMPLES</span>

The examples are intended for the North Carolina sample dataset:

### <span id="extract-areas-by-category-number-with-dissolving-#1:">Extract areas by category number with dissolving \#1:</span>

<div class="code">

    v.extract -d cats=1,2,3,4 input=soils_wake output=soil_groupa type=area new=0

</div>

produces a new vector **soil_groupa**, containing those areas from vector **soils** which have category numbers **1 thru 4**; any common boundaries are dissolved, and all areas in the new map will be assigned category number 0.

### <span id="extract-areas-by-category-number-with-dissolving-#2:">Extract areas by category number with dissolving \#2:</span>

<div class="code">

    v.extract -d cats=1-4 input=soils_wake output=soil_groupa type=area new=-1

</div>

produces a new vector map **soil_groupa** containing the areas from vector **soils** which have categories **1 thru 4**. Any common boundaries are dissolved, all areas in the new map will retain their original category numbers 1 thru 4, since **new** was set to -1.

### <span id="extract-all-areas-and-assign-the-same-category-to-all:">Extract all areas and assign the same category to all:</span>

<div class="code">

    v.extract input=soils_wake output=soil_groupa type=area new=1

</div>

produces a new vector map **soil_groupa** containing all areas from **soils**. No common boundaries are dissolved, all areas of the new map will be assigned category number 1.

### <span id="extract-vectors-with-sql:">Extract vectors with SQL:</span>

<div class="code">

    v.extract input=markveggy.shp output=markveggy.1 new=13 \
      where="(VEGTYPE = 'Wi') or (VEGTYPE = 'PS') or (PRIME_TYPE='Wi')"

</div>

produces a new vector map with category number 13 if the SQL statement is fulfilled.

### <span id="extract-vector-features-which-have-the-given-field-empty:">Extract vector features which have the given field empty:</span>

<div class="code">

    v.extract input=lakes output=lakes_gaps where="FTYPE is NULL"

</div>

### <span id="extract-vector-features-which-have-the-given-field-not-empty:">Extract vector features which have the given field not empty:</span>

<div class="code">

    v.extract input=lakes output=lakes_ftype where="FTYPE not NULL"

</div>

### <span id="reverse-extracting-(behaves-like-selective-vector-objects-deleting):">Reverse extracting (behaves like selective vector objects deleting):</span>

Remove meteorological stations from map which are located above 1000m:

<div class="code">

    # check what to delete:
    v.db.select precip_30ynormals where="elev > 1000"

    # perform reverse selection
    v.extract -r input=precip_30ynormals output=precip_30ynormals_lowland \
      where="elev > 1000"

    # verify
    v.db.select precip_30ynormals_lowland

</div>

### <span id="dissolving-based-on-column-attributes:">Dissolving based on column attributes:</span>

<div class="code">

    # check column names:
    v.info -c zipcodes_wake

    # reclass based on desired column:
    v.reclass input=zipcodes_wake output=zipcodes_wake_recl_nam column=ZIPNAME

    # verify:
    v.info -c zipcodes_wake_recl_nam
    v.db.select zipcodes_wake_recl_nam

    # dissolve:
    v.extract -d input=zipcodes_wake_recl_nam output=zipcodes_wake_regions

</div>

This produces a new vector map with common boundaries dissolved where the reclassed attributes of adjacent (left/right) areas are identical.

### <span id="extract-3-random-areas-from-geology-map">Extract 3 random areas from geology map</span>

<div class="code">

    v.extract input=geology output=random_geology type=area random=3

</div>

This creates a new map with three random categories matching areas. Note that there may be more than one feature with the same category.

## <span id="see-also">SEE ALSO</span>

*[v.category](v.category.html), [v.dissolve](v.dissolve.html), [v.reclass](v.reclass.html), [GRASS SQL interface](sql.html)*

## <span id="authors">AUTHORS</span>

R.L. Glenn, USDA, SCS, NHQ-CGIS  
GRASS 6 port by Radim Blazek

## SOURCE CODE

Available at: [v.extract source code](https://github.com/OSGeo/grass/tree/main/vector/v.extract) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.extract))

Latest change: Thursday Sep 03 22:11:51 2026 in commit: 985dd2421bb43d3805b709cd98cc06ee2ebae31a

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
