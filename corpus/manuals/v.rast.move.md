<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.rast.move*** - Move vertices by distance specified in a raster

## KEYWORDS

[vector](vector.html), [transformation](topic_transformation.html), [geometry](keywords.html#geometry), [raster](keywords.html#raster), [lines](keywords.html#lines)

## SYNOPSIS

<div id="name">

**v.rast.move**  

</div>

**v.rast.move --help**  

<div id="synopsis">

**v.rast.move** **input**=*name* **x_raster**=*name* **y_raster**=*name* \[**nulls**=*string*\] **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**x_raster**=*name* **\[required\]**  
Name of input raster map

**y_raster**=*name* **\[required\]**  
Name of input raster map

**nulls**=*string*  
Handling of null values

zeros;Null value will be converted to zeros;warning;A null value will cause a warning (one for each raster) and will be converted to zero;error;A null value will cause an error

Options: *zeros, warning, error*

Default: *warning*

**output**=*name* **\[required\]**  
Name for output vector map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#shift-in-x-direction" class="toc">Shift in X direction</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.rast.move* takes values from raster maps and adds them to X and Y coordinates of features in a vector map vertex by vertex. Works on lines only, other features are ignored and not included in the result. Null values in rasters are turned into zeros by default and a warning is generated. This behavior can be modified by the **nulls** option to either silence the warning with explicit `nulls="zeros"` or the warning can be turned into an error with `nulls="error"`. The rasters are loaded based on the computational region, so the most advantageous use of resources is to set the computational region to match the vector. To avoid issues with vector coordinates at the border of the computational region, it is best to also grow the region one cell on each side. Vector features outside of the computational region always result in an error being reported (regardless of the **nulls** option), but the rasters can have any extent as along as the computational region is set to match the vector.

## <span id="notes">NOTES</span>

Unlike *v.perturb* which moves points randomly, *v.rast.move* works on vertices of lines and uses same value for all vertices at a given cell. Unlike v.transform used with raster values in attribute columns, *v.rast.move* operates on individual vertices in the line, not on the whole line (attributes are associated with features, not their vertices).

## <span id="examples">EXAMPLES</span>

### <span id="shift-in-x-direction">Shift in X direction</span>

This example uses the North Carolina sample dataset. Set the computational region to match the vector map and use 100-meter resolution.

<div class="code">

    g.region vector=roadsmajor res=100

</div>

Generate rasters for a shift in X direction (one raster is a wave, the other is zero):

<div class="code">

    g.region vector=roadsmajor res=100
    r.mapcalc expression="a = 1000 * sin(row())"
    r.mapcalc expression="b = 0"

</div>

Use the rasters to move the vector:

<div class="code">

    v.rast.move input=roadsmajor output=roads_moved x_raster=a y_raster=b

</div>

<div align="center" style="margin: 10px">

[<img src="v_rast_move.png" data-border="0" width="600" height="600" alt="Two roads networks" />](v_rast_move.png)  
*Figure: Original (blue) and shifted (red) road network and the X shift values in diverging blue-white-red colors (red shift right, blue shift left, white no shift)*

</div>

## <span id="see-also">SEE ALSO</span>

- *[v.transform](v.transform.html)* for changing coordinates for the whole vector map or feature by feature based on the attributes,
- *[v.perturb](v.perturb.html)* for randomly changing point positions by small amounts,
- *[r.mapcalc](r.mapcalc.html)* for generating or adjusting the raster maps,
- *[g.region](g.region.html)* to set the computational region before the computation.

## <span id="author">AUTHOR</span>

Vaclav Petras, [NCSU Center for Geospatial Analytics, GeoForAll Lab](https://cnr.ncsu.edu/geospatial)

## SOURCE CODE

Available at: [v.rast.move source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.rast.move) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.rast.move))

Latest change: Wednesday Jul 15 04:07:11 2026 in commit: e6cb482776e9ed1e8d5236af68428f13308bde32

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
