<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.gui.dbmgr*** - Launches graphical attribute table manager.

## KEYWORDS

[general](general.html), [GUI](topic_GUI.html), [attribute table](keywords.html#attribute%20table), [database](keywords.html#database)

## SYNOPSIS

<div id="name">

**g.gui.dbmgr**  

</div>

**g.gui.dbmgr --help**  

<div id="synopsis">

**g.gui.dbmgr** **map**=*name* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**map**=*name* **\[required\]**  
Name of vector map

Or data source for direct OGR access

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#sql-builder" class="toc">SQL Builder</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

The **Attribute Table Manager** is a *[wxGUI](wxGUI.html)* component to query, edit, and manage attribute data for vector maps. The attribute table manager can be launched by clicking on icon ![icon](icons/table.png) in the toolbar. It's also available as a stand-alone module *g.gui.dbmgr*.

*Attribute table manager* allows you to:

- browse attribute data of vector map, perform SQL select statements;
- modify attribute data, insert new records to attribute table, delete existing records;
- highlight selected items in the Map Display Window;
- extract selected items into a new vector map;
- modify attribute table - add, drop, rename columns;
- modify vector map DB connection settings - add, remove or modify layers.

[<img src="dbmgr_frame.png" width="600" height="401" alt="Attribute Table Manager" />](dbmgr_frame.png)  
*Figure: Simple attribute filtering using Attribute Table Manager.*

### <span id="sql-builder">SQL Builder</span>

[<img src="dbmgr_sql_builder.png" width="700" height="287" alt="Attribute Table Manager and SQL Builder" />](dbmgr_sql_builder.png)  
*Figure: Attribute filtering using Attribute Table Manager and SQL Builder.*

## <span id="see-also">SEE ALSO</span>

*[wxGUI](wxGUI.html), [wxGUI components](wxGUI.components.html)*

*[db.columns](db.columns.html), [db.connect](db.connect.html), [db.describe](db.describe.html), [db.drivers](db.drivers.html), [db.execute](db.execute.html), [db.select](db.select.html), [db.tables](db.tables.html)*

*[v.db.addcolumn](v.db.addcolumn.html), [v.db.connect](v.db.connect.html), [v.db.dropcolumn](v.db.dropcolumn.html), [v.db.renamecolumn](v.db.renamecolumn.html), [v.what](v.what.html)*

See also [wiki](https://grasswiki.osgeo.org/wiki/WxGUI_Attribute_Table_Manager) page including [video tutorials](https://grasswiki.osgeo.org/wiki/WxGUI_Attribute_Table_Manager#Video_tutorials).

## <span id="authors">AUTHORS</span>

Martin Landa, [FBK-irst](https://www.fbk.eu) (2007-2008), Trento, Italy, and OSGeoREL at the Czech Technical University in Prague, Czech Republic  
Michael Barton, Arizona State University, USA  
Jachym Cepicky

## SOURCE CODE

Available at: [wxGUI Attribute Table Manager source code](https://github.com/OSGeo/grass/tree/main/gui/wxpython/dbmgr) ([history](https://github.com/OSGeo/grass/commits/main/gui/wxpython/dbmgr))

Latest change: Saturday Oct 10 18:06:57 2026 in commit: 8f7506115d6125bf18f9edd87a39d4b7cbee59b7

------------------------------------------------------------------------

[Main index](index.html) \| [GUI index](topic_GUI.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
