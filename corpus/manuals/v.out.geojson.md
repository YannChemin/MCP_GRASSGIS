<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.out.geojson*** - Exports vector map to GeoJSON format into projection with given EPSG code.

## KEYWORDS

[vector](vector.html), [export](topic_export.html), [projection](keywords.html#projection)

## SYNOPSIS

<div id="name">

**v.out.geojson**  

</div>

**v.out.geojson --help**  

<div id="synopsis">

**v.out.geojson** **input**=*name* **output**=*name* \[**epsg**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*name* **\[required\]**  
Name of input vector map

Input vector map

**output**=*name* **\[required\]**  
Output GeoJSON file. "-" to write to stdout

**epsg**=*integer*  
Output EPSG code

Default: *4326*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#export-vector-map-as-geojson-in-epsg:4326" class="toc">Export vector map as GeoJSON in EPSG:4326</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.out.geojson* exports GRASS GIS vector map to GeoJSON format into projection with given EPSG code.

## <span id="examples">EXAMPLES</span>

### <span id="export-vector-map-as-geojson-in-epsg:4326">Export vector map as GeoJSON in EPSG:4326</span>

<div class="code">

    v.out.geojson input=vhr output=- epsg=4326

</div>

## <span id="see-also">SEE ALSO</span>

*[v.out.ogr](v.out.ogr.html)*

## <span id="author">AUTHOR</span>

Anika Weinmann, [mundialis](https://www.mundialis.de/)

## SOURCE CODE

Available at: [v.out.geojson source code](https://github.com/OSGeo/grass-addons/tree/community/mundialis/v.out.geojson) ([history](https://github.com/OSGeo/grass-addons/commits/community/mundialis/v.out.geojson))

Latest change: Tuesday Sep 15 16:34:39 2026 in commit: b40b08a5ad077264c960116cea2778c0f590a428

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
