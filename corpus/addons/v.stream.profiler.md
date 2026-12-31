# v.stream.profiler

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.stream.profiler`
> **Language**: make, python. Entry point: `v.stream.profiler.py`.
> **Status**: local source; not necessarily published online.

Build a linked stream network: each link knows its downstream link

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| cat |  | yes |  |  | Starting line segment category |
| streams |  | yes |  |  | Vector input of stream network created by r.stream.extract |
| outstream |  | no |  |  | Vector output stream |
| direction | string | no |  | downstream | Which directon to march: up or down |
| elevation |  | no |  |  | Topography (DEM) |
| accumulation |  | no |  |  | Flow accumulation raster |
| slope |  | no |  |  | Map of slope created by r.slope.area |
| units | string | no |  |  | Flow accumulation units |
| accum_mult | double | no |  | 1 | Multiplier to convert flow accumulation to your chosen unit |
| window |  | no |  |  | Averaging distance [map units] |
| plots | string | no | yes |  | Plots to generate |
| outfile_original | string | no |  |  | output file for data on original grid |
| outfile_smoothed | string | no |  |  | output file for data on smoothed grid |

## Source map

- `v.stream.profiler.py`: `moving_average@134`, `lazy_import_matplotlib@156`, `main@171`

## Documentation found in the project

<!-- source: v.stream.profiler.html -->

## DESCRIPTION

*v.stream.profiler* builds and exports plots and data sets of river long profiles, slope-accumulation (e.g., slope-area), and more for topographic analysis. It currently works only in a downstream-directed walk, for a single channel, from the chosen segment until the downstream-most point in the network. It takes in the adjacency structure supplied by [v.stream.network](v.stream.network).

## REFERENCES

None (yet)

## SEE ALSO

*[v.stream.network](v.stream.network.html)*

## AUTHOR

Andrew D. Wickert

<!-- source: v.stream.profiler.md -->

## DESCRIPTION

*v.stream.profiler* builds and exports plots and data sets of river long
profiles, slope-accumulation (e.g., slope-area), and more for
topographic analysis. It currently works only in a downstream-directed
walk, for a single channel, from the chosen segment until the
downstream-most point in the network. It takes in the adjacency
structure supplied by [v.stream.network](v.stream.network).

## REFERENCES

None (yet)

## SEE ALSO

*[v.stream.network](https://grass.osgeo.org/grass-stable/manuals/addons/v.stream.network.html)*

## AUTHOR

Andrew D. Wickert

