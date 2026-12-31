# g.download.location

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/general/g.download.location`
> **Language**: make, python. Entry point: `g.download.location.py`.
> **Status**: local source; not necessarily published online.

Get GRASS Location from an URL or file path

**Label**: Download GRASS Location from the web

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| url | string | yes | no |  | URL of ZIP, TAR.GZ, or other similar archive |
| name |  | no | no |  |  |
| path |  | no | no |  |  |
| dbase | string | no | no |  | This option is obsolete and replaced by path |

## Source map

- `g.download.location.py`: `move_extracted_files@81`, `extract_zip@110`, `extract_tar@137`, `download_end_extract@163`, `is_location_valid@201`, `find_location_in_directory@214`, `location_name_from_url@243`, `main@247`

## Documentation found in the project

<!-- source: g.download.location.html -->

## DESCRIPTION

*g.download.location* downloads an archived (e.g., `.zip` or `.tar.gz`) location from a given URL and unpacks it to a specified or current GRASS GIS Spatial Database. URL can be also a local file on the disk. If the archive contains a directory which contains a location, the module will recognize that and use the location automatically. First directory which is a location is used. Other locations or any other files are ignored.

## SEE ALSO

*[g.mapset](https://grass.osgeo.org/grass-stable/manuals/g.mapset.html), [g.mapsets](https://grass.osgeo.org/grass-stable/manuals/g.mapsets.html), [r.proj](https://grass.osgeo.org/grass-stable/manuals/r.proj.html), [v.proj](https://grass.osgeo.org/grass-stable/manuals/v.proj.html), [g.proj.all](g.proj.all.html)*

## AUTHOR

Vaclav Petras, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)

<!-- source: g.download.location.md -->

## DESCRIPTION

*g.download.location* downloads an archived (e.g., `.zip` or `.tar.gz`)
location from a given URL and unpacks it to a specified or current GRASS
GIS Spatial Database. URL can be also a local file on the disk. If the
archive contains a directory which contains a location, the module will
recognize that and use the location automatically. First directory which
is a location is used. Other locations or any other files are ignored.

## SEE ALSO

*[g.mapset](https://grass.osgeo.org/grass-stable/manuals/g.mapset.html),
[g.mapsets](https://grass.osgeo.org/grass-stable/manuals/g.mapsets.html),
[r.proj](https://grass.osgeo.org/grass-stable/manuals/r.proj.html),
[v.proj](https://grass.osgeo.org/grass-stable/manuals/v.proj.html),
[g.proj.all](g.proj.all.md)*

## AUTHOR

Vaclav Petras, [NCSU GeoForAll
Lab](https://geospatial.ncsu.edu/geoforall/)

