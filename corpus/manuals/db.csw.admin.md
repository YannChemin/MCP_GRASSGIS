<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***db.csw.admin*** - CSW database manager

## KEYWORDS

[csw](csw.html), [metadata](topic_metadata.html)

## SYNOPSIS

<div id="name">

**db.csw.admin**  

</div>

**db.csw.admin --help**  

<div id="synopsis">

**db.csw.admin** \[-**rsiohdfa**\] **configure**=*name* \[**load_records**=*string*\] \[**export_records**=*string*\] \[**gen_sitemap**=*name*\] \[**url_csw**=*string*\] \[**file_xml**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Load records recursively

Load records from directory recursively

**-s**  
Setup database

Creates repository tables and indexes

**-i**  
Database indexes

Rebuild repository database indexes

**-o**  
Optimize db

Optimize repository database

**-h**  
Refresh harvested records

Optimize repository database

**-d**  
Delete all records(!!)

Delete all records without prompting

**-f**  
Force confirmation

Force confirmation of task

**-a**  
Automatic configuration

Set database according GRASS default and confugure server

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

**configure**=*name* **\[required\]**  
path to configure file (default.cfg)

Default: */var/www/html/pycsw/default.cfg*

**load_records**=*string*  
Load metadata(folder)

Loads metadata records from directory into repository

**export_records**=*string*  
Create db dump(folder)

Dump metadata records from repository into directory

**gen_sitemap**=*name*  
Sitemap

Generate XML Sitemap

**url_csw**=*string*  
Url of CSW

Execute a CSW request via HTTP POST: URL of CSW

**file_xml**=*name*  
XML file

Execute a CSW request via HTTP POST: XML FILE

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#usage" class="toc">USAGE</a>
  - <a href="#configure-file" class="toc">Configure file</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

Module *db.csw.admin* allows to handle csw server.

## <span id="notes">NOTES</span>

For dependencies and installation instructions see [wiki page](https://grasswiki.osgeo.org/wiki/ISO/INSPIRE_Metadata_Support).

## <span id="usage">USAGE</span>

For using this module must be installed pycsw libraries. Default path to configure folder is setup to pycsw install folder(LINUX) /var/www/html/pycsw in another case, path to config file must by set by user.

### <span id="configure-file">Configure file</span>

In configure file must be setup few parameters for proper work of pycsw library.

- server.home  
  Path to folder with installed pycsw
- database.homez  
  Path to database with data of catalog. By default is set to SQLite database. E.g GRASS sqlite database.
- server.url  
  For using local serever this parameter should by set to <http://localhost:8000/>

<div class="code">

    db.csw.harvest source=https://geodati.gov.it/RNDT/csw destination=http://localhost:8000/

</div>

## <span id="see-also">SEE ALSO</span>

*[r.info](https://grass.osgeo.org/grass-stable/manuals/r.info.html), [v.info.iso](v.info.iso.html), [g.gui.metadata](g.gui.metadata.html), [g.gui.cswbrowser](g.gui.cswbrowser.html), [db.csw.harvest](db.csw.harvest), [db.csw.run](db.csw.run)*

See also related [wiki page](https://grasswiki.osgeo.org/wiki/ISO/INSPIRE_Metadata_Support).

## <span id="author">AUTHOR</span>

Matej Krejci, [OSGeoREL](https://geo.fsv.cvut.cz/gwiki/osgeorel) at the Czech Technical University in Prague, developed during [Google Summer of Code 2015](https://trac.osgeo.org/grass/wiki/GSoC/2014/MetadataForGRASS) (mentors: Martin Landa)

## SOURCE CODE

Available at: [db.csw.admin source code](https://github.com/OSGeo/grass-addons/tree/wxpython/wx.metadata/db.csw.admin) ([history](https://github.com/OSGeo/grass-addons/commits/wxpython/wx.metadata/db.csw.admin))

Latest change: Sunday Feb 15 05:33:58 2026 in commit: 14d04cbe0b53f8b0d1bebaf743ffc99bd151648a

------------------------------------------------------------------------

[Main index](index.html) \| [Database index](database.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
