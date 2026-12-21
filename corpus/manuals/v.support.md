<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.support*** - Updates vector map metadata.

## KEYWORDS

[vector](vector.html), [metadata](topic_metadata.html)

## SYNOPSIS

<div id="name">

**v.support**  

</div>

**v.support --help**  

<div id="synopsis">

**v.support** \[-**rh**\] **map**=*name* \[**organization**=*phrase*\] \[**date**=*datestring*\] \[**person**=*phrase*\] \[**map_name**=*phrase*\] \[**map_date**=*datestring*\] \[**scale**=*integer*\] \[**zone**=*integer*\] \[**threshold**=*float*\] \[**comment**=*phrase*\] \[**cmdhist**=*command*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Replace comment instead of appending it

**-h**  
Replace command line instead of appending it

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

**organization**=*phrase*  
Organization where vector map was created

**date**=*datestring*  
Date of vector map digitization (e.g., "15 Mar 2007")

**person**=*phrase*  
Person who created vector map

**map_name**=*phrase*  
Vector map title

**map_date**=*datestring*  
Date when the source map was originally produced

**scale**=*integer*  
Vector map scale number (e.g., 24000)

**zone**=*integer*  
Vector map projection zone

**threshold**=*float*  
Vector map digitizing threshold number (e.g., 0.5)

**comment**=*phrase*  
Text to append to the comment line of the map's metadata file

**cmdhist**=*command*  
Command line to store into vector map history file (used for vector scripts)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.support* is used to set/update vector map metadata. While GRASS typically generates these metadata entries automatically, *v.support* allows users to manually edit them when necessary.

## <span id="example">EXAMPLE</span>

<div class="code">

    # update scale to 1:24000
    v.support myvectmap scale=24000

    # update organization
    v.support myvectmap organization="OSGeo labs"
    v.info myvectmap

</div>

## <span id="see-also">SEE ALSO</span>

*[v.build](v.build.html), [v.info](v.info.html)*

## <span id="author">AUTHOR</span>

Markus Neteler, Trento

## SOURCE CODE

Available at: [v.support source code](https://github.com/OSGeo/grass/tree/main/vector/v.support) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.support))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
