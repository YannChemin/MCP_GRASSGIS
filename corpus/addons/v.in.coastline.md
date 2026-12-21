# v.in.coastline

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/v.in.coastline`
> **Language**: make, python. Entry point: `v.in.coastline.py`.
> **Status**: local source; not necessarily published online.

Downloads the OpenStreetMap coastline for the computational region and optionally builds land areas.

## Interface (from parser directives / C definitions)

Flags:

- `-u` Download the osmdata coastline file again even when a cached copy exists

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| land |  | no |  |  | Name for output land vector map (areas) |
| source | string |  |  | auto | Where to fetch the OpenStreetMap coastline from |
| overpass_limit | double |  |  | 1.0 | Largest region (square degrees of its lat/lon bounding box) that source=auto fetches from Overpass |
| overpass_url | string |  | yes | https://overpass-api.de/api/interpreter,https://overpass.private.coffee/api/interpreter | Overpass API interpreter URLs, tried in turn while busy |
| timeout | integer |  |  | 600 | Overpass query timeout (seconds) |
| cache |  | no |  |  | Directory caching the osmdata coastline file (default: $XDG_CACHE_HOME/grass/v.in.coastline) |

## Source map

- `tests/conftest.py`: `lambert93_session@13`, `coast_setup@22`, `latlon_session@30`, `latlon_setup@39`
- `tests/v_in_coastline_test.py`: `write_coastline@32`, `land_fraction@49`, `area_m2@55`, `test_land_side_from_direction@68`, `test_file_without_input_fails@80`, `test_no_coastline_in_region_fails@88`, `run_or_skip@97`, `test_an_output_is_required@107`, `test_coastline_and_land@113`, `test_open_sea_fails@136`
- `v.in.coastline.py`: `cleanup@120`, `tmp_map@135`, `region_bbox_lonlat@142`, `http_open@194`, `download@207`, `fetch_overpass@236`, `osmdata_cache@323`, `extract_file@374`, `fetch_osmdata@401`, `classify_land@424`, `main@462`

## Documentation found in the project

<!-- source: v.in.coastline.html -->

## DESCRIPTION

*v.in.coastline* downloads the coastline of the current computational region from OpenStreetMap (OSM), the most detailed coastline that is openly licensed and global, and imports it into the current project. It optionally builds the land areas of the region from it.

The **output** map holds the coastline as lines, reprojected to the project CRS and clipped to the region. The **land** map holds the land areas of the region: the region rectangle is cut along the coastline and each resulting face is kept when it lies on the land side. At least one of the two outputs must be given.

The coastline comes from one of two sources (**source**):

- **overpass**: a live query of the [Overpass API](https://wiki.openstreetmap.org/wiki/Overpass_API) for the `natural=coastline` ways of the region. It returns the current OSM data and keeps the OSM way identifier in the `osm_id` column. It suits small and medium regions; the public servers refuse very large requests and are sometimes busy. The servers listed in **overpass_url** are tried in turn, each twice, while they answer that they are busy.
- **osmdata**: the processed global coastline published daily by [osmdata.openstreetmap.de](https://osmdata.openstreetmap.de/data/coast.html) (`coastlines-split-4326`), in which the coastline has been checked and repaired so that it closes. The file (about 930 MB) is downloaded once, converted to a spatially indexed GeoPackage in the **cache** directory and reused by later runs; the **-u** flag downloads it again. An interrupted download resumes where it stopped at the next run.
- **file**: a local OGR file given in **input**, holding coastline lines in WGS84 with the land on their left, such as the osmdata `coastlines-split-4326` shapefile or a saved Overpass export. It allows offline work.

With **source=auto** (the default), regions whose latitude/longitude bounding box covers at most **overpass_limit** square degrees (1 by default, about 111 km x 79 km at 45 degrees latitude) are fetched from Overpass, larger ones from osmdata. The module reports which source it used.

## NOTES

### Resolution of open coastline data

OSM coastlines are traced by contributors from aerial and satellite imagery, typically at metre-level detail, and follow harbours, jetties and river mouths. The other global open coastlines are much coarser: GSHHG at its full resolution derives from the World Vector Shoreline at 1:250 000, and Natural Earth at its most detailed scale is 1:10 million. National products can be better locally (for example Histolitt, SHOM/IGN, for France), but none covers the globe.

### Land and water

OSM coastline ways are oriented with the land on their left. To build the land map, the module patches the clipped coastline with the region rectangle, breaks the boundaries at their intersections, removes dangles (coastline pieces that end inside the region, which only occur with OSM errors), and finds the nearest coastline point and its direction from the centroid of every face. The side of that point on which the centroid lies gives the side of the whole face, because the shortest segment from the centroid to the coastline crosses no other coastline. Water areas are the complement of the land areas in the region.

### Errors

The module stops with an error, rather than return an empty map, when the region contains no coastline at all (it is then either entirely land or entirely sea, which the coastline alone cannot decide), and when the region crosses the antimeridian.

### Licence and attribution

OSM data are available under the [Open Database License](https://opendatacommons.org/licenses/odbl/) (ODbL 1.0). Maps made from them must credit "(C) OpenStreetMap contributors". The module writes this attribution and the data source and date into the metadata of the output maps (*v.info*).

## EXAMPLES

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

## REQUIREMENTS

Internet access; the GDAL Python bindings for **source=osmdata**.

## SEE ALSO

*[v.clip](https://grass.osgeo.org/grass-stable/manuals/v.clip.html), [v.import](https://grass.osgeo.org/grass-stable/manuals/v.import.html), [v.in.osm](https://grass.osgeo.org/grass-stable/manuals/addons/v.in.osm.html), [v.in.region](https://grass.osgeo.org/grass-stable/manuals/v.in.region.html), [v.to.rast](https://grass.osgeo.org/grass-stable/manuals/v.to.rast.html)*

## AUTHORS

Yann Chemin

<!-- source: v.in.coastline.md -->

## DESCRIPTION

*v.in.coastline* downloads the coastline of the current computational
region from OpenStreetMap (OSM), the most detailed coastline that is
openly licensed and global, and imports it into the current project. It
optionally builds the land areas of the region from it.

The **output** map holds the coastline as lines, reprojected to the
project CRS and clipped to the region. The **land** map holds the land
areas of the region: the region rectangle is cut along the coastline and
each resulting face is kept when it lies on the land side. At least one of
the two outputs must be given.

The coastline comes from one of two sources (**source**):

- **overpass**: a live query of the
  [Overpass API](https://wiki.openstreetmap.org/wiki/Overpass_API) for the
  `natural=coastline` ways of the region. It returns the current OSM data
  and keeps the OSM way identifier in the `osm_id` column. It suits small
  and medium regions; the public servers refuse very large requests and are
  sometimes busy. The servers listed in **overpass_url** are tried in turn,
  each twice, while they answer that they are busy.
- **osmdata**: the processed global coastline published daily by
  [osmdata.openstreetmap.de](https://osmdata.openstreetmap.de/data/coast.html)
  (`coastlines-split-4326`), in which the coastline has been checked and
  repaired so that it closes. The file (about 930 MB) is downloaded once,
  converted to a spatially indexed GeoPackage in the **cache** directory
  and reused by later runs; the **-u** flag downloads it again. An
  interrupted download resumes where it stopped at the next run.
- **file**: a local OGR file given in **input**, holding coastline lines in
  WGS84 with the land on their left, such as the osmdata
  `coastlines-split-4326` shapefile or a saved Overpass export. It allows
  offline work.

With **source=auto** (the default), regions whose latitude/longitude
bounding box covers at most **overpass_limit** square degrees (1 by
default, about 111 km x 79 km at 45 degrees latitude) are fetched from
Overpass, larger ones from osmdata. The module reports which source it
used.

## NOTES

### Resolution of open coastline data

OSM coastlines are traced by contributors from aerial and satellite
imagery, typically at metre-level detail, and follow harbours, jetties and
river mouths. The other global open coastlines are much coarser: GSHHG at
its full resolution derives from the World Vector Shoreline at 1:250 000,
and Natural Earth at its most detailed scale is 1:10 million. National
products can be better locally (for example Histolitt, SHOM/IGN, for
France), but none covers the globe.

### Land and water

OSM coastline ways are oriented with the land on their left. To build the
land map, the module patches the clipped coastline with the region
rectangle, breaks the boundaries at their intersections, removes dangles
(coastline pieces that end inside the region, which only occur with OSM
errors), and finds the nearest coastline point and its direction from the
centroid of every face. The side of that point on which the centroid lies
gives the side of the whole face, because the shortest segment from the
centroid to the coastline crosses no other coastline. Water areas are the
complement of the land areas in the region.

### Errors

The module stops with an error, rather than return an empty map, when the
region contains no coastline at all (it is then either entirely land or
entirely sea, which the coastline alone cannot decide), and when the region
crosses the antimeridian.

### Licence and attribution

OSM data are available under the
[Open Database License](https://opendatacommons.org/licenses/odbl/) (ODbL
1.0). Maps made from them must credit "(C) OpenStreetMap contributors". The
module writes this attribution and the data source and date into the
metadata of the output maps (*v.info*).

## EXAMPLES

Coastline and land areas of the Quiberon peninsula (France), in a project
in RGF93 / Lambert-93 (EPSG:2154):

```sh
g.region n=6735000 s=6725000 w=235600 e=245400 res=10
v.in.coastline output=coastline land=land
v.info -t land
```

Coastline of the whole region from the cached global file, with a cache
directory shared between projects:

```sh
v.in.coastline source=osmdata cache=$HOME/GISDATA/osm_coastline output=coastline
```

A land/sea raster mask from the land areas:

```sh
v.to.rast input=land output=land use=val value=1
r.mapcalc expression="sea = if(isnull(land), 1, null())"
```

## REQUIREMENTS

Internet access; the GDAL Python bindings for **source=osmdata**.

## SEE ALSO

*[v.clip](https://grass.osgeo.org/grass-stable/manuals/v.clip.html),
[v.import](https://grass.osgeo.org/grass-stable/manuals/v.import.html),
[v.in.osm](https://grass.osgeo.org/grass-stable/manuals/addons/v.in.osm.html),
[v.in.region](https://grass.osgeo.org/grass-stable/manuals/v.in.region.html),
[v.to.rast](https://grass.osgeo.org/grass-stable/manuals/v.to.rast.html)*

## AUTHORS

Yann Chemin

