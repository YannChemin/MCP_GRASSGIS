# v.in.wfs2

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.in.wfs2`
> **Language**: make, python. Entry point: `v.in.wfs2.py`.
> **Status**: local source; not necessarily published online.

Downloads and imports data from WFS server.

## Interface (from parser directives / C definitions)

Flags:

- `-r` Restrict fetch to features which touch the region
- `-c` Get capabilities

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| url | string | yes |  |  | URL of WFS server |
| layers | string | yes | yes |  | Layers to request from server |
| srs | integer |  |  | 4326 | EPSG number of source projection for request |
| region | string |  |  |  | Named region to request data for (only with r flag) |
| wfs_version | string |  |  | 1.1.0 | WFS standard |
| maximum_features | integer |  |  |  | (default: unlimited) |
| urlparams | string |  |  |  | Addition query parameters for server (only with GRASS driver) |
| driver | string |  |  | WFS_GRASS | WFS driver |

## Source map

- `v.in.wfs2.py`: `main@110`

## Documentation found in the project

<!-- source: v.in.wfs2.html -->

## DESCRIPTION

*v.in.wfs2* imports OGC WFS maps (Web Feature Service) from external servers.

## EXAMPLES

Parks in Canada:

<div class="code">

    v.in.wfs2 url=http://www2.dmsolutions.ca/cgi-bin/mswfs_gmap output=parks srs=42304 layers=park wfs_version=1.1.0

</div>

## SEE ALSO

*[g.region](https://grass.osgeo.org/grass-stable/manuals/g.region.html), [r.in.wms](https://grass.osgeo.org/grass-stable/manuals/r.in.wms.html), [v.in.ogr](https://grass.osgeo.org/grass-stable/manuals/v.in.ogr.html)*

## AUTHOR

Stepan Turek

<!-- source: v.in.wfs2.md -->

## DESCRIPTION

*v.in.wfs2* imports OGC WFS maps (Web Feature Service) from external
servers.

## EXAMPLES

Parks in Canada:

```sh
v.in.wfs2 url=http://www2.dmsolutions.ca/cgi-bin/mswfs_gmap output=parks srs=42304 layers=park wfs_version=1.1.0
```

## SEE ALSO

*[g.region](https://grass.osgeo.org/grass-stable/manuals/g.region.html),
[r.in.wms](https://grass.osgeo.org/grass-stable/manuals/r.in.wms.html),
[v.in.ogr](https://grass.osgeo.org/grass-stable/manuals/v.in.ogr.html)*

## AUTHOR

Stepan Turek

