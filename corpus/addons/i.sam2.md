# i.sam2

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/imagery/i.sam2`
> **Language**: make, python. Entry point: `i.sam2.py`.
> **Status**: local source; not necessarily published online.

Integrates SAMGeo model with text prompt for segmentation in GRASS GIS.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| group |  | yes |  |  | Name of input imagery group |
| output |  | yes |  |  | Name of output segmented raster map |
| checkpoint_dir |  | no |  |  | Path to the SAMGeo model checkpoint directory (optional if using default model) |
| text_prompt | string | no |  |  | Text prompt to guide segmentation |
| text_threshold | double | no | no | 0.24 | Text threshold for text segmentation |
| box_threshold | double | no | no | 0.24 | Box threshold for text segmentation |

## Source map

- `i.sam2.py`: `get_device@74`, `read_raster_group@91`, `normalize_rgb_array@107`, `run_langsam_segmentation@137`, `run_samgeo_segmentation@169`, `write_raster@190`, `main@223`

## Documentation found in the project

<!-- source: i.sam2.html -->

## DESCRIPTION

*i.sam2* allows users to segment orthoimagery based on text prompts using [SamGeo](https://samgeo.gishub.org/).

## REQUIREMENTS

- [Pillow\>=10.2.0](https://pillow.readthedocs.io/en/stable/)
- [numpy\>=1.26.1](https://numpy.org/)
- [torch\>=2.5.1](https://pytorch.org/)
- [segment-geospatial\>=0.12.3](https://samgeo.gishub.org/)

<div class="code">

            pip install pillow numpy torch segment-geospatial
        

</div>

## EXAMPLES

Segment orthoimagery using SamGeo2:

<div class="code">

        i.sam2 group=rgb_255 output=tree_mask text_prompt="trees"
        

</div>

<img src="i_sam2_trees.jpg" height="600" alt="i.sam2 example" />

## NOTES

The first time use will be longer as the model needs to be downloaded. Subsequent runs will be faster. Additionally, CUDA is required for GPU acceleration. If you do not have a GPU, you can use the CPU by setting the environment variable \`CUDA_VISIBLE_DEVICES\` to \`-1\`.

## REFERENCES

- Wu, Q., & Osco, L. (2023). samgeo: A Python package for segmenting geospatial data with the Segment Anything Model (SAM). Journal of Open Source Software, 8(89), 5663. <https://doi.org/10.21105/joss.05663>
- Osco, L. P., Wu, Q., de Lemos, E. L., Gonçalves, W. N., Ramos, A. P. M., Li, J., & Junior, J. M. (2023). The Segment Anything Model (SAM) for remote sensing applications: From zero to one shot. International Journal of Applied Earth Observation and Geoinformation, 124, 103540. <https://doi.org/10.1016/j.jag.2023.103540>

## SEE ALSO

*[i.segment.gsoc](i.segment.gsoc.html) for region growing and merging segmentation, [i.segment.hierarchical](i.segment.hierarchical) performs a hierarchical segmentation, [i.superpixels.slic](i.superpixels.slic) for superpixel segmentation.*

## AUTHOR

Corey T. White (NCSU GeoForAll Lab & OpenPlains Inc.)

<!-- source: i.sam2.md -->

## DESCRIPTION

*i.sam2* allows users to segment orthoimagery based on text prompts
using [SamGeo](https://samgeo.gishub.org/).

## REQUIREMENTS

- [Pillow\>=10.2.0](https://pillow.readthedocs.io/en/stable/)
- [numpy\>=1.26.1](https://numpy.org/)
- [torch\>=2.5.1](https://pytorch.org/)
- [segment-geospatial\>=0.12.3](https://samgeo.gishub.org/)

```sh
pip install pillow numpy torch segment-geospatial
```

## EXAMPLES

Segment orthoimagery using SamGeo2:

```sh
i.sam2 group=rgb_255 output=tree_mask text_prompt="trees"
```

![i.sam2: trees detected in an aerial image with samgeo](i_sam2_trees.jpg)

## NOTES

The first time use will be longer as the model needs to be downloaded.
Subsequent runs will be faster. Additionally, CUDA is required for GPU
acceleration. If you do not have a GPU, you can use the CPU by setting
the environment variable \`CUDA\_VISIBLE\_DEVICES\` to \`-1\`.

## REFERENCES

- Wu, Q., & Osco, L. (2023). samgeo: A Python package for segmenting
    geospatial data with the Segment Anything Model (SAM). Journal of
    Open Source Software, 8(89), 5663.
    <https://doi.org/10.21105/joss.05663>
- Osco, L. P., Wu, Q., de Lemos, E. L., Gonçalves, W. N., Ramos, A. P.
    M., Li, J., & Junior, J. M. (2023). The Segment Anything Model (SAM)
    for remote sensing applications: From zero to one shot.
    International Journal of Applied Earth Observation and
    Geoinformation, 124, 103540.
    <https://doi.org/10.1016/j.jag.2023.103540>

## SEE ALSO

*[i.segment.gsoc](i.segment.gsoc.md) for region growing and merging
segmentation, [i.segment.hierarchical](i.segment.hierarchical) performs
a hierarchical segmentation, [i.superpixels.slic](i.superpixels.slic)
for superpixel segmentation.*

## AUTHOR

Corey T. White (NCSU GeoForAll Lab & OpenPlains Inc.)

