<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.build.pg*** - Builds PostGIS topology for vector map linked via v.external.

## KEYWORDS

[vector](vector.html), [external](topic_external.html), [PostGIS](keywords.html#PostGIS), [topology](keywords.html#topology)

## SYNOPSIS

<div id="name">

**v.build.pg**  

</div>

**v.build.pg --help**  

<div id="synopsis">

**v.build.pg** \[-**p**\] **map**=*name* \[**topo_schema**=*name*\] **topo_column**=*name* \[**tolerance**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-p**  
Don't execute SQL statements, just print them and exit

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

**map**=*name* **\[required\]**  
Name of vector map

**topo_schema**=*name*  
Name of schema where to build PostGIS topology

Default: topo\_\<map\>

**topo_column**=*name* **\[required\]**  
Name of topology column

Default: *topo*

**tolerance**=*float*  
Tolerance to snap input geometry to existing primitives

Default: *1*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#workflow-example" class="toc">Workflow example</a>
  - <a href="#dry-run" class="toc">Dry run</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.build.pg* builds PostGIS topology for feature tables linked via *[v.external](https://grass.osgeo.org/grass-stable/manuals/v.external.html)*.

## <span id="notes">NOTES</span>

Note that [PostGIS Topology](https://trac.osgeo.org/postgis/wiki/UsersWikiPostgisTopology) extension is currently under development. *v.build.pg* requires **PostGIS 2.0.0+**.

Existing PostGIS topology schema can be overwrite by **--overwrite** flag.

*v.build.pg* calls PostGIS functions:

1.  [CreateTopology()](https://www.postgis.net/docs/manual-dev/CreateTopology.html) to create topology schema in the database,
2.  [AddTopoGeometryColumn()](https://www.postgis.net/docs/manual-dev/AddTopoGeometryColumn.html) to add a topogeometry column to an existing feature table, and
3.  [toTopoGeom()](https://www.postgis.net/docs/manual-dev/toTopoGeom.html) to create a new topo geometry from the simple feature geometry.

## <span id="examples">EXAMPLES</span>

### <span id="workflow-example">Workflow example</span>

Export vector map into PostGIS:

<div class="code">

    v.out.ogr input=bridges output=PG:dbname=pgis_nc format=PostgreSQL

</div>

Create a new vector map as a link to PostGIS table:

<div class="code">

    v.external input=PG:dbname=pgis_nc layer=bridges

</div>

Check metadata:

<div class="code">

    v.info map=bridges

    ...
     |----------------------------------------------------------------------------|
     | Map format:      PostGIS (PostgreSQL)                                      |
     | DB table:        public.bridges                                            |
     | DB name:         pgis_nc                                                   |
     | Geometry column: wkb_geometry                                              |
     | Feature type:    point                                                     |
     |----------------------------------------------------------------------------|
    ...

</div>

Build PostGIS topology for the link:

<div class="code">

    v.build.pg map=bridges

    ...
    Topology topo_bridges (6), SRID 900914, precision 1
    10938 nodes, 0 edges, 0 faces, 10938 topogeoms in 1 layers
    Layer 1, type Puntal (1), 10938 topogeoms
     Deploy: public.bridges.topo
    ...

</div>

### <span id="dry-run">Dry run</span>

For testing issues use **-p** flag.

<div class="code">

    v.build.pg map=bridges

    Creating new topology schema...

    SELECT topology.createtopology('topo_bridges', \
    find_srid('public', 'bridges', 'wkb_geometry'), 1)

    Adding new topology column...

    SELECT topology.AddTopoGeometryColumn('topo_bridges', \
    'public', 'bridges', 'topo', 'point')

    Building PostGIS topology...

    UPDATE bridges SET topo = topology.toTopoGeom(wkb_geometry, \
    'topo_bridges', 1, 1)


    SELECT topology.TopologySummary('topo_bridges')

</div>

## <span id="see-also">SEE ALSO</span>

*[v.external](https://grass.osgeo.org/grass-stable/manuals/v.external.html), [v.out.ogr](https://grass.osgeo.org/grass-stable/manuals/v.out.ogr.html), [v.out.postgis](https://grass.osgeo.org/grass-stable/manuals/v.out.postgis.html), [v.build](https://grass.osgeo.org/grass-stable/manuals/v.build.html)*

## <span id="author">AUTHOR</span>

Martin Landa, Czech Technical University in Prague, Czech Republic

## SOURCE CODE

Available at: [v.build.pg source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.build.pg) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.build.pg))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
