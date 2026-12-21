<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.reclass*** - Changes vector category values for an existing vector map according to results of SQL queries or a value in attribute table column.

## KEYWORDS

[vector](vector.html), [reclassification](topic_reclassification.html), [attributes](keywords.html#attributes)

## SYNOPSIS

<div id="name">

**v.reclass**  

</div>

**v.reclass --help**  

<div id="synopsis">

**v.reclass** **input**=*name* \[**layer**=*string*\] \[**type**=*string*\[,*string*,...\]\] **output**=*name* \[**column**=*name*\] \[**rules**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**type**=*string\[,*string*,...\]*  
Input feature type

Options: *point, line, boundary, centroid*

Default: *point,line,boundary,centroid*

**output**=*name* **\[required\]**  
Name for output vector map

**column**=*name*  
The name of the column whose values are to be used as new categories

The source for the new key column must be type integer or string

**rules**=*name*  
Full path to the reclass rule file

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#example-1:-reclass-by-rules" class="toc">Example 1: Reclass by rules</a>
  - <a href="#example-2:-reclass-by-attribute-column" class="toc">Example 2: Reclass by attribute column</a>
- <a href="#known-issues" class="toc">KNOWN ISSUES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.reclass* allows user to create a new vector map based on the reclassification of an existing vector map. It also allows the user to change the *key column* away from the default of "**cat**" with the **column** option.

Rules file may contain on each row either pair:

<div class="code">

    keyword value

</div>

(separated by space) or comment beginning with '#' (hash). Definition of new category begins with keyword *cat* followed by the new category value. Keyword *where* specifies SQL where condition.

## <span id="notes">NOTES</span>

No table is created for the reclassed map if the **column** option is used and the column type is integer (as the result could contain ambiguities). If the **column** option is used and the column type is string, a new table is created containing the newly generated cat numbers and a single column containing the unique string column values, sorted in alphabetical order.

For dissolving common boundaries, see *[v.dissolve](v.dissolve.html)*.

Either the **rules** or **column** option must be specified.

## <span id="examples">EXAMPLES</span>

### <span id="example-1:-reclass-by-rules">Example 1: Reclass by rules</span>

<div class="code">

    v.reclass input=land output=land_u type=boundary rules=land.rcl

</div>

The rules file contains:

<div class="code">

    # land reclass file
    cat 1
    where use = 'E13' and owner = 'Jara Cimrman'
    cat 2
    where use = 'E14'

</div>

Produces a new vector area map *land_u* containing boundaries from *land* with area category values selected from database by SQL select statement:  
`select id from tland where use = 'E13' and owner = 'Jara Cimrman'` changed to category 1;  
values selected from database by SQL select statement:  
`select id from tland where use = 'E14'` changed to category 2.

### <span id="example-2:-reclass-by-attribute-column">Example 2: Reclass by attribute column</span>

(North Carolina sample dataset)  

<div class="code">

    v.reclass in=streams out=streams_by_type column=I_vs_P

    v.db.select streams_by_type
    cat|I_vs_P
    1|intermittent
    2|perennial

</div>

## <span id="known-issues">KNOWN ISSUES</span>

No table is created for reclassed layer if the **rules** option is used.

## <span id="see-also">SEE ALSO</span>

*[v.dissolve](v.dissolve.html), [v.extract](v.extract.html)*

*[GRASS SQL interface](sql.html)*

## <span id="authors">AUTHORS</span>

R.L. Glenn, USDA, SCS, NHQ-CGIS  
from v.reclass to v.db.reclass and later to v.reclass in 5.7 rewritten by Radim Blazek

## SOURCE CODE

Available at: [v.reclass source code](https://github.com/OSGeo/grass/tree/main/vector/v.reclass) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.reclass))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
