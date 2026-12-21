# r.geoserver.publish

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/raster/r.geoserver`
> **Language**: make, python, shell. Entry point: `r.geoserver.publish/r.geoserver.publish.py`.
> **Status**: local source; also in grass-addons (online).

Publishes a raster map or STRDS set through the geoserver-grass-raster-datastore.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input | string | yes | no |  | Name of raster map or space time raster dataset |
| host | string | yes | no |  | GeoServer host including URI scheme |
| port | string | yes | no |  | GeoServer port |
| user | string | yes | no |  | GeoServer user |
| password | string | yes | no |  | GeoServer password |
| workspace | string | yes | no |  | GeoServer workspace |
| coveragestore | string | yes | no |  | GeoServer coveragestore |
| layername | string | yes | no |  | Layername |
| title | string | no | no |  | Layer title |
| gs_file_path | string | yes | no |  | GeoServer filepath to GRASS mapset |
| type | string | no | no | auto | Data set type of input |

## Source map

- `r.geoserver.publish/r.geoserver.publish.py`: `main@130`
- `r.geoserver.publish/testsuite/test_r_geoserver_publish.py`: `check_geoserver_connection@38`
- `r.geoserver.style/r.geoserver.style.py`: `main@110`
- `r.geoserver.style/testsuite/test_r_geoserver_style.py`: `check_geoserver_connection@37`
- `t.geoserver.publish/t.geoserver.publish.py`: `cleanup@80`, `get_env@113`, `get_color_rules@124`, `create_imagemosaic_auxfiles@145`, `create_imagemosaic_coveragestore@169`, `generate_postbody_for_layer@202`, `create_geoserver_layer@250`, `update_geoserver_layer@278`, `zip_mosaic_definition_and_granules@308`, `upload_new_imagemosaic@317`, `main@338`

