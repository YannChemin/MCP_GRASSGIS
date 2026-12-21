# r.out.rgb

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/raster/r.out.rgb`
> **Language**: make, python. Entry point: `r.out.rgb.py`.
> **Status**: local source; also in grass-addons (online).

Exports a RGB raster scene as multilayer GeoTiff and returns a SLD for the RGB composite.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| red |  |  |  |  | Raster map |
| green |  |  |  |  | Raster map |
| blue |  |  |  |  | Raster map |
| output |  |  |  |  | RGB output GeoTiff file |

## Source map

- `r.out.rgb.py`: `cleanup@60`, `main@68`

## Documentation found in the project

<!-- source: r.out.rgb.html -->

## DESCRIPTION

*r.out.rgb* is a GRASS GIS addon python script to export a RGB raster as GeoTiff and to return a SLD for the RGB composite.

## EXAMPLE

<div class="code">

    r.out.rgb red=red green=green blue=blue output=rgb_output.tif 

</div>

## SEE ALSO

*[r.out.gdal](r.out.gdal.html)*

## AUTHOR

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

<!-- source: r.out.rgb.md -->

## DESCRIPTION

*r.out.rgb* is a GRASS GIS addon python script to export a RGB raster as
GeoTiff and to return a SLD for the RGB composite.

## EXAMPLE

```sh
r.out.rgb red=red green=green blue=blue output=rgb_output.tif 
```

## SEE ALSO

*[r.out.gdal](r.out.gdal.md)*

## AUTHOR

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

