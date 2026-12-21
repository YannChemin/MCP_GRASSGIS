<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.fixed.segmentpoints*** - segment points along a vector line with fixed distances

## KEYWORDS

[vector](vector.html), [geometry](topic_geometry.html)

## SYNOPSIS

<div id="name">

**v.fixed.segmentpoints**  

</div>

**v.fixed.segmentpoints --help**  

<div id="synopsis">

**v.fixed.segmentpoints** **vector**=*name* **cat**=*integer* **dir**=*name* **prefix**=*prefix* \[**distance**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**vector**=*name* **\[required\]**  
Name of input vector map

Or data source for direct OGR access

**cat**=*integer* **\[required\]**  
Category of a vector line

**dir**=*name* **\[required\]**  
Directory where the output will be found

**prefix**=*prefix* **\[required\]**  
output prefix (must start with a letter)

**distance**=*integer*  
fixed distance between segment points

Default: *100*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#dependencies" class="toc">DEPENDENCIES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.fixed.segmentpoints* creates segment points along a vector line with fixed distances by using the *v.segment* module. A category of one line has to be given. Start and end point of the line will be considered. The distance option is limited to an integer number. As a *prefix* (starting with a letter) has to be given, resulting vectors are *prefix*\_singleline and *prefix*\_segmentpoints, resulting external files are *prefix*\_segmentpoints and *prefix*\_segmentpoints.csv.

The next to last point may be closer to the last point as the given distance. Distance information for every point is added to the vector attribute table. The attribute is then exported as CSV file. The *category (cat)* of the input line is stored in the column *cat_line* of the *prefix*\_segmentpoints attribute table.

## <span id="example">EXAMPLE</span>

<div class="code">

      # NC sample data set
      v.fixed.segmentpoints vector=streams@PERMANENT cat=40102 dir=C:\tmp distance=25
     

</div>

## <span id="dependencies">DEPENDENCIES</span>

- v.segment

## <span id="see-also">SEE ALSO</span>

*[v.segment](https://grass.osgeo.org/grass-stable/manuals/v.segment.html)*

## <span id="author">AUTHOR</span>

Helmut Kudrnovsky

## SOURCE CODE

Available at: [v.fixed.segmentpoints source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.fixed.segmentpoints) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.fixed.segmentpoints))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
