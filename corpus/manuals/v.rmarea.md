<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.rmarea*** - Toolset for cleaning topology of vector map.

## KEYWORDS

[vector](vector.html), [topology](topic_topology.html), [geometry](keywords.html#geometry), [snapping](keywords.html#snapping)

## SYNOPSIS

<div id="name">

**v.rmarea**  

</div>

**v.rmarea --help**  

<div id="synopsis">

**v.rmarea** \[-**bn**\] **input**=*name* \[**layer**=*string*\] \[**cats**=*range*\] \[**where**=*sql_query*\] **columns**=*name*\[,*name*,...\] **output**=*name* \[**error**=*name*\] **threshold**=*float* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-b**  
Do not build topology for the output vector

**-n**  
Only remove areas along boundaries of reference areas

At least one neighboring area must have selected attributes different from the current area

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

**cats**=*range*  
Category values

Example: 1,3,7-9,13

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

**columns**=*name\[,*name*,...\]* **\[required\]**  
Name of attribute column(s)

**output**=*name* **\[required\]**  
Name for output vector map

**error**=*name*  
Name of output map where errors are written

**threshold**=*float* **\[required\]**  
Minimum area size in square meters

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#remove-small-areas" class="toc">Remove small areas</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#remove-areas-smaller-than-10-m2" class="toc">Remove areas smaller than 10 m<sup>2</sup></a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.rmarea* removes small areas similar to *[v.clean](v.clean.html)*. The main difference is that small areas are merged with a neighboring area with identical attributes in the specified *columns*. An error map is optionally written which stores the erroneous geometries.

### <span id="remove-small-areas">Remove small areas</span>

*tool=rmarea*

The *rmarea* tool attempts to remove areas \<= *thresh*. The longest boundary with an adjacent area with identical attributes is removed. If there is no adjacent area with identical attributes, the area is left unchanged, even if it is smaller than *thresh*.

Threshold must always be in square meters, also for latitude-longitude projects or projects with units other than meters.

## <span id="notes">NOTES</span>

The user does **not** have to run *[v.build](v.build.html)* on the *output* vector, unless the *-b* flag was used. The *-b* flag affects **only** the *output* vector - topology is always built for *error* vector.

## <span id="examples">EXAMPLES</span>

### <span id="remove-areas-smaller-than-10-m2">Remove areas smaller than 10 m<sup>2</sup></span>

<div class="code">

    v.rmarea input=testmap output=cleanmap threshold=10 columns=label

</div>

## <span id="see-also">SEE ALSO</span>

*[v.clean](v.clean.html), [v.info](v.info.html), [v.build](v.build.html), [g.gui.vdigit](g.gui.vdigit.html), [v.edit](v.edit.html), [v.fill.holes](v.fill.holes.html), [v.generalize](v.generalize.html)*

## <span id="authors">AUTHORS</span>

David Gerdes, U.S. Army Construction Engineering Research Laboratory  
Radim Blazek, ITC-irst, Trento, Italy  
Martin Landa, FBK-irst (formerly ITC-irst), Trento, Italy  
Markus Metz, mundialis

## SOURCE CODE

Available at: [v.rmarea source code](https://github.com/OSGeo/grass-addons/tree/community/mundialis/v.rmarea) ([history](https://github.com/OSGeo/grass-addons/commits/community/mundialis/v.rmarea))

Latest change: Wednesday Oct 28 17:55:33 2026 in commit: a0cd7994633383e48c2c29b6ff9076aa69437a6d

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
