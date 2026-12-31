# t.stac.item

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/temporal/t.stac/t.stac.item`
> **Language**: make, python. Entry point: `t.stac.item.py`.
> **Status**: local source; not necessarily published online.

Downloads and imports data from a STAC API server.

## Interface (from parser directives / C definitions)

Flags:

- `-m` Collection Search Item Summary
- `-i` Item metadata
- `-a` Asset metadata
- `-d` Dowload and import assets
- `-p` Pretty print the JSON output

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| url | string | yes |  |  | STAC API Client URL |
| collection_id | string | yes | no |  | Collection Id. |
| request_method | string | no | no | POST | The HTTP method to use when making a request to the service. |
| settings |  | no |  |  | '-' for standard input |
| max_items | integer | no | no | 1000 | The maximum number of items to return from the search, even if there are more matching results. |
| limit | integer | no | no | 100 | A recommendation to the service as to the number of items to return per page of results. Defaults to 100. |
| ids | string | no | no |  | List of one or more Item ids to filter on. |
| bbox | double | no | yes |  | The bounding box of the request in WGS84 (example [-72.5,40.5,-72,41]). (default is current region) |
| intersects |  | no |  |  | Results filtered to only those intersecting the geometry. |
| datetime |  | no |  |  | Either a single datetime or datetime range used to filter results. |
| query |  | no |  |  | List or JSON of query parameters as per the STAC API query extension. |
| filter |  | no |  |  | JSON of query parameters as per the STAC API filter extension |
| asset_keys | string | no | yes |  | List of one or more asset keys to filter item downloads. |
| item_roles | string | no | yes |  | List of one or more item roles to filter by. |
| filter_lang | string | no | no |  | Language variant used in the filter body. If filter is a dictionary or not provided, defaults to cql2-json. If filter is a string, defaults to cql2-text. |
| sortby |  | no |  |  | A single field or list of fields to sort the response by |
| format | string | no | no | json | Output format |
| strds_output |  | no |  |  | Spatial Temporal Raster Dataset Registration File |
| items_vector | string | no | no |  | Name of vector containing STAC item boundaries and metadata. |
| method | string | no | no | nearest | Resampling method to use for reprojection (required if location projection not longlat) |
| resolution | string | no | no | estimated | Resolution of output raster map (default: estimated) |
| resolution_value | double | no | no |  | Resolution of output raster map (use with option resolution=value) |
| extent | string | no | no | input | Output raster map extent |

## Source map

- `t.stac.item.py`: `add_sys_path@279`, `collect_item_assets@289`, `main@325`

## Documentation found in the project

<!-- source: t.stac.item.html -->

## DESCRIPTION

*t.stac.item* is a tool for exploring and importing SpatioTemporal Asset Catalog item metadata and assets into GRASS GIS. The tool is based on the [PySTAC_Client (0.8)](https://pystac-client.readthedocs.io/en/stable/) library and allows you to search items in a STAC Catalog. The search can be done by specifying the item ID, collection ID, datatime or by using a search query. The full list of search parameters and documentation can be found at [PySTAC_Client ItemSearch](https://pystac-client.readthedocs.io/en/stable/api.html#item-search).

## NOTES

The *t.stac.item* tool is part of the [t.stac](https://grass.osgeo.org/grass-stable/manuals/t.stac.html) temporal data processing framework. The tool requries that the data provider has implement the STAC API and conforms to *Item Search* specification.

## REQUIREMENTS

- [PySTAC (1.10.x)](https://pystac.readthedocs.io/en/stable/installation.html)
- [PySTAC_Client (0.8)](https://pystac-client.readthedocs.io/en/stable/)
- tqdm (4.66.x)
- numpy (1.26.x)

## EXAMPLES

### Get the item metadata from a STAC API.

``` code
    t.stac.catalog url="https://earth-search.aws.element84.com/v1/"
    t.stac.collection url="https://earth-search.aws.element84.com/v1/" collection_id="sentinel-2-l2a"
    t.stac.item -i url="https://earth-search.aws.element84.com/v1/" collection_id="sentinel-2-l2a" item_id="S2B_36QWD_20220301_0_L2A"
```

### Get the asset metadata from a STAC API.

``` code
    t.stac.item -a url="https://earth-search.aws.element84.com/v1/" collection_id="sentinel-2-l2a" item_id="S2B_36QWD_20220301_0_L2A"
```

### Use datetime filter

``` code
    t.stac.item url="https://earth-search.aws.element84.com/v1/" collection_id="sentinel-2-l2a" datetime=2017-06-10/2017-06-11
```

### Use query option

``` code
    t.stac.item url="https://earth-search.aws.element84.com/v1/" collection_id="sentinel-2-l2a" query='{"eo:cloud_cover":{"lt":10}}'
