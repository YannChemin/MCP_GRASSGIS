<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.in.coastline*** - Downloads the OpenStreetMap coastline for the computational region and optionally builds land areas.

## KEYWORDS

[vector](vector.html), [import](topic_import.html), [coastline](keywords.html#coastline), [OSM](keywords.html#OSM), [download](keywords.html#download)

## SYNOPSIS

<div id="name">

**v.in.coastline**  

</div>

**v.in.coastline --help**  

<div id="synopsis">

**v.in.coastline** \[-**u**\] \[**output**=*name*\] \[**land**=*name*\] \[**source**=*string*\] \[**input**=*name*\] \[**overpass_limit**=*float*\] \[**overpass_url**=*string*\[,*string*,...\]\] \[**timeout**=*integer*\] \[**cache**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-u**  
Download the osmdata coastline file again even when a cached copy exists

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

**output**=*name*  
Name for output coastline vector map (lines, land on the left)

**land**=*name*  
Name for output land vector map (areas)

**source**=*string*  
Where to fetch the OpenStreetMap coastline from

Options: *auto, overpass, osmdata, file*

Default: *auto*

**auto**: Overpass for regions up to overpass_limit, osmdata otherwise

**overpass**: Live query of the Overpass API (current OSM, small and medium regions)

**osmdata**: Daily processed global file from osmdata.openstreetmap.de (about 1 GB, downloaded once and cached)

**file**: Local OGR file of coastline lines given in input

**input**=*name*  
Local OGR file of WGS84 coastline lines with land on the left (source=file)

**overpass_limit**=*float*  
Largest region (square degrees of its lat/lon bounding box) that source=auto fetches from Overpass

Default: *1.0*

**overpass_url**=*string\[,*string*,...\]*  
Overpass API interpreter URLs, tried in turn while busy

Default: *https://overpass-api.de/api/interpreter,https://overpass.private.coffee/api/interpreter*

**timeout**=*integer*  
Overpass query timeout (seconds)

Default: *600*

**cache**=*name*  
Directory caching the osmdata coastline file (default: \$XDG_CACHE_HOME/grass/v.in.coastline)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#resolution-of-open-coastline%0Adata" class="toc">Resolution of open coastline data</a>
  - <a href="#land-and-water" class="toc">Land and water</a>
  - <a href="#errors" class="toc">Errors</a>
  - <a href="#licence-and-attribution" class="toc">Licence and attribution</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.in.coastline* downloads the coastline of the current computational region from OpenStreetMap (OSM), the most detailed coastline that is openly licensed and global, and imports it into the current project. It optionally builds the land areas of the region from it.

The **output** map holds the coastline as lines, reprojected to the project CRS and clipped to the region. The **land** map holds the land areas of the region: the region rectangle is cut along the coastline and each resulting face is kept when it lies on the land side. At least one of the two outputs must be given.

The coastline comes from one of two sources (**source**):

- **overpass**: a live query of the [Overpass API](https://wiki.openstreetmap.org/wiki/Overpass_API) for the `natural=coastline` ways of the region. It returns the current OSM data and keeps the OSM way identifier in the `osm_id` column. It suits small and medium regions; the public servers refuse very large requests and are sometimes busy. The servers listed in **overpass_url** are tried in turn, each twice, while they answer that they are busy.
- **osmdata**: the processed global coastline published daily by [osmdata.openstreetmap.de](https://osmdata.openstreetmap.de/data/coast.html) (`coastlines-split-4326`), in which the coastline has been checked and repaired so that it closes. The file (about 930 MB) is downloaded once, converted to a spatially indexed GeoPackage in the **cache** directory and reused by later runs; the **-u** flag downloads it again. An interrupted download resumes where it stopped at the next run.
- **file**: a local OGR file given in **input**, holding coastline lines in WGS84 with the land on their left, such as the osmdata `coastlines-split-4326` shapefile or a saved Overpass export. It allows offline work.

With **source=auto** (the default), regions whose latitude/longitude bounding box covers at most **overpass_limit** square degrees (1 by default, about 111 km x 79 km at 45 degrees latitude) are fetched from Overpass, larger ones from osmdata. The module reports which source it used.

## <span id="notes">NOTES</span>

### Resolution of open coastline data

OSM coastlines are traced by contributors from aerial and satellite imagery, typically at metre-level detail, and follow harbours, jetties and river mouths. The other global open coastlines are much coarser: GSHHG at its full resolution derives from the World Vector Shoreline at 1:250 000, and Natural Earth at its most detailed scale is 1:10 million. National products can be better locally (for example Histolitt, SHOM/IGN, for France), but none covers the globe.

### <span id="land-and-water">Land and water</span>

OSM coastline ways are oriented with the land on their left. To build the land map, the module patches the clipped coastline with the region rectangle, breaks the boundaries at their intersections, removes dangles (coastline pieces that end inside the region, which only occur with OSM errors), and finds the nearest coastline point and its direction from the centroid of every face. The side of that point on which the centroid lies gives the side of the whole face, because the shortest segment from the centroid to the coastline crosses no other coastline. Water areas are the complement of the land areas in the region.

### <span id="errors">Errors</span>

The module stops with an error, rather than return an empty map, when the region contains no coastline at all (it is then either entirely land or entirely sea, which the coastline alone cannot decide), and when the region crosses the antimeridian.

### <span id="licence-and-attribution">Licence and attribution</span>

OSM data are available under the [Open Database License](https://opendatacommons.org/licenses/odbl/) (ODbL 1.0). Maps made from them must credit "(C) OpenStreetMap contributors". The module writes this attribution and the data source and date into the metadata of the output maps (*v.info*).

## <span id="examples">EXAMPLES</span>

Coastline and land areas of the Quiberon peninsula (France), in a project in RGF93 / Lambert-93 (EPSG:2154):

<div id="cb1" class="sourceCode">

``` sourceCode
g.region n=6735000 s=6725000 w=235600 e=245400 res=10
v.in.coastline output=coastline land=land
v.info -t land
```

</div>

Coastline of the whole region from the cached global file, with a cache directory shared between projects:

<div id="cb2" class="sourceCode">

``` sourceCode
v.in.coastline source=osmdata cache=$HOME/GISDATA/osm_coastline output=coastline
```

</div>

A land/sea raster mask from the land areas:

<div id="cb3" class="sourceCode">

``` sourceCode
v.to.rast input=land output=land use=val value=1
r.mapcalc expression="sea = if(isnull(land), 1, null())"
```

</div>

## <span id="requirements">REQUIREMENTS</span>

Internet access; the GDAL Python bindings for **source=osmdata**.

## <span id="see-also">SEE ALSO</span>

*[v.clip](https://grass.osgeo.org/grass-stable/manuals/v.clip.html), [v.import](https://grass.osgeo.org/grass-stable/manuals/v.import.html), [v.in.osm](https://grass.osgeo.org/grass-stable/manuals/addons/v.in.osm.html), [v.in.region](https://grass.osgeo.org/grass-stable/manuals/v.in.region.html), [v.to.rast](https://grass.osgeo.org/grass-stable/manuals/v.to.rast.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [v.in.coastline source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/v.in.coastline) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/v.in.coastline))

Latest change: Tuesday Dec 01 09:39:17 2026 in commit: 93717f52599d524a83c3f6a7bc07638f881f6d76

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
