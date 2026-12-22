# t.sentinel_1.watermasks

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/t.sentinel_1.water/t.sentinel_1.watermasks`
> **Language**: make, python. Entry point: `t.sentinel_1.watermasks.py`.
> **Status**: local source; not necessarily published online.

Calculates water masks from Sentinel-1 scenes and registers them in a space time dataset.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input | string | yes | yes |  | List of Sentinel-1 scenes to process |
| output | string | yes | no |  | Name of output STRDS |
| output_title | string | no | no |  | Title of output STRDS |
| output_desc | string | no | no |  | Description of output STRDS |
| hand_rast | string | yes | no |  | Raster containing Height Above Nearest Drainage (HAND) values |
| hand_max | string | no | no | 15.0 | Maximum HAND value (meters above drainage network) where water areas are assumed |

## Source map

- `t.sentinel_1.watermasks.py`: `cleanup@104`, `test_nprocs_memory@112`, `freeRAM@131`, `main@158`

## Documentation found in the project

<!-- source: t.sentinel_1.watermasks.html -->

## DESCRIPTION

*t.sentinel_1.watermasks* detects water areas in Sentinel-1 GRD scenes using [i.sentinel_1.watermasks](i.sentinel_1.watermasks.html) and registers the watermasks in a space time dataset.

## NOTES

## SEE ALSO

*[Overview of t.sentinel_1.water toolset](t.sentinel_1.water.html)*

*[i.sentinel_1.import](i.sentinel_1.import.html) (addon), [i.segment](https://grass.osgeo.org/grass-stable/manuals/i.segment.html)*

## AUTHOR

Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

<!-- source: t.sentinel_1.watermasks.md -->

## DESCRIPTION

*t.sentinel_1.watermasks* detects water areas in Sentinel-1 GRD scenes
using [i.sentinel_1.watermasks](i.sentinel_1.watermasks.md) and
registers the watermasks in a space time dataset.

## NOTES

## SEE ALSO

*[Overview of t.sentinel_1.water toolset](t.sentinel_1.water.md)*

*[i.sentinel_1.import](i.sentinel_1.import.md) (addon),
[i.segment](https://grass.osgeo.org/grass-stable/manuals/i.segment.html)*

## AUTHOR

Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

