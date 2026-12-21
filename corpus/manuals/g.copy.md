<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.copy*** - Creates copies of maps and other elements  
Copies available data files in the current mapset search path to the user's current mapset.

## KEYWORDS

[general](general.html), [map management](topic_map_management.html), [copy](keywords.html#copy)

## SYNOPSIS

<div id="name">

**g.copy**  

</div>

**g.copy --help**  

<div id="synopsis">

**g.copy** \[**raster**=*from,to*\] \[**raster_3d**=*from,to*\] \[**vector**=*from,to*\] \[**label**=*from,to*\] \[**region**=*from,to*\] \[**group**=*from,to*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**raster**=*from,to*  
raster map(s) to be copied

**raster_3d**=*from,to*  
3D raster map(s) to be copied

**vector**=*from,to*  
vector map(s) to be copied

**label**=*from,to*  
paint label file(s) to be copied

**region**=*from,to*  
region definition(s) to be copied

**group**=*from,to*  
imagery group(s) to be copied

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#relation-to-mapsets" class="toc">Relation to mapsets</a>
  - <a href="#behavior-on-error" class="toc">Behavior on error</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The *g.copy* module creates a copy of existing raster maps, vector maps, or other elements. The copy is always created in the current mapset. The source data can be in the current mapset, in an explicitly specified mapset, or in a mapset which is in the current mapset search path (typically the PERMANENT mapset).

The maps and other elements to copy are specified in pairs **from**,**to** according to their types. Although typically only one map is copied in one module call, multiple pairs can be provided for each type and multiple types can be provided at the same time.

### <span id="relation-to-mapsets">Relation to mapsets</span>

A user may access data stored under the other mapsets listed in their mapset search path. However, the user may only modify data stored under their own current mapset. *g.copy* allows the user to copy existing data files **from** other mapsets **to** the user's current mapset (`g.mapset -p`). The files to be copied must exist in the user's current mapset search path (`g.mapsets -p`) and project; output is sent to the relevant data element directory(ies) under the user's current mapset.

### <span id="behavior-on-error">Behavior on error</span>

Errors typically occur when a map or other element does not exist, **from** and **to** are the same, **to** element already exists and overwriting (e.g., by **--overwrite**) is not enabled, or the **to** element has an illegal name. When only one map or other element is requested to be copied and the copying is not possible or fails, an error is reported.

If multiple maps or other elements are copied in one command, *g.copy* attempts to copy as much as possible even when problems occur with one of the elements. In that case, copying of the element causing problems is skipped, and *g.copy* proceeds with copying the remaining elements. If nothing can be copied or an error occurred during one of the copy operations, an error message is reported after other possible copy operations were performed.

## <span id="examples">EXAMPLES</span>

If the user wished to copy the existing raster file *soils* to a file called *soils.ph* and to copy an existing vector map *roads* to a file called *rds.old*, the user could type:

<div class="code">

    g.copy raster=soils,soils.ph
    g.copy vector=roads,rds.old

    # or even combined:
    g.copy raster=soils,soils.ph vector=roads,rds.old

</div>

Data files can also be specified by their mapsets. For example, the below command copies the raster map named *soils* from the mapset *wilson* to a new file called *soils* to be placed under the user's current mapset:

<div class="code">

    g.copy raster=soils@wilson,soils

</div>

If no mapset name is specified, *g.copy* searches for the named **from** map in each of the mapset directories listed in the user's current mapset search path in the order in which mapsets are listed there (see *[g.mapsets](g.mapsets.html)*).

## <span id="see-also">SEE ALSO</span>

*[g.access](g.access.html), [g.list](g.list.html), [g.mapsets](g.mapsets.html), [g.remove](g.remove.html), [g.rename](g.rename.html)*

## <span id="author">AUTHOR</span>

Michael Shapiro, U.S. Army Construction Engineering Research Laboratory

## SOURCE CODE

Available at: [g.copy source code](https://github.com/OSGeo/grass/tree/main/general/g.copy) ([history](https://github.com/OSGeo/grass/commits/main/general/g.copy))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
