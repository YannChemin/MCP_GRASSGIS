<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***db.csw.harvest*** - CSW database manager

## KEYWORDS

[csw](csw.html), [metadata](topic_metadata.html), [harvesting](keywords.html#harvesting)

## SYNOPSIS

<div id="name">

**db.csw.harvest**  

</div>

**db.csw.harvest --help**  

<div id="synopsis">

**db.csw.harvest** **source**=*string* **destination**=*string* \[**max**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**source**=*string* **\[required\]**  
uri source

uri to csw source

**destination**=*string* **\[required\]**  
uri destination

uri to csw destination

**max**=*integer*  
max records

uri to csw destination

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

Module *db.csw.harvest* allows to harvest metadata between two catalogues.

## <span id="notes">NOTES</span>

For dependencies and installation instructions see [wiki page](https://grasswiki.osgeo.org/wiki/ISO/INSPIRE_Metadata_Support). For importing metadata to local server transactions must be allowed. The parameter "transactions" is stored in the configure file "default.cfq" (by default in pycsw installation folder).

## <span id="examples">EXAMPLES</span>

Harvesting of a remote catalogue to local:

<div class="code">

    db.csw.harvest source=https://geodati.gov.it/RNDT/csw destination=http://localhost:8000/

</div>

## <span id="see-also">SEE ALSO</span>

*[r.info](https://grass.osgeo.org/grass-stable/manuals/r.info.html), [v.info.iso](v.info.iso.html), [g.gui.metadata](g.gui.metadata.html), [g.gui.cswbrowser](g.gui.cswbrowser.html), [db.csw.admin](db.csw.admin), [db.csw.run](db.csw.run)*

See also related [wiki page](https://grasswiki.osgeo.org/wiki/ISO/INSPIRE_Metadata_Support).

## <span id="author">AUTHOR</span>

Matej Krejci, [OSGeoREL](https://geo.fsv.cvut.cz/gwiki/osgeorel) at the Czech Technical University in Prague, developed during [Google Summer of Code 2015](https://trac.osgeo.org/grass/wiki/GSoC/2014/MetadataForGRASS) (mentors: Martin Landa)

## SOURCE CODE

Available at: [db.csw.harvest source code](https://github.com/OSGeo/grass-addons/tree/wxpython/wx.metadata/db.csw.harvest) ([history](https://github.com/OSGeo/grass-addons/commits/wxpython/wx.metadata/db.csw.harvest))

Latest change: Tuesday Jan 06 21:39:11 2026 in commit: 22f101f1686a37f902e9631c79a905d905c66bf2

------------------------------------------------------------------------

[Main index](index.html) \| [Database index](database.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
