# r.gradient

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.gradient`
> **Language**: make, python. Entry point: `r.gradient.py`.
> **Status**: local source; not necessarily published online.

Create a gradient map

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| direction | string | yes |  |  | The direction of gradient |
| range | integer | yes | yes |  | Minimum and maximum values of gradient |
| percentile | double | no |  |  | Percentile to calculate (only for oblique gradient) |

## Source map

- `r.gradient.py`: `calculateOblique@59`, `createRast@86`, `checkPercentile@104`, `main@112`

## Documentation found in the project

<!-- source: r.gradient.html -->

## DESCRIPTION

*r.gradient* create a gradient map. It is able to create horizontal, vertical and oblique gradient.

## EXAMPLES

To calculate vertical gradient from North to South

<div class="code">

      r.gradient output=gradient_ns range=0,50 direction=N-S
      

</div>

To calculate horizontal gradient from East to West

<div class="code">

      r.gradient output=gradient_ea range=10,20 direction=E-W
      

</div>

To calculate oblique gradient from North-East to South-West you have to set also the *percentile* option to set the slope of the gradient.

<div class="code">

      r.gradient output=gradient_oblique range=10,20 direction=NE-SW
      

</div>

## AUTHORS

Luca Delucchi, Fondazione E. Mach (Italy)

Thanks to Johannes Radinger for the code of horizontal and vertical gradient

<!-- source: r.gradient.md -->

## DESCRIPTION

*r.gradient* create a gradient map. It is able to create horizontal,
vertical and oblique gradient.

## EXAMPLES

To calculate vertical gradient from North to South

```sh
  r.gradient output=gradient_ns range=0,50 direction=N-S
  
```

To calculate horizontal gradient from East to West

```sh
  r.gradient output=gradient_ea range=10,20 direction=E-W
  
```

To calculate oblique gradient from North-East to South-West you have to
set also the *percentile* option to set the slope of the gradient.

```sh
  r.gradient output=gradient_oblique range=10,20 direction=NE-SW
  
```

## AUTHORS

Luca Delucchi, Fondazione E. Mach (Italy)

Thanks to Johannes Radinger for the code of horizontal and vertical
gradient

