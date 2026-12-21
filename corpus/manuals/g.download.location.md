<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.download.location*** - Download GRASS project (location) from the web  
Get GRASS project from an URL or file path

## KEYWORDS

[general](general.html), [data](topic_data.html), [download](keywords.html#download), [import](keywords.html#import)

## SYNOPSIS

<div id="name">

**g.download.location**  

</div>

**g.download.location --help**  

<div id="synopsis">

**g.download.location** **url**=*string* \[**name**=*name*\] \[**path**=*path*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**url**=*string* **\[required\]**  
URL of the archive with a project to be downloaded

URL of ZIP, TAR.GZ, or other similar archive

**name**=*name*  
Project (location) name

Project name (not path to project)

**path**=*path*  
GRASS database directory

Default: path to the current GRASS database

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*g.download.location* has been renamed to [g.download.project](g.download.project.html) and exists for backwards compatibility reasons. It will be removed in the next major version.

## <span id="see-also">SEE ALSO</span>

*[g.download.project](g.download.project.html)*

## <span id="author">AUTHOR</span>

Vaclav Petras, [NCSU GeoForAll Lab](http://geospatial.ncsu.edu/geoforall/)

## SOURCE CODE

Available at: [g.download.location source code](https://github.com/OSGeo/grass/tree/main/scripts/g.download.location) ([history](https://github.com/OSGeo/grass/commits/main/scripts/g.download.location))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
