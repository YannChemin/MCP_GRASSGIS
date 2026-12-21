<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.gui.datacatalog*** - Tool for browsing, modifying and managing GRASS maps.

## KEYWORDS

[general](general.html), [GUI](topic_GUI.html), [map management](keywords.html#map%20management)

## SYNOPSIS

<div id="name">

**g.gui.datacatalog**  

</div>

**g.gui.datacatalog --help**  

<div id="synopsis">

**g.gui.datacatalog** \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
  - <a href="#warning" class="toc">WARNING</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

The **Data Catalog** is a *[wxGUI](wxGUI.html)* component for browsing, modifying and managing GRASS maps.

Data Catalog allows you to:

- browse GRASS projects and mapsets in the current GIS directory
- browse GRASS 2D/3D raster and vector maps
- rename, copy, move and delete GRASS maps including reprojection between different projects
- drag and drop maps for copying and moving
- searching and filtering maps using regular expressions
- display map in current project
- show metadata of maps

Note that projects are called *locations* at some places and in old documentation.

<img src="datacatalog.png" data-border="0" alt="data catalog screenshot" />  
Figure: Data Catalog integrated in wxGUI.

## <span id="notes">NOTES</span>

Some operations (copying, renaming, deleting) are by default enabled only within the current mapset. To allow changing data outside of your current mapset, you need to press *Unlock* button in Data Catalog toolbar.

### <span id="warning">WARNING</span>

When renaming, copying or deleting maps outside of Data Catalog, you need to reload the current mapset or entire database, because it is currently not synchronized.

## <span id="see-also">SEE ALSO</span>

*[wxGUI](wxGUI.html), [wxGUI components](wxGUI.components.html)*

*[g.copy](g.copy.html), [g.rename](g.rename.html), [g.remove](g.remove.html), [g.list](g.list.html)*

## <span id="authors">AUTHORS</span>

Anna Petrasova, NCSU GeoForAll Laboratory  
Tereza Fiedlerova, OSGeoREL, Czech Technical University in Prague, Czech Republic

## SOURCE CODE

Available at: [wxGUI Data Catalog source code](https://github.com/OSGeo/grass/tree/main/gui/wxpython/datacatalog) ([history](https://github.com/OSGeo/grass/commits/main/gui/wxpython/datacatalog))

Latest change: Wednesday Dec 02 00:22:12 2026 in commit: a810516dcb003c6258e08c92356cb576f57b1818

------------------------------------------------------------------------

[Main index](index.html) \| [GUI index](topic_GUI.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
