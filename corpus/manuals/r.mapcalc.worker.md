<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.mapcalc.worker*** - Runs r.mapcalc as a worker in different mapsets.

## KEYWORDS

[raster](raster.html), [import](topic_import.html), [projection](keywords.html#projection), [parallel](keywords.html#parallel)

## SYNOPSIS

<div id="name">

**r.mapcalc.worker**  

</div>

**r.mapcalc.worker --help**  

<div id="synopsis">

**r.mapcalc.worker** **region**=*string* **newmapset**=*string* **expression**=*string* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**region**=*string* **\[required\]**  
Saved region to use r.mapcalc on. Add @\<source_mapset\> to the region if it lies outside the current mapset

**newmapset**=*string* **\[required\]**  
Name of new mapset to run r.mapcalc in

**expression**=*string* **\[required\]**  
Mapcalc expression to be calculated. Add @\<source_mapset\> to the individual maps used in the expression

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.import.worker* is a worker module for the parallel execution of **r.mapcalc** in different mapsets. Along with the name of the new mapset, it requires a r.mapcalc expression and a saved region as input. For both it is required to add the source-mapset suffix.

## <span id="see-also">SEE ALSO</span>

*[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html)*

## <span id="author">AUTHOR</span>

Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

## SOURCE CODE

Available at: [r.mapcalc.worker source code](https://github.com/OSGeo/grass-addons/tree/community/mundialis/r.mapcalc.worker) ([history](https://github.com/OSGeo/grass-addons/commits/community/mundialis/r.mapcalc.worker))

Latest change: Wednesday Oct 28 17:45:29 2026 in commit: 7112a99714da0e9a5ca753f1753970c9582757e1

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
