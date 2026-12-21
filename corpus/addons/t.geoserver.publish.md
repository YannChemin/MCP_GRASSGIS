# t.geoserver.publish

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/raster/r.geoserver`
> **Language**: make, python, shell. Entry point: `t.geoserver.publish/t.geoserver.publish.py`.
> **Status**: local source; also in grass-addons (online).

Exports GRASS GIS STRDS to GeoServer and styles it.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input |  |  |  |  | Input STRDS |
| layername_prefix | string | no | no |  | Prefix for layernames. All published layers will have the prefix, an underscore and an continuous digit suffix |
| color | string | no | no |  | Name of color table for layer styling |
| mosaic_layername | string | no | no |  | Name of a single image mosaic layer to be created |

## Source map

- `r.geoserver.publish/r.geoserver.publish.py`: `main@130`
- `r.geoserver.publish/testsuite/test_r_geoserver_publish.py`: `check_geoserver_connection@38`
- `r.geoserver.style/r.geoserver.style.py`: `main@110`
- `r.geoserver.style/testsuite/test_r_geoserver_style.py`: `check_geoserver_connection@37`
- `t.geoserver.publish/t.geoserver.publish.py`: `cleanup@80`, `get_env@113`, `get_color_rules@124`, `create_imagemosaic_auxfiles@145`, `create_imagemosaic_coveragestore@169`, `generate_postbody_for_layer@202`, `create_geoserver_layer@250`, `update_geoserver_layer@278`, `zip_mosaic_definition_and_granules@308`, `upload_new_imagemosaic@317`, `main@338`

