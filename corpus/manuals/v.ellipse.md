<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.ellipse*** - Computes the best-fitting ellipse for given vector data.

## KEYWORDS

[vector](vector.html), [geometry](topic_geometry.html), [best-fitting ellipse](keywords.html#best-fitting%20ellipse)

## SYNOPSIS

<div id="name">

**v.ellipse**  

</div>

**v.ellipse --help**  

<div id="synopsis">

**v.ellipse** **input**=*name* **output**=*name* \[**step**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**output**=*name* **\[required\]**  
Name for output vector map

**step**=*float*  
Step size in degrees

Default: *4*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.ellipse* computes the best-fitting ellipse for **input** vector map and creates new **output** vector map with ellipse. Input vector data might be 2D points, lines, or areas.

<img src="v_ellipse.png" data-border="1" />  
*Fig: Fitting ellipse created with v.ellipse*

The parameters of ellipse are printed on output if **--verbose** flag is given.

## <span id="example">EXAMPLE</span>

Example of *v.ellipse* created around set of points (using data *points_of_interest*, North Carolina sample data set). Ellipse is is approximated by linestring with point distance 1 degree (**step**).

<div class="code">

    v.ellipse input=points_of_interest output=ellipse step=1

</div>

## <span id="references">REFERENCES</span>

- [Charles F. Van Loan: Using the Ellipse to Fit and Enclose Data Points.](https://www.cs.cornell.edu/cv/OtherPdf/Ellipse.pdf)

## <span id="see-also">SEE ALSO</span>

*[v.hull](https://grass.osgeo.org/grass-stable/manuals/v.hull.html)*

## <span id="author">AUTHOR</span>

Tereza Fiedlerova, OSGeoREL, Czech Technical University in Prague, Czech Republic

## SOURCE CODE

Available at: [v.ellipse source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.ellipse) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.ellipse))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
