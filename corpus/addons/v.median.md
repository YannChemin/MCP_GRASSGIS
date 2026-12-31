# v.median

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.median`
> **Language**: make, python. Entry point: `v.median.py`.
> **Status**: local source; not necessarily published online.

Return the barycenter of a cloud of point.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| name | string | yes |  |  | Name of vector map to pack up |
| output | string | no |  | - | Name for output file ('-' for standard output) |

## Source map

- `v.median.py`: `point_med@45`, `main@51`

## Documentation found in the project

<!-- source: v.median.html -->

## DESCRIPTION

*v.median* create the median point of a cloud of point.

## EXAMPLE

Return the median point to the standard output

<div class="code">

    v.median input=random_point

    12.588035|42.664944

</div>

Create a vector with the median point

<div class="code">

    v.median input=random_point output=median_random_point

</div>

## AUTHORS

Luca Delucchi, Fondazione E. Mach (Italy)

<!-- source: v.median.md -->

## DESCRIPTION

*v.median* create the median point of a cloud of point.

## EXAMPLE

Return the median point to the standard output

```sh
v.median input=random_point

12.588035|42.664944
```

Create a vector with the median point

```sh
v.median input=random_point output=median_random_point

```

## AUTHORS

Luca Delucchi, Fondazione E. Mach (Italy)

