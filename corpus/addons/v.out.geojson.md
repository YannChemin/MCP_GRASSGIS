# v.out.geojson

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/v.out.geojson`
> **Language**: make, python, shell. Entry point: `v.out.geojson.py`.
> **Status**: local source; not necessarily published online.

Exports vector map to GeoJSON format into projection with given EPSG code.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input |  | yes |  |  | Input vector map |
| output |  | yes |  |  | Output GeoJSON file. "-" to write to stdout |
| epsg | integer | no | no | 4326 | Output EPSG code |

## Source map

- `v.out.geojson.py`: `cleanup@67`, `create_tmp_location@84`, `get_actual_location@120`, `main@134`

## Documentation found in the project

<!-- source: v.out.geojson.html -->

## DESCRIPTION

*v.out.geojson* exports GRASS GIS vector map to GeoJSON format into projection with given EPSG code.

## EXAMPLES

### Export vector map as GeoJSON in EPSG:4326

<div class="code">

    v.out.geojson input=vhr output=- epsg=4326

</div>

## SEE ALSO

*[v.out.ogr](v.out.ogr.html)*

## AUTHOR

Anika Weinmann, [mundialis](https://www.mundialis.de/)

<!-- source: v.out.geojson.md -->

## DESCRIPTION

*v.out.geojson* exports GRASS GIS vector map to GeoJSON format into
projection with given EPSG code.

## EXAMPLES

### Export vector map as GeoJSON in EPSG:4326

```sh
v.out.geojson input=vhr output=- epsg=4326
```

## SEE ALSO

*[v.out.ogr](v.out.ogr.md)*

## AUTHOR

Anika Weinmann, [mundialis](https://www.mundialis.de/)

