<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.greedycolors*** - Create greedy colors for vector areas.

## KEYWORDS

[vector](vector.html), [color table](topic_color_table.html)

## SYNOPSIS

<div id="name">

**v.greedycolors**  

</div>

**v.greedycolors --help**  

<div id="synopsis">

**v.greedycolors** **map**=*name* \[**layer**=*string*\] \[**column**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**layer**=*string*  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**column**=*name*  
Name of attribute column

Default: *greedyclr*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.greedycolors* assigns numbers to areas such that no two adjacent areas have the same number. At the same time, it tries to use as few numbers as possible. The numbers are stored in the attribute table, by default in the column "greedyclr" which is created if not existing. These numbers can then be used to assign RGB colors in a new column to be used with e.g. *d.vect* .

*v.greedycolors* works best if areas have unique categories. If multiple areas have the same category, the corresponding network of neighboring areas can become fairly complex, resulting in a larger number of greedy colors. If the purpose is to assign different colors to neighboring areas, irrespective of their category values, unique category values need to be assigned first, e.g. to a new layer with *[v.category](v.category)*.

There is always at least one optimal solution for greedy colors, using as few colors as possible. However, it is usually computationally intensive and not practical to search for an optimal solution. Therefore a good solution is aproximated by ordering the areas first, before assigning greedy colors. Here, the areas with the least neighbors are processed first.

## <span id="example">EXAMPLE</span>

Assigning greedy colors to county boundaries in the North Carolina sample dataset:

Make a copy of the data:

<div class="code">

    g.copy vect=boundary_county,my_boundary_county

</div>

Greedy colors

<div class="code">

    v.greedycolors map=my_boundary_county

</div>

Check number and frequency of greedy colors

<div class="code">

    db.select sql="select greedyclr,count(greedyclr) from my_boundary_county group by greedyclr"

</div>

gives

<div class="code">

    greedyclr|count(greedyclr)
    1|262
    2|351
    3|302
    4|11

</div>

four different colors were needed such that no two adjacent areas have the same color

Assign RGB colors:

<div class="code">

    v.db.addcolumn map=my_boundary_county column="GRASSRGB varchar(11)"

    v.db.update map=my_boundary_county column=GRASSRGB value="127:201:127" where="greedyclr = 1"
    v.db.update map=my_boundary_county column=GRASSRGB value="190:174:212" where="greedyclr = 2"
    v.db.update map=my_boundary_county column=GRASSRGB value="253:192:134" where="greedyclr = 3"
    v.db.update map=my_boundary_county column=GRASSRGB value="255:255:153" where="greedyclr = 4"

</div>

## <span id="see-also">SEE ALSO</span>

*[v.colors](v.colors.html), [v.category](v.category.html)*

## <span id="author">AUTHOR</span>

Markus Metz, mundialis, Germany

## SOURCE CODE

Available at: [v.greedycolors source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.greedycolors) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.greedycolors))

Latest change: Wednesday Jun 17 14:05:16 2026 in commit: 2b69c1e5403d2a3377c287af027fcbad020a088c

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
