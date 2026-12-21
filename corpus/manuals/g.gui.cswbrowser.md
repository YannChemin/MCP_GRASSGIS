<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.gui.cswbrowser*** - Graphical CSW metadata browser.

## KEYWORDS

[general](general.html), [GUI](topic_GUI.html), [metadata](keywords.html#metadata)

## SYNOPSIS

<div id="name">

**g.gui.cswbrowser**  

</div>

**g.gui.cswbrowser --help**  

<div id="synopsis">

**g.gui.cswbrowser** \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#setting-up-connection" class="toc">Setting up connection</a>
  - <a href="#search-and-browse-catalog" class="toc">Search and browse catalog</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#query-filter" class="toc">Query filter</a>
  - <a href="#bounding-box" class="toc">Bounding box</a>
  - <a href="#browsing-of-metadata" class="toc">Browsing of metadata</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*g.gui.cswbrowser* supports searching and browsing metadata catalogs based on [Catalogue Service (CSW)](https://www.ogc.org/publications/standard/cat/) standard .

The module allows to setting up connection to csw by uri and search metadata using advanced filter.

## <span id="notes">NOTES</span>

For dependencies and installation instructions see the dedicated [wiki page](https://grasswiki.osgeo.org/wiki/ISO/INSPIRE_Metadata_Support).

### <span id="setting-up-connection">Setting up connection</span>

After start g.gui.cswbrowser the connection manager is initialized by default connection file which includes some well known catalogs. Connection manager allows to add, to delete and to load connection from xml file.

### <span id="search-and-browse-catalog">Search and browse catalog</span>

Searching and browsing panel allows to setup request with using custom filter.

## <span id="examples">EXAMPLES</span>

### <span id="query-filter">Query filter</span>

The filter can be defined by limitation of area by bounding box which can be set by GRASS region or manualy.

### <span id="bounding-box">Bounding box</span>

- Bounding box  
  Bounding box defined spatial extent for limitation of area. Button "Map extends" allows to set up values from current GRASS region.
- Keywords  
  This filter allows to use basic or advance keyword filtering. In the simple case user can define single keywords or multiple keywords with button "+". Logic operator between keywords is AND(&&). Second, advanced is based on OGC list of expressions which means that can be set filtr with logic relations between keywords or sets of keywords. Dialog for settings kewords text string is under "Advanced" checkbox. Syntax of constraints is based on python list syntax. Each keywords must be in braces \<'\> or \<"\>.
- - OR condition  
    a \|\| b \|\| c \["a","b","c"\]
  - AND condition  
    a && b && c \[\["a","b","c"\]\]
  - composition  
    (a && b) \|\| c \|\| d \|\| e \[\["a","b"\],\["c"\],\["d"\],\["e"\]\] or \[\["a","b"\],"c","d","e"\]

### <span id="browsing-of-metadata">Browsing of metadata</span>

In case of successful request, user can browse through results and show request and response in xml format. If services contains uri of WMS, WFS or WMS, module allows to add them directly with using upper toolbar.

## <span id="see-also">SEE ALSO</span>

*[r.info](https://grass.osgeo.org/grass-stable/manuals/r.info.html), [v.info.iso](v.info.iso.html), [g.gui.metadata](g.gui.metadata.html), [db.csw.harvest](db.csw.harvest), [db.csw.admin](db.csw.admin), [db.csw.run](db.csw.run)*

See also related [wiki page](https://grasswiki.osgeo.org/wiki/ISO/INSPIRE_Metadata_Support).

## <span id="authors">AUTHORS</span>

Matej Krejci, [OSGeoREL](https://geo.fsv.cvut.cz/gwiki/osgeorel) at the Czech Technical University in Prague, developed during [Google Summer of Code 2015](https://trac.osgeo.org/grass/wiki/GSoC/2014/MetadataForGRASS) (mentor: Martin Landa)

## SOURCE CODE

Available at: [g.gui.cswbrowser source code](https://github.com/OSGeo/grass-addons/tree/wxpython/wx.metadata/g.gui.cswbrowser) ([history](https://github.com/OSGeo/grass-addons/commits/wxpython/wx.metadata/g.gui.cswbrowser))

Latest change: Tuesday Sep 22 07:45:52 2026 in commit: 4ddf6e3ef291430fea7dfc620b636a66b6cb438e

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
