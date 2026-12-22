# i.create.stac

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/athen_urban-green/grass-gis-addons/i.create.stac`
> **Language**: make, python. Entry point: `i.create.stac.py`.
> **Status**: local source; not necessarily published online.

Creates a STAC item with all parsed bands

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| product_paths | string | yes | yes |  | Products to add to STAC item |
| product_names | string | yes | yes |  | Products to create STAC items for (e.g. "NDVI, NDWI") |
| s2_id | string | yes |  |  | Sentinel-2 ID used extract date and time |
| stac_id_prefix | string | yes |  |  | Prefix for STAC item ID |
| stac_title | string | yes |  |  | Title for STAC items |
| stac_description | string | yes |  |  | Description for the STAC item |
| stac_catalog | string | yes |  |  | Root folder of STAC catalog |
| stac_collections | string | yes |  |  | Name of STAC collections to add items to |
| asset_dir | string | yes |  |  | Directory for asset to construct download URL |

## Source map

- `i.create.stac.py`: `main@98`

## Documentation found in the project

<!-- source: i.create.stac.html -->

## Description

*i.create.stac* creates and publishes STAC items for raster products, deriving the item timestamp from a Sentinel-2 scene identifier. Each product is posted to the configured STAC collection endpoint and the collection extent is recomputed from all items after insertion.

## Notes

- The number of values in **product_paths**, **product_names**, and **stac_collections** must be identical.
- For each product, one STAC item is generated and posted to `<stac_catalog>/collections/<collection>/items`.
- After publishing an item, the module fetches all collection items and updates the collection extent accordingly.
- The generated item ID format is `<stac_id_prefix>_<product_name>_<s2_datetime_token>`.

## EXAMPLES

<div class="code">

    i.create.stac \
        product_paths="data/ndvi.tif,data/ndwi.tif" \
        product_names="NDVI,NDWI" \
        s2_id="S2C_MSIL2A_20251203T092351_N0511_R093_T35SKC_20251203T130213" \
        stac_id_prefix="s2_indices" \
        stac_title="Sentinel-2 indices" \
        stac_description="Sentinel-2 NDVI and NDWI products for Athens urban green monitoring" \
        stac_catalog="http://localhost:8000/stac" \
        stac_collections="s2_ndvi,s2_ndwi"

</div>

## Python dependencies

This module relies on Python packages `pystac`, `requests`, and `rio-stac`.

## SEE ALSO

- [pystac documentation](https://pystac.readthedocs.io/en/stable/)
- [rio-stac documentation](https://rio-stac.readthedocs.io/en/stable/)

## AUTHORS

Jonas Pischke, [mundialis GmbH & Co. KG](https://www.mundialis.de/), Germany

<!-- source: i.create.stac.md -->

## Description

*i.create.stac* creates and publishes STAC items for raster products,
deriving the item timestamp from a Sentinel-2 scene identifier. Each
product is posted to the configured STAC collection endpoint and the
collection extent is recomputed from all items after insertion.

## Notes

- The number of values in **product_paths**, **product_names**, and
  **stac_collections** must be identical.
- For each product, one STAC item is generated and posted to
  `<stac_catalog>/collections/<collection>/items`.
- After publishing an item, the module fetches all collection items and
  updates the collection extent accordingly.
- The generated item ID format is
  `<stac_id_prefix>_<product_name>_<s2_datetime_token>`.

## EXAMPLES

```sh
i.create.stac \
    product_paths="data/ndvi.tif,data/ndwi.tif" \
    product_names="NDVI,NDWI" \
    s2_id="S2C_MSIL2A_20251203T092351_N0511_R093_T35SKC_20251203T130213" \
    stac_id_prefix="s2_indices" \
    stac_title="Sentinel-2 indices" \
    stac_description="Sentinel-2 NDVI and NDWI products for Athens urban green monitoring" \
    stac_catalog="http://localhost:8000/stac" \
    stac_collections="s2_ndvi,s2_ndwi"
```

## Python dependencies

This module relies on Python packages `pystac`, `requests`, and
`rio-stac`.

## SEE ALSO

- [pystac documentation](https://pystac.readthedocs.io/en/stable/)
- [rio-stac documentation](https://rio-stac.readthedocs.io/en/stable/)

## AUTHORS

Jonas Pischke, [mundialis GmbH & Co. KG](https://www.mundialis.de/),
Germany

