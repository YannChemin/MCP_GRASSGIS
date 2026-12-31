# p.visibility.los

> **Provenance**: r_Landing_Planet: nested folder (local repo (not necessarily online)) - `/home/yann/dev/r_Landing_Planet/p.visibility.los`
> **Language**: make, python. Entry point: `p.visibility.los.py`.
> **Status**: local source; not necessarily published online.

Horizon masking angle map and LOS to base/relay stations.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| dem |  | yes |  |  | Input DEM raster (metres) |
| body |  | no |  |  | Body descriptor JSON file (used for curvature correction) |
| directions | integer | no |  | 16 | Number of horizon directions (evenly spaced 0-360°) |
| sites | string | no |  |  | e.g. "0.0,-89.5;15.0,-81.0" for two sites. Leave empty to skip viewshed. |
| observer_elev | double | no |  | 2.0 | Observer (lander/rover) height above ground in metres |
| target_elev | double | no |  | 10.0 | Target (relay antenna) height above ground in metres |
| max_distance | double | no |  | 0 | Maximum LOS search distance in metres (0 = unlimited) |
| scan_res | double | no |  | 0 | Coarsen to e.g. 30 or 100 m to speed up r.horizon on large DEMs. |
| prefix | string | no |  | los | Output map name prefix |

## Source map

- `p.visibility.los.py`: `_cleanup@105`, `main@112`
- `testsuite/test_p_visibility_los.py`: `_is_planetary@22`

## Documentation found in the project

<!-- source: p.visibility.los.html -->

## DESCRIPTION

*p.visibility.los* computes the maximum terrain horizon elevation angle map and the line-of-sight (LOS) viewshed to one or more base/relay stations.

### Horizon map

*r.horizon* is called in step mode to compute terrain horizon elevation angles in `directions` evenly-spaced azimuth directions. The output `<prefix>_horizon_max` is the maximum horizon elevation across all directions — a proxy for how much of the sky is blocked from any given pixel. Low maximum horizon angles indicate good locations for solar panels and antennas.

### LOS viewshed

For each site specified in `sites=`, *r.viewshed* is run with the given observer and target heights. The binary LOS rasters (1 = visible, 0 = not visible) are combined into a multi-site LOS coverage map showing how many sites each pixel can see simultaneously.

## PARAMETERS

| Parameter     | Default    | Description                                                          |
|---------------|------------|----------------------------------------------------------------------|
| dem           | *required* | Input DEM raster (metres)                                            |
| body          | —          | Body descriptor JSON (for curvature correction in r.viewshed)        |
| directions    | 16         | Number of horizon directions (evenly spaced 0–360°)                  |
| sites         | —          | Base/relay site coordinates as lon,lat pairs separated by semicolons |
| observer_elev | 2.0        | Observer (lander/rover) height above ground (metres)                 |
| target_elev   | 10.0       | Target (relay antenna) height above ground (metres)                  |
| max_distance  | 0          | Maximum LOS search distance in metres (0 = unlimited)                |
| scan_res      | 0          | Working resolution for horizon computation in metres (0 = native)    |
| prefix        | los        | Output map name prefix                                               |

## OUTPUT MAPS

| Map                     | Description                                           |
|-------------------------|-------------------------------------------------------|
| `<prefix>_horizon_max`  | Maximum terrain horizon elevation angle (degrees)     |
| `<prefix>_los_site_N`   | Binary LOS to site N (1=visible)                      |
| `<prefix>_los_coverage` | Count of sites simultaneously visible from each pixel |

## EXAMPLES

### Horizon map only

<div class="code">

    p.visibility.los dem=lola_5m directions=32 prefix=los

</div>

### LOS to two relay stations

<div class="code">

    p.visibility.los dem=lola_5m \
                     sites="17.5,-81.44;5.95,-80.33" \
                     observer_elev=2.0 target_elev=10.0 prefix=los

</div>

## PERFORMANCE

Set `HORIZON_BACKEND=gpu` in the environment to swap the internal *r.horizon* call for [*p.horizon.gpu*](p.horizon.gpu.html) (OpenCL). Requires a conformal CRS (UTM, polar stereographic, Lambert Conformal Conic, Mercator and variants). See [*p.horizon.gpu*](p.horizon.gpu.html).

## SEE ALSO

*[p.visibility.earth](p.visibility.earth.html), [p.visibility.orbiter](p.visibility.orbiter.html), [r.horizon](r.horizon.html), [p.horizon.gpu](p.horizon.gpu.html), [r.viewshed](r.viewshed.html)*

## REFERENCES

- Turchinskaya, O.I. & Slyuta, E.N. (2024) Landing site choice for Luna-27 mission in the Moon South Polar Region. *Acta Astronautica* 222, 346–358. doi:[10.1016/j.actaastro.2024.06.011](https://doi.org/10.1016/j.actaastro.2024.06.011)

## AUTHOR

Yann Chemin

<!-- source: p.visibility.los.md -->

# p.visibility.los — Horizon masking angle map and LOS to base/relay stations

## DESCRIPTION

**p.visibility.los** computes the maximum terrain horizon elevation angle map
and the line-of-sight (LOS) viewshed to one or more base/relay stations.

### Horizon map

*r.horizon* is called in step mode for `directions` evenly-spaced azimuths.
The output `<prefix>_horizon_max` is the maximum horizon elevation across all
directions — a proxy for sky blockage. Low values indicate good locations for
solar panels and antennas.

### LOS viewshed

For each site in `sites=`, *r.viewshed* computes the binary visibility raster.
A multi-site coverage map counts how many sites are simultaneously visible
from each pixel.

## PARAMETERS

| Parameter | Default | Description |
|-----------|---------|-------------|
| `dem` | *required* | Input DEM raster (metres) |
| `body` | — | Body descriptor JSON (for curvature correction) |
| `directions` | 16 | Number of horizon directions (evenly spaced 0–360°) |
| `sites` | — | Base/relay sites as `lon,lat` pairs separated by semicolons |
| `observer_elev` | 2.0 | Observer (lander/rover) height above ground (metres) |
| `target_elev` | 10.0 | Target (relay antenna) height above ground (metres) |
| `max_distance` | 0 | Maximum LOS search distance in metres (0 = unlimited) |
| `scan_res` | 0 | Working resolution for horizon computation (0 = native DEM) |
| `prefix` | `los` | Output map name prefix |

## OUTPUT MAPS

| Map | Description |
|-----|-------------|
| `<prefix>_horizon_max` | Maximum terrain horizon elevation (degrees) |
| `<prefix>_los_site_N` | Binary LOS to site N (1=visible) |
| `<prefix>_los_coverage` | Count of sites simultaneously visible from each pixel |

## EXAMPLES

```bash
# Horizon map only
p.visibility.los dem=lola_5m directions=32 prefix=los

# LOS to two relay stations
p.visibility.los dem=lola_5m \
                 sites="17.5,-81.44;5.95,-80.33" \
                 observer_elev=2.0 target_elev=10.0 prefix=los
```

## SEE ALSO

*p.visibility.earth*, *p.visibility.orbiter*, *r.horizon*, *r.viewshed*

## REFERENCES

- Turchinskaya, O.I. & Slyuta, E.N. (2024) Landing site choice for Luna-27
  mission in the Moon South Polar Region. *Acta Astronautica* 222, 346–358.
  doi:10.1016/j.actaastro.2024.06.011

## AUTHOR

Yann Chemin

