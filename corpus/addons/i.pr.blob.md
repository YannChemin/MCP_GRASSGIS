# i.pr.blob

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/imagery/i.pr/i.pr.blob`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Module to search for blobs. 

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input_map |  |  |  |  | Input raster map for searching for blobs. |
| min_pixels |  |  |  |  | minimum number of pixels defining a blob |
| max_pixels |  |  |  |  | maximum number of pixels defining a blob |
| min_value |  |  |  |  | minimum value of the map for defining a blob |
| max_value |  |  |  |  | maximum value of the map for defining a blob\n\n\tThe output is a  |

## Source map

- `main.c`: `main@27`

