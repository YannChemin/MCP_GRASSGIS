<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***db.csw.run*** - CSW wsgi handler

## KEYWORDS

[csw](csw.html), [metadata](topic_metadata.html)

## SYNOPSIS

<div id="name">

**db.csw.run**  

</div>

**db.csw.run --help**  

<div id="synopsis">

**db.csw.run** **path**=*string* **port**=*integer* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**path**=*string* **\[required\]**  
path to pycsw instal folder

Default: */var/www/html/pycsw*

**port**=*integer* **\[required\]**  
server port

Default: *8000*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

**db.csw.run** is designed to interact with Catalog Service for the Web (CSW) servers for metadata management purposes. It is implemented as a WSGI wrapper for pycsw and the module for starting the server on localhost.

## <span id="notes">NOTES</span>

...

## <span id="see-also">SEE ALSO</span>

*[r.info](https://grass.osgeo.org/grass-stable/manuals/r.info.html), [v.info.iso](v.info.iso.html), [g.gui.metadata](g.gui.metadata.html) [db.csw.harvest](db.csw.harvest) [db.csw.admin](db.csw.admin) [db.csw.run](db.csw.run)*

See also related [wiki page](https://grasswiki.osgeo.org/wiki/ISO/INSPIRE_Metadata_Support).

## <span id="authors">AUTHORS</span>

Matej Krejci, [OSGeoREL](https://geo.fsv.cvut.cz/gwiki/osgeorel) at the Czech Technical University in Prague, developed during [Google Summer of Code 2014](https://trac.osgeo.org/grass/wiki/GSoC/2014/MetadataForGRASS) (mentors: Margherita Di Leo, Martin Landa)

## SOURCE CODE

Available at: [db.csw.run source code](https://github.com/OSGeo/grass-addons/tree/wxpython/wx.metadata/db.csw.run) ([history](https://github.com/OSGeo/grass-addons/commits/wxpython/wx.metadata/db.csw.run))

Latest change: Tuesday Jan 06 21:39:11 2026 in commit: 22f101f1686a37f902e9631c79a905d905c66bf2

------------------------------------------------------------------------

[Main index](index.html) \| [Database index](database.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
