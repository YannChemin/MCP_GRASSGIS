# i.sentinel_1.forest.mask

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/i.sentinel_1/i.sentinel_1.forest.mask`
> **Language**: make, python. Entry point: `i.sentinel_1.forest.mask.py`.
> **Status**: local source; not necessarily published online.

Creates Sentinel-1 monthly mosaic based forest mask

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| aoi |  | no |  |  | Polygon of the area of interest to set computational region |
| sar_img_vv |  | yes |  |  | Raster map containing VV gamma0 SAR image (db) |
| sar_img_vh |  | yes |  |  | Raster map containing VH gamma0 SAR image (db) |
| vh_thresh |  | no |  | -28.0 | Threshold marking lower border of forest-representing VH backscatter values to create core forest mask |
| vv_vh_ratio_thresh |  | no |  | 10.0,20.0 | Thresholds of forest-representing VV/VH ratio interval to create core forest mask |
| rvi_thresh |  | no |  | 0.2 | Threshold marking lower border of forest-representing RVI values to create core forest mask |
| seg_threshold |  | no |  | 0.017 | Distinction threshold used for image segmentation |
| seg_iterations |  | no |  | 30 | Maximum number of iteratons used for image segmentation |
| seg_minsize |  | no |  |  | Minimum cell number in a segment used for image segmentation |
| forest_mask |  | yes |  |  | Name of output raster map containing the forest mask |
| forest_mask_vect |  | no |  |  | Name of output vector map containing the forest mask |

## Source map

- `i.sentinel_1.forest.mask.py`: `cleanup@116`, `calc_vv_vh_ratio_and_rvi@125`, `create_forest_segments@180`, `smooth_forest_mask@247`, `main@292`

## Documentation found in the project

<!-- source: i.sentinel_1.forest.mask.html -->

## DESCRIPTION

*i.sentinel_1.forest.mask* creates a forest mask using a combination of image segmentation and a rule-based classificaton. Therefore [Sentinel-1 monthly mosaics](https://dataspace.copernicus.eu/news/2024-7-23-sentinel-1-monthly-mosaics-added-copernicus-data-space-ecosystem) should be used as input SAR images, which can be downloaded in the [Copernicus Browser](https://browser.dataspace.copernicus.eu). For classifying segments as forest VH backscatter, the VV/VH ratio and the Radar Vegetation Index is used. Due to local vegetation conditions and the SAR acquisition time the resulting forest mask can be incomplete. Check and may modify used thresholds!

## EXAMPLES

### Create Forest Mask

<div class="code">

    i.sentinel_1.forest.mask aoi=aoi_ireland sar_img_vv=vv_ireland sar_img_vh=vh_ireland forest_mask=forest_ireland

</div>

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/)

<!-- source: i.sentinel_1.forest.mask.md -->

## DESCRIPTION

*i.sentinel_1.forest.mask* creates a forest mask using a combination of
image segmentation and a rule-based classificaton. Therefore [Sentinel-1
monthly
mosaics](https://dataspace.copernicus.eu/news/2024-7-23-sentinel-1-monthly-mosaics-added-copernicus-data-space-ecosystem)
should be used as input SAR images, which can be downloaded in the
[Copernicus Browser](https://browser.dataspace.copernicus.eu). For
classifying segments as forest VH backscatter, the VV/VH ratio and the
Radar Vegetation Index is used. Due to local vegetation conditions and
the SAR acquisition time the resulting forest mask can be incomplete.
Check and may modify used thresholds!

## EXAMPLES

### Create Forest Mask

```sh
i.sentinel_1.forest.mask aoi=aoi_ireland sar_img_vv=vv_ireland sar_img_vh=vh_ireland forest_mask=forest_ireland
```

## AUTHORS

Johannes Halbauer, [mundialis GmbH & Co.
KG](https://www.mundialis.de/)

