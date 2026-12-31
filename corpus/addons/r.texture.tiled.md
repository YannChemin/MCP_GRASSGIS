# r.texture.tiled

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.texture.tiled`
> **Language**: make, python. Entry point: `r.texture.tiled.py`.
> **Status**: local source; not necessarily published online.

Runs r.texture in parallel over tiles

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| method | string | yes | no |  | Texture method to apply |
| size | integer | yes |  | 3 | The size of moving window (odd and >= 3) |
| distance | integer | yes |  | 1 | The distance must be smaller than the size of the moving window |
| tile_width | integer | yes |  | 1000 | Width of tiles |
| tile_height | integer | yes |  | 1000 | Height of tiles |
| processes | integer | yes |  | 1 | Number of parallel processes |
| mapset_prefix | string | no |  |  | Mapset prefix |

## Source map

- `r.texture.tiled.py`: `main@136`

## Documentation found in the project

<!-- source: r.texture.tiled.html -->

## DESCRIPTION

*r.texture.tiled* cuts a raster input map into tiles and runs [r.texture](https://grass.osgeo.org/grass-stable/manuals/r.texture.html) over these tiles before patching the result together into a single output raster map.

The overlap between tiles is calculated internally in order to correspond to the window **size** in order to avoid any border effects.

Tiles can be defined with the **tile_width**, **tile_height** and **overlap** parameters. If **processes** is higher than one, these tiles will be processed in parallel.

The **mapset_prefix** parameter allows to make sure that the temporary mapsets created during the tiled processing have unique names. This is useful if the user runs *r.texture.tiled* several times in parallel (e.g. in an HPC environment).

## NOTES

The parameters for texture calculation are identical to those of [r.texture](https://grass.osgeo.org/grass-stable/manuals/r.texture.html). Currently, this module only allows calculating one texture feature at a time. The **n** flag allowing null cells is automatically set in order to avoid issues at the border of the current computational region / of the input map.

## EXAMPLE

Run r.texture over tiles with size 1000x1000 using 4 parallel processes:

<div class="code">

    g.region rast=ortho_2001_t792_1m
    r.texture.tiled ortho_2001_t792_1m output=ortho_texture method=idm \
       tile_width=1000 tile_height=1000 processes=4

</div>

## SEE ALSO

[r.texture](https://grass.osgeo.org/grass-stable/manuals/r.texture.html)

## AUTHOR

Moritz Lennert

<!-- source: r.texture.tiled.md -->

## DESCRIPTION

*r.texture.tiled* cuts a raster input map into tiles and runs
[r.texture](https://grass.osgeo.org/grass-stable/manuals/r.texture.html)
over these tiles before patching the result together into a single
output raster map.

The overlap between tiles is calculated internally in order to
correspond to the window **size** in order to avoid any border effects.

Tiles can be defined with the **tile\_width**, **tile\_height** and
**overlap** parameters. If **processes** is higher than one, these tiles
will be processed in parallel.

The **mapset\_prefix** parameter allows to make sure that the temporary
mapsets created during the tiled processing have unique names. This is
useful if the user runs *r.texture.tiled* several times in parallel
(e.g. in an HPC environment).

## NOTES

The parameters for texture calculation are identical to those of
[r.texture](https://grass.osgeo.org/grass-stable/manuals/r.texture.html).
Currently, this module only allows calculating one texture feature at a
time. The **n** flag allowing null cells is automatically set in order
to avoid issues at the border of the current computational region / of
the input map.

## EXAMPLE

Run r.texture over tiles with size 1000x1000 using 4 parallel processes:

```sh
g.region rast=ortho_2001_t792_1m
r.texture.tiled ortho_2001_t792_1m output=ortho_texture method=idm \
   tile_width=1000 tile_height=1000 processes=4
```

## SEE ALSO

[r.texture](https://grass.osgeo.org/grass-stable/manuals/r.texture.html)

## AUTHOR

Moritz Lennert