```

To read more about \`query\` option please look at \[pystac_client documentation\](https://pystac-client.readthedocs.io/en/stable/tutorials/cql2-filter.html)

### Dpwnload the asset from a STAC API.

``` code
    t.stac.item -d url="https://earth-search.aws.element84.com/v1/" collection_id="sentinel-2-l2a" item_id="S2B_36QWD_20220301_0_L2A"
```

## SEE ALSO

*[t.stac.collection](https://grass.osgeo.org/grass-stable/manuals/t.stac.collection.html), [t.stac.catalog](https://grass.osgeo.org/grass-stable/manuals/t.stac.catalog.html)*

[GRASS GIS Wiki: temporal data processing](https://grasswiki.osgeo.org/wiki/Temporal_data_processing)

## AUTHORS

Corey T. White  

## Sponsors

- <a href="https://openplains.com" target="_blank">OpenPlains Inc.</a>
- <a href="https://geospatial.ncsu.edu/geoforall/" target="_blank">NCSU GeoForAll Lab</a>

Center for Geospatial Analytics at North Carolina State University

<!-- source: t.stac.item.md -->

## DESCRIPTION

*t.stac.item* is a tool for exploring and importing SpatioTemporal Asset
Catalog item metadata and assets into GRASS GIS. The tool is based on
the [PySTAC\_Client
(0.8)](https://pystac-client.readthedocs.io/en/stable/) library and
allows you to search items in a STAC Catalog. The search can be done by
specifying the item ID, collection ID, datatime or by using a search
query. The full list of search parameters and documentation can be found
at [PySTAC\_Client
ItemSearch](https://pystac-client.readthedocs.io/en/stable/api.html#item-search).

## NOTES

The *t.stac.item* tool is part of the
[t.stac](https://grass.osgeo.org/grass-stable/manuals/t.stac.html)
temporal data processing framework. The tool requries that the data
provider has implement the STAC API and conforms to *Item Search*
specification.

## REQUIREMENTS

- [PySTAC
    (1.10.x)](https://pystac.readthedocs.io/en/stable/installation.html)
- [PySTAC\_Client
    (0.8)](https://pystac-client.readthedocs.io/en/stable/)
- tqdm (4.66.x)
- numpy (1.26.x)

## EXAMPLES

### Get the item metadata from a STAC API

```sh
    t.stac.catalog url="https://earth-search.aws.element84.com/v1/"
    t.stac.collection url="https://earth-search.aws.element84.com/v1/" collection_id="sentinel-2-l2a"
    t.stac.item -i url="https://earth-search.aws.element84.com/v1/" collection_id="sentinel-2-l2a" item_id="S2B_36QWD_20220301_0_L2A"
```

### Get the asset metadata from a STAC API

```sh
    t.stac.catalog url="https://earth-search.aws.element84.com/v1/"
    t.stac.collection url="https://earth-search.aws.element84.com/v1/" collection_id="sentinel-2-l2a"
    t.stac.item -a url="https://earth-search.aws.element84.com/v1/" collection_id="sentinel-2-l2a" item_id="S2B_36QWD_20220301_0_L2A"
```

### Use datetime filter

```sh
    t.stac.item url="https://earth-search.aws.element84.com/v1/" collection_id="sentinel-2-l2a" datetime=2017-06-10/2017-06-11
```

### Use query option

```sh
    t.stac.item url="https://earth-search.aws.element84.com/v1/" collection_id="sentinel-2-l2a" query='{"eo:cloud_cover":{"lt":10}}'
```

To read more about `query` option please look at [pystac_client documentation](https://pystac-client.readthedocs.io/en/stable/tutorials/cql2-filter.html)

### Dpwnload the asset from a STAC API

```sh
    t.stac.item -d url="https://earth-search.aws.element84.com/v1/" collection_id="sentinel-2-l2a" item_id="S2B_36QWD_20220301_0_L2A"
```

### Download and import filtering by asset

```sh
    t.stac.item url="https://earth-search.aws.element84.com/v1/" collection_id="sentinel-2-l2a" query='{"eo:cloud_cover":{"lt":10}}' asset=red,nir
```

## SEE ALSO

*Requirements
[t.stac.collection](https://grass.osgeo.org/grass-stable/manuals/t.stac.collection.html),
[t.stac.catalog](https://grass.osgeo.org/grass-stable/manuals/t.stac.catalog.html)*

[GRASS GIS Wiki: temporal data
processing](https://grasswiki.osgeo.org/wiki/Temporal_data_processing)

## AUTHORS

Corey T. White

## Sponsors

- [OpenPlains Inc.](https://openplains.com)
- [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)

Center for Geospatial Analytics at North Carolina State University

