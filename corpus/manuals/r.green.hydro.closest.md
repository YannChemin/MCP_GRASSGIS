<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.green.hydro.closest*** - Move points to the closest vector map

## KEYWORDS

[vector](vector.html), [hydropower](topic_hydropower.html), [renewable energy](keywords.html#renewable%20energy)

## SYNOPSIS

<div id="name">

**r.green.hydro.closest**  

</div>

**r.green.hydro.closest --help**  

<div id="synopsis">

**r.green.hydro.closest** **points**=*name* **lines**=*name* **output**=*name* **max_dist**=*float* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**points**=*name* **\[required\]**  
Name of input vector map

Or data source for direct OGR access

**lines**=*name* **\[required\]**  
Name of input vector map

Or data source for direct OGR access

**output**=*name* **\[required\]**  
Name for output vector map

**max_dist**=*float* **\[required\]**  
Maximum distance from points to river

Default: *10*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

## <span id="see-also">SEE ALSO</span>

## <span id="author">AUTHOR</span>

Pietro Zambelli

## SOURCE CODE

Available at: [r.green.hydro.closest source code](https://github.com/OSGeo/grass-addons/tree/r.green/r.green.hydro/r.green.hydro.closest) ([history](https://github.com/OSGeo/grass-addons/commits/r.green/r.green.hydro/r.green.hydro.closest))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
