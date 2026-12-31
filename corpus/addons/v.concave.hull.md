# v.concave.hull

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.concave.hull`
> **Language**: make, python. Entry point: `v.concave.hull.py`.
> **Status**: local source; not necessarily published online.

Creates a concave hull around points.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| threshold | double | no |  | 7 | Lower values make the hull more concave |

## Source map

- `v.concave.hull.py`: `cleanup@44`, `sortfile@52`, `main@72`

## Documentation found in the project

<!-- source: v.concave.hull.html -->

## DESCRIPTION

*v.concave.hull* creates a concave hull around points. Contrary to a convex hull, a concave hull can describe the shape of a point cloud.

## EXAMPLES

### Creating a convex and a concave hull

Creating a convex and a concave hull around schools_wake in the North Carolina sample dataset:

<div class="code">

    v.hull in=schools_wake out=schools_wake_convex
    v.concave.hull in=schools_wake out=schools_wake_concave

</div>

Convex hull around schools:

<img src="v_concave_convex.png" data-border="1" alt="convex hull" />

Concave hull around schools:

<img src="v_concave_concave.png" data-border="1" alt="concave hull" />

### Creating Alpha shapes

Alpha shapes around points (left: threshold=8; right: threshold=0.5):

<img src="v_concave_alpha_8.png" data-border="1" alt="Alpha shape threshold=8" />   <img src="v_concave_alpha_0_5.png" data-border="1" alt="Alpha shape threshold=0.5" />

## SEE ALSO

*[v.hull](https://grass.osgeo.org/grass-stable/manuals/v.hull.html), [v.buffer,](https://grass.osgeo.org/grass-stable/manuals/v.buffer.html), [v.kernel](https://grass.osgeo.org/grass-stable/manuals/v.kernel.html)*

## AUTHOR

Markus Metz

<!-- source: v.concave.hull.md -->

## DESCRIPTION

*v.concave.hull* creates a concave hull around points. Contrary to a
convex hull, a concave hull can describe the shape of a point cloud.

## EXAMPLES

### Creating a convex and a concave hull

Creating a convex and a concave hull around schools\_wake in the North
Carolina sample dataset:

```sh
v.hull in=schools_wake out=schools_wake_convex
v.concave.hull in=schools_wake out=schools_wake_concave
```

Convex hull around schools:

![image-alt](v_concave_convex.png)

Concave hull around schools:

![image-alt](v_concave_concave.png)

### Creating Alpha shapes

Alpha shapes around points (left: threshold=8; right: threshold=0.5):

![image-alt](v_concave_alpha_8.png)  
![image-alt](v_concave_alpha_0_5.png)

## SEE ALSO

*[v.hull](https://grass.osgeo.org/grass-stable/manuals/v.hull.html),
[v.buffer,](https://grass.osgeo.org/grass-stable/manuals/v.buffer.html),
[v.kernel](https://grass.osgeo.org/grass-stable/manuals/v.kernel.html)*

## AUTHOR

Markus Metz

