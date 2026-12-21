<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.in.dxf*** - Converts file in DXF format to GRASS vector map.

## KEYWORDS

[vector](vector.html), [import](topic_import.html), [DXF](keywords.html#DXF), [level1](keywords.html#level1)

## SYNOPSIS

<div id="name">

**v.in.dxf**  

</div>

**v.in.dxf --help**  

<div id="synopsis">

**v.in.dxf** \[-**etbfli1**\] **input**=*name* **output**=*name* \[**layers**=*string*\[,*string*,...\]\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-e**  
Ignore the map extent of DXF file

**-t**  
Do not create attribute table

**-b**  
Do not build topology

Advantageous when handling a large number of points

**-f**  
Import polyface meshes as 3D wire frame

**-l**  
List available DXF layers and exit

**-i**  
Invert selection by DXF layers (don't import layers in list)

**-1**  
Import all objects into one layer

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

**input**=*name* **\[required\]**  
Path to input DXF file

**output**=*name* **\[required\]**  
Name for output vector map

**layers**=*string\[,*string*,...\]*  
List of DXF layers to import (default: all)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.in.dxf* converts DXF format CAD files to GRASS vector format. The following graphical objects (DXF entities) are supported:

- point
  - **DXF POINT**
- line
  - **DXF LINE**
  - **DXF POLYLINE**
  - **DXF LWPOLYLINE**
  - **DXF ARC**
  - **DXF CIRCLE**
  - **DXF TEXT**
- face
  - **DXF POLYFACE MESHES**
  - **DXF 3DFACE**

Table and column names are changed to lowercase characters for easier SQL usage (lowercase table/column names avoid the need to quote them if the attribute table is stored in a SQL DBMS such as PostgreSQL).

The "layer" column will contain the name(s) of the DXF input layer(s). The DXF entity type string will be stored in the "entity" column as uppercase.

The "handle" column can be used to store small bits of data associated with any entity in the DXF file (i.e., entity handle or unique object identifiers in the layer). The entity handle is a "text string of up to 16 hexadecimal digits", which is a 64-bit integer (currently not supported by GRASS database drivers). For text type entities, the text value will be stored in the "label" column of the GRASS vector output map. Neither the "handle" nor "label" column is mandatory.

## <span id="references">REFERENCES</span>

[AutoCad DXF](https://en.wikipedia.org/wiki/AutoCAD_DXF) (from Wikipedia, the free encyclopedia)  
[DXF References](http://usa.autodesk.com/adsk/servlet/item?siteID=123112&id=12272454&linkID=10809853) (Autodesk-supplied documentation)

## <span id="see-also">SEE ALSO</span>

*[v.out.dxf](v.out.dxf.html), [v.in.ogr](v.in.ogr.html), [v.out.ogr](v.out.ogr.html)*

*[How-to import DXF files in wxGUI](https://grasswiki.osgeo.org/wiki/Import_DXF) (from GRASS User Wiki)*

## <span id="authors">AUTHORS</span>

Original written by Chuck Ehlschlaeger, 6/1989  
Revised by Dave Gerdes, 12/1989  
US Army Construction Engineering Research Lab

Updated for GRASS 6 and 3D support. Huidae Cho, 3/2006  
With minor additions by Benjamin Ducke (Oxford Archaeology), 4/2009

## SOURCE CODE

Available at: [v.in.dxf source code](https://github.com/OSGeo/grass/tree/main/vector/v.in.dxf) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.in.dxf))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
