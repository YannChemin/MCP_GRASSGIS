# v.explode

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.explode`
> **Language**: make, python. Entry point: `v.explode.py`.
> **Status**: local source; not necessarily published online.

"Explode" polylines, splitting them to separate lines (uses v.split + v.category)

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| name | string | yes | no |  | Name of input vector map |
| name | string | no | no |  | Name of output vector map |

## Source map

- `v.explode.py`: `cleanup@66`, `main@78`

## Documentation found in the project

<!-- source: v.explode.html -->

## DESCRIPTION

*v.explode* "explode" polylines, splitting them to separate lines.

## NOTES

Module is a simple wrapper to *v.split* + *v.category*.

## EXAMPLES

<div class="code">

    v.explode input=polylines output=lines

</div>

## SEE ALSO

*[v.split](https://grass.osgeo.org/grass-stable/manuals/v.split.html), [v.category](https://grass.osgeo.org/grass-stable/manuals/v.category.html)*

## AUTHOR

Alexander Muriy (IEG RAS, Moscow)

<!-- source: v.explode.md -->

## DESCRIPTION

*v.explode* "explode" polylines, splitting them to separate lines.

## NOTES

Module is a simple wrapper to *v.split* + *v.category*.

## EXAMPLES

```sh
v.explode input=polylines output=lines
```

## SEE ALSO

*[v.split](https://grass.osgeo.org/grass-stable/manuals/v.split.html),
[v.category](https://grass.osgeo.org/grass-stable/manuals/v.category.html)*

## AUTHOR

Alexander Muriy (IEG RAS, Moscow)

