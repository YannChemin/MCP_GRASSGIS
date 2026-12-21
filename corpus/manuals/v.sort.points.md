<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.sort.points*** - Sorts a vector point map according to a numeric column

## KEYWORDS

## SYNOPSIS

<div id="name">

**v.sort.points**  

</div>

**v.sort.points --help**  

<div id="synopsis">

**v.sort.points** \[-**r**\] **input**=*name* **layer**=*string* **output**=*name* **column**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
do not reverse sort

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

**layer**=*string* **\[required\]**  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**output**=*name* **\[required\]**  
Name for output vector map

**column**=*name* **\[required\]**  
Name of attribute column used for sorting

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.sort.points* takes an **input** point vector map, sorts the points by the values in the sort **column** and then writes the result to the **output** map.

This is useful to display symbols in sizes proportionate to that same column without having big symbols hide small symbols.

By setting the **r** flag, the user can also chose to reverse the sorting order putting points with the highest value in front.

## <span id="example">EXAMPLE</span>

<div class="code">

    d.vect -r map=schools_wake@PERMANENT type=point,line,boundary,area,face width=1 icon=basic/circle size=1 size_column=CAPACITYTO
    v.sort.points input=schools_wake output=sorted_schools column=CAPACITYTO
    d.vect -r map=sorted_schools@user1 type=point,line,boundary,area,face width=1 icon=basic/circle size=1 size_column=CAPACITYTO

</div>

## <span id="author">AUTHOR</span>

Moritz Lennert

## SOURCE CODE

Available at: [v.sort.points source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.sort.points) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.sort.points))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
