<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.faultdirections*** - Creates a polar plot of fault directions

## KEYWORDS

[display](display.html), [vector](topic_vector.html), [geology](keywords.html#geology)

## SYNOPSIS

<div id="name">

**v.faultdirections**  

</div>

**v.faultdirections --help**  

<div id="synopsis">

**v.faultdirections** \[-**a**\] **map**=*name* **column**=*name* \[**step**=*integer*\] \[**legend_angle**=*float*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-a**  
Use absolute values in legend, instead of percentages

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

**column**=*name* **\[required\]**  
Attribute column containing azimuth

**step**=*integer*  
Step of binning (in degrees)

Default: *10*

**legend_angle**=*float*  
Angle at which to put the axis labels

Default: *0.0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#dependencies" class="toc">DEPENDENCIES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.faultdirections* draws a polar barplot of fault directions, with values binned according to the *step* parameter. Directions have to be stored in an attribute column of the vector map containing the faults.

The parameter *legend_angle* allows positioning the radial axis. By setting the flag *a* the user can choose to display absolute number of lines as radial axis labels instead of the default percentages.

## <span id="notes">NOTES</span>

The module [v.to.db](https://grass.osgeo.org/grass-stable/manuals/v.to.db.html) can be used to load azimuth directions into the attribute table.

The plot can be saved to a graphics file interactively from the matplotlib window.

## <span id="dependencies">DEPENDENCIES</span>

This module depends on matplotlib and on tkinter (aka python-tk). It is the users responsibility to make sure both are installed.

## <span id="example">EXAMPLE</span>

Load azimuth directions into the attribute map and draw plot:

<div class="code">

    v.db.addcolumn faultmap col="azimuth double precision"
    v.to.db faultmap option=azimuth colum=azimuth
    v.faultdirections faultmap column=azimuth step=10

</div>

## <span id="see-also">SEE ALSO</span>

*[v.to.db](https://grass.osgeo.org/grass-stable/manuals/v.to.db.html)*

## <span id="author">AUTHOR</span>

Moritz Lennert

## SOURCE CODE

Available at: [v.faultdirections source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.faultdirections) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.faultdirections))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
