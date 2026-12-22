# p.change

> **Provenance**: Planetary: nested folder (local repo (not necessarily online)) - `/home/yann/dev/Planetary/planetary/p.change`
> **Language**: make, python. Entry point: `p.change.py`.
> **Status**: local source; not necessarily published online.

Per-pixel temporal change between two rasters (difference, ratio, NDVI-style, log-ratio).

## Interface (from parser directives / C definitions)

Flags:

- `-m` Output a binary change mask (1 = significant change, 0 = no change) instead of the metric value
- `-s` Subtract the spatial mean of the change image before thresholding (removes scene-wide bias; useful when comparing images with slight calibration offsets)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input_a |  | yes |  |  | Raster at time T1 (before event) |
| input_b |  | yes |  |  | Raster at time T2 (after event) |
| output |  | yes |  |  | Output change raster |
| mode | string | no |  | difference | Change metric |
| threshold | double | no |  |  | Absolute significance threshold — pixels where /change/ < threshold are set to NULL |
| rel_threshold | double | no |  |  | Relative significance threshold — pixels where /change / a/ < rel_threshold are set to NULL (ratio of the change to the reference value) |

## Source map

- `p.change.py`: `main@85`

