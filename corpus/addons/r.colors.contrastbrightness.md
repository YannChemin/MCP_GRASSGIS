# r.colors.contrastbrightness

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.colors.contrastbrightness`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Raster map to change the contrast of.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| minimum |  |  |  |  | Minimum input/output data value |
| maximum |  |  |  |  | Maximum input/output data value |
| contrast |  |  |  | 1.0 | Contrast (gain, 8bit=>[1.0-3.0]  |
| brightness |  |  |  | 0.0 | Brightness (bias, 8bit=>[0.0-100.0]) |

## Source map

- `main.c`: `main@20`

## Documentation found in the project

<!-- source: r.colors.contrastbrightness.html -->

## DESCRIPTION

The *r.colors.contrastbrightness* module generates a contrasted version of the input raster map. The contrast is the gain of the affine transform, use values of 1.0-3.0 in case of an 8 bit image. The brightness is the bias of the affine transform, use values of 0.0-100.0 in case of an 8 bit image.

## EXAMPLES

Contrast enhancement of an 8-bit raster band This does nothing to the image:

<div class="code">

    r.colors.contrastbrightness min=0.0 max=255.0 contrast=1.0 brightness=0.0 input=myinraster output=myoutraster

</div>

This does change the contrast of the image:

<div class="code">

    r.colors.contrastbrightness min=0.0 max=255.0 contrast=3.0 brightness=0.0 input=myinraster output=myoutraster

</div>

This does change the brightness of the image:

<div class="code">

    r.colors.contrastbrightness min=0.0 max=255.0 contrast=1.0 brightness=100.0 input=myinraster output=myoutraster

</div>

## SEE ALSO

*[r.colors](https://grass.osgeo.org/grass-stable/manuals/r.colors.html), [v.colors](https://grass.osgeo.org/grass-stable/manuals/v.colors.html), [r3.colors](https://grass.osgeo.org/grass-stable/manuals/r3.colors.html), [r.cpt2grass](r.cpt2grass.html), [r.colors.matplotlib](r.colors.matplotlib.html)*

## AUTHOR

Yann Chemin, [JRC, Ispra, Italy](http://jrc.it/)

<!-- source: r.colors.contrastbrightness.md -->

## DESCRIPTION

The *r.colors.contrastbrightness* module generates a contrasted version
of the input raster map. The contrast is the gain of the affine
transform, use values of 1.0-3.0 in case of an 8 bit image. The
brightness is the bias of the affine transform, use values of 0.0-100.0
in case of an 8 bit image.

## EXAMPLES

Contrast enhancement of an 8-bit raster band This does nothing to the
image:

```sh
r.colors.contrastbrightness min=0.0 max=255.0 contrast=1.0 brightness=0.0 input=myinraster output=myoutraster
```

This does change the contrast of the image:

```sh
r.colors.contrastbrightness min=0.0 max=255.0 contrast=3.0 brightness=0.0 input=myinraster output=myoutraster
```

This does change the brightness of the image:

```sh
r.colors.contrastbrightness min=0.0 max=255.0 contrast=1.0 brightness=100.0 input=myinraster output=myoutraster
```

## SEE ALSO

*[r.colors](https://grass.osgeo.org/grass-stable/manuals/r.colors.html),
[v.colors](https://grass.osgeo.org/grass-stable/manuals/v.colors.html),
[r3.colors](https://grass.osgeo.org/grass-stable/manuals/r3.colors.html),
[r.cpt2grass](r.cpt2grass.md),
[r.colors.matplotlib](r.colors.matplotlib.md)*

## AUTHOR

Yann Chemin, [JRC, Ispra, Italy](http://jrc.it/)

