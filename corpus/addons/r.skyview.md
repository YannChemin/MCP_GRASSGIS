# r.skyview

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.skyview`
> **Language**: make, python. Entry point: `r.skyview.py`.
> **Status**: local source; not necessarily published online.

Computes skyview factor visualization technique.

## Interface (from parser directives / C definitions)

Flags:

- `-o` Openness considers zenith angles > 90 degrees
- `-n` Ignored for input and color_input

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| ndir | integer | yes |  | 16 | Number of directions (8 to 32 recommended) |
| maxdistance | double | no |  |  | The maximum distance to consider when finding the horizon height |
| color_source | string | no | no | input | Input and color_input are taken from input and color_input options respectively. The rest is computed using r.slope.aspect |
| color_input |  | no |  |  | Custom raster map to be used for colorization |
| color_table | string | no | no |  | If empty, the color table of the created raster is used (not used at all for input and color_input) |
| colorized_output |  | no |  |  | Colorized sky-view factor |
| basename | string |  | no |  | Set the basename for the intermediate maps |

## Source map

- `r.skyview.py`: `cleanup@111`, `main@119`, `_get_horizon_maps@250`, `check_map_name@254`

## Documentation found in the project

<!-- source: r.skyview.html -->

## DESCRIPTION

Module *r.skyview* computes skyview factor, a relief visualization technique (Zaksek et al. 2011). The value of each cell is given by the portion of visible sky (from that cell) limited by the surrounding relief. The values range from 0 to 1. The lighter the value is, the more open the terrain is.

When flag **-o** is set, r.skyview computes openness instead of skyview factor. Openness (based on positive openness by Yokoyama et al. 2002) takes into account zenith angles greater than 90 degrees, while skyview limits zenith angles to 90 degrees (celestial hemisphere). This makes difference for example for visualization of horizontal planes and slopes. Openness values range from 0 to 2.

## NOTES

Module *[r.horizon](https://grass.osgeo.org/grass-stable/manuals/r.horizon.html)* is used to compute elevation angles.

## EXAMPLES

We compute the skyview factor map of the North Carolina sample dataset `elevation` map:

<div class="code">

    g.region raster=elevation
    r.skyview input=elevation output=elevation_skyview ndir=8

</div>

![Skyview factor example](elevation.jpg)

## SEE ALSO

*[r.horizon](https://grass.osgeo.org/grass-stable/manuals/r.horizon.html), [r.relief](https://grass.osgeo.org/grass-stable/manuals/r.relief.html), [r.shaded.pca](r.shaded.pca.html), [r.local.relief](r.local.relief.html)*

## REFERENCES

- Zaksek K, Ostir K, Kokalj Z. *Sky-View Factor as a Relief Visualization Technique.* Remote Sensing. 2011; 3(2):398-415.
- Yokoyama R, Shirasawa M, Pike J R. *Visualizing topography by Openness: A new application of image processing to digital elevation models.* Photogrammetric engineering and remote sensing 68.3 (2002): 257-266.

## AUTHOR

Anna Petrasova, [NCSU GeoForAll](https://geospatial.ncsu.edu/geoforall/)

<!-- source: r.skyview.md -->

## DESCRIPTION

Module *r.skyview* computes skyview factor, a relief visualization
technique (Zaksek et al. 2011). The value of each cell is given by the
portion of visible sky (from that cell) limited by the surrounding
relief. The values range from 0 to 1. The lighter the value is, the more
open the terrain is.

When flag **-o** is set, r.skyview computes openness instead of skyview
factor. Openness (based on positive openness by Yokoyama et al. 2002)
takes into account zenith angles greater than 90 degrees, while skyview
limits zenith angles to 90 degrees (celestial hemisphere). This makes
difference for example for visualization of horizontal planes and
slopes. Openness values range from 0 to 2.

## NOTES

Module
*[r.horizon](https://grass.osgeo.org/grass-stable/manuals/r.horizon.html)*
is used to compute elevation angles.

## EXAMPLES

We compute the skyview factor map of the North Carolina sample dataset
`elevation` map:

```sh
g.region raster=elevation
r.skyview input=elevation output=elevation_skyview ndir=8
```

![image-alt](elevation.jpg)

## SEE ALSO

*[r.horizon](https://grass.osgeo.org/grass-stable/manuals/r.horizon.html),
[r.relief](https://grass.osgeo.org/grass-stable/manuals/r.relief.html),
[r.shaded.pca](r.shaded.pca.md), [r.local.relief](r.local.relief.md)*

## REFERENCES

- Zaksek K, Ostir K, Kokalj Z. *Sky-View Factor as a Relief
    Visualization Technique.* Remote Sensing. 2011; 3(2):398-415.
- Yokoyama R, Shirasawa M, Pike J R. *Visualizing topography by
    Openness: A new application of image processing to digital elevation
    models.* Photogrammetric engineering and remote sensing 68.3 (2002):
    257-266.

## AUTHOR

Anna Petrasova, [NCSU GeoForAll](https://geospatial.ncsu.edu/geoforall/)

