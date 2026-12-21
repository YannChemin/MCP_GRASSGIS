<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.neighborhoodmatrix*** - Exports the neighborhood matrix of polygons in a vector map

## KEYWORDS

[vector](vector.html), [neighborhood matrix](topic_neighborhood_matrix.html)

## SYNOPSIS

<div id="name">

**v.neighborhoodmatrix**  

</div>

**v.neighborhoodmatrix --help**  

<div id="synopsis">

**v.neighborhoodmatrix** \[-**b**\] **input**=*name* \[**player**=*integer*\] \[**idcolumn**=*name*\] \[**output**=*name*\] \[**separator**=*character*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-b**  
create bidirectional matrix (same neighborhood relation repeated twice)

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

**player**=*integer*  
Layer in map where polygons are to be found

Default: *1*

**idcolumn**=*name*  
Name of column containing polygon ids

**output**=*name*  
Name for output file (if omitted or "-" output to stdout)

**separator**=*character*  
Field separator

Special characters: pipe, comma, space, tab, newline

Default: *pipe*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.neighborhoodmatrix* identifies all adjacency relations between polygons in a vector map and exports these as a 2xn matrix where n is the number of neighborhood relations with each relation only listed in one direction (i.e. if a is neighbor of b, the list will contain a,b, but not b,a) unless the *b* flag is specified. By default, neighbors are identified by the category numbers. Using the *idcolumn* parameter the user can define a column to use as identifier of the polygons. If a path to an output file is specified, the matrix will be written to that file, otherwise it will be sent to standard output.

## <span id="notes">NOTES</span>

Currently the module assumes that the layer above the layer containing the polygons is empty and available for adding categories to boundaries. The module uses *v.to.db* to determine neighborhood relations.

## <span id="example">EXAMPLE</span>

Send the neighborhood matrix of the census tracts of the North Carolina dataset to standard output identifying each tract by its category value:

<div class="code">

    v.neighborhoodmatrix in=census_wake2000

</div>

Idem, but identifying each tract by its STFID code and sending the output to a file:

<div class="code">

    v.neighborhoodmatrix in=census_wake2000 idcolumn=STFID output=census_neighbors.csv

</div>

## <span id="see-also">SEE ALSO</span>

*[v.to.db](https://grass.osgeo.org/grass-stable/manuals/v.to.db.html)*

## <span id="author">AUTHOR</span>

Moritz Lennert

## SOURCE CODE

Available at: [v.neighborhoodmatrix source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.neighborhoodmatrix) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.neighborhoodmatrix))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
