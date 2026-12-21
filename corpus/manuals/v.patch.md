<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.patch*** - Creates a new vector map by combining other vector maps.

## KEYWORDS

[vector](vector.html), [geometry](topic_geometry.html), [level1](keywords.html#level1)

## SYNOPSIS

<div id="name">

**v.patch**  

</div>

**v.patch --help**  

<div id="synopsis">

**v.patch** \[-**nzeab**\] **input**=*name*\[,*name*,...\] **output**=*name* \[**bbox**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-n**  
Do not expect input with topology

Applicable when input is points without topology

**-z**  
Expect z coordinate even when not using topology

Applicable when input is points with z coordinate but without topology

**-e**  
Copy also attribute table

Only the table of layer 1 is currently supported

**-a**  
Append files to existing file (overwriting existing files must be activated)

**-b**  
Do not build topology

Advantageous when handling a large number of points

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

**input**=*name\[,*name*,...\]* **\[required\]**  
Name of input vector map(s)

Or data source(s) for direct OGR access

**output**=*name* **\[required\]**  
Name for output vector map

**bbox**=*name*  
Name for output vector map where bounding boxes of input vector maps are written to

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.patch* allows the user to combine any number of vector maps together to create one composite vector map. If the table structures are identical, attributes are transferred to the new table.

## <span id="notes">NOTES</span>

Any vectors that are duplicated among the maps being patched together (e.g., border lines) will have to be edited or removed after *v.patch* is run. Such editing can be done automatically using *[v.clean](v.clean.html)*.

Lines may need to be snapped with *[v.clean](v.clean.html) tool=snap,break,rmdupl*.

Boundaries may need to be cleaned with *[v.clean](v.clean.html) tool=break,rmdupl,rmsa* repeatedly until the *rmsa* tool (Remove small angles at nodes) no longer modifies any boundaries. If vector topology is still not clean, boundaries may also need to be snapped with *[v.clean](v.clean.html) tool=snap,break,rmdupl*.

When using the *-e* flag, *v.patch* shifts category (cat) values in the output so that category numbers from the different input maps do not overlap. This shift is applied to both the category values of the features and the category values in the attribute tables. Hence, there is no need to run *[v.category](v.category.html)* and *[v.db.update](v.db.update.html)* beforehand.

When using the *-a* flag, the user has to make sure that the features in the different maps added to the output map do not have overlapping category numbers, unless identical category numbers reflect identical attributes, otherwise the attributes of the added maps are lost. To avoid this, the user can use *v.category option=sum* to change category values of some of the maps before patching.

## <span id="examples">EXAMPLES</span>

Patch together two maps with mixed feature types:

<div class="code">

       v.patch input=geology,streams out=geol_streams

</div>

  
Append one map to another:

<div class="code">

       g.copy vect=roads,transport
       v.patch -a input=railroads output=transport --overwrite

</div>

## <span id="see-also">SEE ALSO</span>

*[v.clean](v.clean.html), [v.build](v.build.html), [v.select](v.select.html), [v.overlay](v.overlay.html)*

## <span id="authors">AUTHORS</span>

Dave Gerdes, U.S.Army Construction Engineering Research Laboratory  
Radim Blazek, ITC-Irst, Trento, Italy

## SOURCE CODE

Available at: [v.patch source code](https://github.com/OSGeo/grass/tree/main/vector/v.patch) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.patch))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
