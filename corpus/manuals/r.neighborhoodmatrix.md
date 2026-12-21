<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.neighborhoodmatrix*** - Calculates geometry parameters for raster objects.

## KEYWORDS

[raster](raster.html), [statistics](topic_statistics.html), [reclass](keywords.html#reclass), [clumps](keywords.html#clumps)

## SYNOPSIS

<div id="name">

**r.neighborhoodmatrix**  

</div>

**r.neighborhoodmatrix --help**  

<div id="synopsis">

**r.neighborhoodmatrix** \[-**dlc**\] **input**=*name* \[**output**=*name*\] \[**separator**=*character*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-d**  
Also take into account diagonal neighbors

**-l**  
Also output length of common border (in pixels)

**-c**  
Include column names in output (meaning will be inversed soon)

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
Raster for which to calculate the neighboorhood matrix

**output**=*name*  
Name for output file

**separator**=*character*  
Field separator

Special characters: pipe, comma, space, tab, newline

Default: *pipe*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#todo" class="toc">TODO</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.neighborhoodmatrix* identifies all adjacency relations between objects (aka segments or clumps identified by identical integer cell values of adjacent pixels) in a raster map and exports these as a 2xn matrix where n is the number of neighborhood relations with each relation listed in both directions (i.e. if a is neighbor of b, the list will contain a,b and b,a). If a path to an output file is specified, the matrix will be written to that file, otherwise it will be sent to standard output.

Neighborhood relations are determined pixel by pixel, and by default only pixels that share a common pixel boundary are considered neighbors. When the *-d* flag is set pixels sharing a common corner (i.e. diagonal neighbors) are also taken into account.

When the *-l* flag is set, the module additionally indicates the length of the common border between two neighbors in number of pixels. As this length is not clearly defined for diagonal neighbors, the *-l* flag cannot be used in combination with the *-d* flag.

The *-c* flag currently adds column headers. Please note that **this flag's meaning will be inversed when GRASS 8 comes out** in order to harmonize its behaviour with that in other modules.

## <span id="notes">NOTES</span>

As neighborhood length is measured in pixels, this length is not in proportion to length in map units if the location is a lat-long location, or if the resolution is not the same in East-West and in North-South direction (rectangular pixels).

The module respects the region settings, so if the raster map is outside the current computational region, the resulting list of neighbors will be empty.

## <span id="todo">TODO</span>

- Add flag to only output half matrix with each relation only shown once.
- Measure neighbordhood length in map units, not only pixels

## <span id="example">EXAMPLE</span>

Start by making sure the input map is of type CELL:

<div class="code">

    r.mapcalc "bc_int = int(boundary_county_500m)"

</div>

Send the neighborhood matrix of the counties in the boundary_county map of the North Carolina dataset to standard output:

<div class="code">

    r.neighborhoodmatrix input=bc_int sep=comma

</div>

Idem, but also calculating neighborhood length, sending the output to a file:

<div class="code">

    r.neighborhoodmatrix -l input=bc_int sep=comma output=county_neighbors.csv

</div>

## <span id="see-also">SEE ALSO</span>

*[v.neighborhoodmatrix](v.neighborhoodmatrix.html)*

## <span id="authors">AUTHORS</span>

Original Python-Version: Moritz Lennert  
C-Version: Markus Metz

## SOURCE CODE

Available at: [r.neighborhoodmatrix source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.neighborhoodmatrix) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.neighborhoodmatrix))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
