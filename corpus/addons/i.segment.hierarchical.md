# i.segment.hierarchical

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/imagery/i.segment.hierarchical`
> **Language**: make, python. Entry point: `i.segment.hierarchical.py`.
> **Status**: local source; not necessarily published online.

Hierarchical segmentation

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| group |  | yes |  |  | Name of input imagery group |
| thresholds | double | yes | yes | 0.02,0.05 | Segment thresholds |
| output |  | yes |  |  | Name of output segment raster map |
| outputs_prefix | string | no |  | seg__%.2f | Name for output raster maps from segment |
| method | string | no |  | region_growing | Segmentation method |
| similarity | string | no |  | euclidean | Similarity calculation method |
| minsizes | integer | no | yes |  | Minimum number of cells in a segment |
| memory | integer | no |  | 300 | Memory in MB |
| iterations | integer | no |  | 20 | Maximum number of iterations |
| seeds |  | no |  |  | Name for input raster map with starting seeds |
| bounds |  | no |  |  | Name of input bounding/constraining raster map |
| width | integer | no |  |  | Tile width in pixels |
| height | integer | no |  |  | Tile height in pixels |
| overlap | integer | no |  | 0 | Tile overlap in pixels |
| processes | integer | no |  |  | Number of concurrent processes |
| move | string | no |  |  | Path where move and copy the mapset |

## Source map

- `i.segment.hierarchical.py`: `segment@221`
- `isegpatch.py`: `rpatch_row@19`, `rpatch_map@34`

## Documentation found in the project

<!-- source: i.segment.hierarchical.html -->

## DESCRIPTION

*i.segment.hierarchical* performs a hierarchical segmentation on a image (group). The module uses *i.segment*.

## EXAMPLE

TODO

## SEE ALSO

*[i.segment](https://grass.osgeo.org/grass-stable/manuals/i.segment.html)*

## AUTHOR

Pietro Zambelli (University of Trento)

<!-- source: i.segment.hierarchical.md -->

## DESCRIPTION

*i.segment.hierarchical* performs a hierarchical segmentation on a image
(group). The module uses *i.segment*.

## EXAMPLE

TODO

## SEE ALSO

*[i.segment](https://grass.osgeo.org/grass-stable/manuals/i.segment.html)*

## AUTHOR

Pietro Zambelli (University of Trento)

