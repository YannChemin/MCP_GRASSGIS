# r.roughness.vector

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.roughness.vector`
> **Language**: make, python. Entry point: `r.roughness.vector.py`.
> **Status**: local source; not necessarily published online.

Calculates surface roughness in a moving-window, as the orientation of vectors normal to surface planes.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| elevation |  | yes |  |  | Name of elevation raster map |
| slope | string | yes |  |  | Input slope map |
| aspect | string | yes |  |  | Input aspect map |
| window | integer | no |  | 3 | Moving-window size (uses r.neighbors) |
| strength | string | no |  |  | Output "vector strength" map |
| fisher | string | no |  |  | Output "Fisher's K parameter" map |
| compass | string | no |  |  | Input compass aspect map (optional) |
| colatitude | string | no |  |  | Input colatitude map (optional) |
| xcos | string | no |  |  | Input x directional cosine map (optional) |
| ycos | string | no |  |  | Input y directional cosine map (optional) |
| zcos | string | no |  |  | Input z directional cosine map (optional) |

## Source map

- `r.roughness.vector.py`: `cleanup@129`, `main@143`

## Documentation found in the project

<!-- source: r.roughness.vector.html -->

## DESCRIPTION

In this script surface roughness is taken as the dispersion of vectors normal to surface areas (pixels). Normal vectors are defined by slope and aspect.

This script will create several temporary maps, for the directional cosines in each direction (x,y,z), for the sum of these cosines and vector strength.

The options *compass*, *colatitude*, *xcos*, *ycosm* and *zcos* are created as temporary files each time the script is run. If the user wants to create several map (with different window sizes, for instance), it is recommended to create those maps with *r.mapcalc* and use them as input:

<div class="code">

      r.mapcalc compass = "if(aspect==0,0,if(aspect < 90, 90-aspect, 360+90-aspect))"
      r.mapcalc colatitude = "90 - slope"
      r.mapcalc xcos = "sin(colatitude)*cos(compass)"
      r.mapcalc ycos = "sin(colatitude)*sin(compass)"
      r.mapcalc zcos = "cos(colatitude)"
     

</div>

If the user does not specify the output maps names, they will be set to

<div class="code">

    INPUT_MAP_vector_strength_NxN

</div>

and

<div class="code">

      INPUT_MAP_fisher_K_NxN

</div>

where N is the window size.

## EXAMPLE

<div class="code">

      # calculate roughness factor by search window = 5
      r.roughness.vector elevation=DEM slope=slope aspect=aspect window=5

</div>

## SEE ALSO

*[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html), [r.slope.aspect](https://grass.osgeo.org/grass-stable/manuals/r.slope.aspect.html)*

## REFERENCES

Hobson, R.D., 1972. Surface roughness in topography: quantitative approach. In: Chorley, R.J. (ed). *Spatial analysis in geomorphology*. Methuer, London, p.225-245.  
  
McKean, J. & Roering, J., 2004. Objective landslide detection and surface morphology mapping using high-resolution airborne laser altimetry. *Geomorphology*, 57:331-351. <a href="https://doi.org/10.1016/S0169-555X(03)00164-8" target="_blank">https://doi.org/10.1016/S0169-555X(03)00164-8</a>.  
  
Grohmann, C.H., Smith, M.J. & Riccomini, C., 2011. Multiscale Analysis of Topographic Surface Roughness in the Midland Valley, Scotland. *Geoscience and Remote Sensing, IEEE Transactions on*, 49:1200-1213. <a href="https://doi.org/10.1109/TGRS.2010.2053546" target="_blank">https://doi.org/10.1109/TGRS.2010.2053546</a>

## AUTHORS

Carlos Henrique Grohmann - Institute of Energy and Environment, University of São Paulo, Brazil. (<a href="http://carlosgrohmann.com" target="_blank">http://carlosgrohmann.com</a>)  
Helmut Kudrnovsky

<!-- source: r.roughness.vector.md -->

## DESCRIPTION

In this script surface roughness is taken as the dispersion of vectors
normal to surface areas (pixels). Normal vectors are defined by slope
and aspect.

This script will create several temporary maps, for the directional
cosines in each direction (x,y,z), for the sum of these cosines and
vector strength.

The options *compass*, *colatitude*, *xcos*, *ycosm* and *zcos* are
created as temporary files each time the script is run. If the user
wants to create several map (with different window sizes, for instance),
it is recommended to create those maps with *r.mapcalc* and use them as
input:

```sh
  r.mapcalc compass = "if(aspect==0,0,if(aspect < 90, 90-aspect, 360+90-aspect))"
  r.mapcalc colatitude = "90 - slope"
  r.mapcalc xcos = "sin(colatitude)*cos(compass)"
  r.mapcalc ycos = "sin(colatitude)*sin(compass)"
  r.mapcalc zcos = "cos(colatitude)"
 
```

If the user does not specify the output maps names, they will be set to

```text
INPUT_MAP_vector_strength_NxN
```

and

```text
INPUT_MAP_fisher_K_NxN
```

where N is the window size.

## EXAMPLE

```sh
  # calculate roughness factor by search window = 5
  r.roughness.vector elevation=DEM slope=slope aspect=aspect window=5
```

## SEE ALSO

*[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html),
[r.slope.aspect](https://grass.osgeo.org/grass-stable/manuals/r.slope.aspect.html)*

## REFERENCES

Hobson, R.D., 1972. Surface roughness in topography: quantitative
approach. In: Chorley, R.J. (ed). *Spatial analysis in geomorphology*.
Methuer, London, p.225-245.  
  
McKean, J. & Roering, J., 2004. Objective landslide detection and
surface morphology mapping using high-resolution airborne laser
altimetry. *Geomorphology*, 57:331-351.
<https://doi.org/10.1016/S0169-555X(03)00164-8>.  
  
Grohmann, C.H., Smith, M.J. & Riccomini, C., 2011. Multiscale Analysis
of Topographic Surface Roughness in the Midland Valley, Scotland.
*Geoscience and Remote Sensing, IEEE Transactions on*, 49:1200-1213.
<https://doi.org/10.1109/TGRS.2010.2053546>

## AUTHORS

Carlos Henrique Grohmann - Institute of Energy and Environment,
University of São Paulo, Brazil. (<http://carlosgrohmann.com>)  
Helmut Kudrnovsky

