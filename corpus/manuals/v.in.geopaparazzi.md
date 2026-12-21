<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.in.geopaparazzi*** - Imports data from Geopaparazzi database.

## KEYWORDS

[vector](vector.html)

## SYNOPSIS

<div id="name">

**v.in.geopaparazzi**  

</div>

**v.in.geopaparazzi --help**  

<div id="synopsis">

**v.in.geopaparazzi** \[-**bintz**\] **database**=*name* **basename**=*string* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-b**  
Import bookmarks

**-i**  
Import images

**-n**  
Import notes

**-t**  
Import tracks

**-z**  
Create a 3D elements (not for bookmarks)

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

**database**=*name* **\[required\]**  
Input Geopaparazzi database

**basename**=*string* **\[required\]**  
Base name for output file

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.in.geopaparazzi* imports all elements saved into Geopaparazzi. The user can import bookmarks, images (warning for the path to images depends on Android device), notes (one layer for each category) and tracks.

## <span id="examples">EXAMPLES</span>

To import all the elements in the Geopaparazzi database, use:

<div class="code">

    v.in.geopaparazzi -bint database=/path/to/geopaparazzi.db base=mydata

</div>

To import only the tracks in 3D format

<div class="code">

    v.in.geopaparazzi -tz database=/path/to/geopaparazzi.db base=track3d

</div>

## <span id="references">REFERENCES</span>

[Geopaparazzi](https://www.geopaparazzi.org/)

[Geopaparazzi Tables schema](http://code.google.com/p/geopaparazzi/wiki/DbTables)

## <span id="author">AUTHOR</span>

Luca Delucchi

## SOURCE CODE

Available at: [v.in.geopaparazzi source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.in.geopaparazzi) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.in.geopaparazzi))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
