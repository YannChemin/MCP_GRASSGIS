<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.in.wfs2*** - Downloads and imports data from WFS server.

## KEYWORDS

[vector](vector.html), [import](topic_import.html), [wfs](keywords.html#wfs)

## SYNOPSIS

<div id="name">

**v.in.wfs2**  

</div>

**v.in.wfs2 --help**  

<div id="synopsis">

**v.in.wfs2** \[-**rc**\] **url**=*string* **layers**=*string*\[,*string*,...\] **output**=*name* \[**srs**=*integer*\] \[**region**=*string*\] \[**wfs_version**=*string*\] \[**maximum_features**=*integer*\] \[**urlparams**=*string*\] \[**driver**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Restrict fetch to features which touch the region

**-c**  
Get capabilities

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

**url**=*string* **\[required\]**  
URL of WFS server

**layers**=*string\[,*string*,...\]* **\[required\]**  
Layers to request from server

**output**=*name* **\[required\]**  
Name for output vector map

**srs**=*integer*  
EPSG number of source projection for request

Default: *4326*

**region**=*string*  
Named region to request data for (only with r flag)

**wfs_version**=*string*  
WFS standard

Options: *1.1.0, 1.0.0*

Default: *1.1.0*

**maximum_features**=*integer*  
Maximum number of features to download

(default: unlimited)

**urlparams**=*string*  
Addition query parameters for server (only with GRASS driver)

**driver**=*string*  
WFS driver

Options: *WFS_GRASS, WFS_OSWLib*

Default: *WFS_GRASS*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.in.wfs2* imports OGC WFS maps (Web Feature Service) from external servers.

## <span id="examples">EXAMPLES</span>

Parks in Canada:

<div class="code">

    v.in.wfs2 url=http://www2.dmsolutions.ca/cgi-bin/mswfs_gmap output=parks srs=42304 layers=park wfs_version=1.1.0

</div>

## <span id="see-also">SEE ALSO</span>

*[g.region](https://grass.osgeo.org/grass-stable/manuals/g.region.html), [r.in.wms](https://grass.osgeo.org/grass-stable/manuals/r.in.wms.html), [v.in.ogr](https://grass.osgeo.org/grass-stable/manuals/v.in.ogr.html)*

## <span id="author">AUTHOR</span>

Stepan Turek

## SOURCE CODE

Available at: [v.in.wfs2 source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.in.wfs2) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.in.wfs2))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
