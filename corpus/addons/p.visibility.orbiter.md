# p.visibility.orbiter

> **Provenance**: r_Landing_Planet: nested folder (local repo (not necessarily online)) - `/home/yann/dev/r_Landing_Planet/p.visibility.orbiter`
> **Language**: make, python. Entry point: `p.visibility.orbiter.py`.
> **Status**: local source; not necessarily published online.

Orbiter LOS contact fraction for a circular relay orbit.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| dem |  | yes |  |  | Input DEM raster (metres) |
| body |  | yes |  |  | Body descriptor JSON |
| altitude_km | double | no |  | 100 | Orbiter altitude in km |
| inclination | double | no |  | 90 | Orbital inclination in degrees (90 = polar) |
| norbits | integer | no |  | 14 | Number of complete orbits to simulate |
| steps_per_orbit | integer | no |  | 72 | Sample points per orbit (angular resolution of ground track) |
| min_elev_deg | double | no |  | 5.0 | Minimum orbiter elevation above local horizon for contact (degrees) |
| horizon_step | double | no |  | 10.0 | Angular step for pre-computed horizon maps (degrees) |
| prefix | string | no |  | orbiter | Output map name prefix |
| nprocs | integer | no |  | 1 | Number of OpenMP threads for r.horizon |
| memory | integer | no |  | 300 | r.horizon row-cache size in MB |

## Source map

- `p.visibility.orbiter.py`: `_cleanup@121`, `ground_track@128`, `main@176`
- `testsuite/test_p_visibility_orbiter.py`: `_is_planetary@22`

## Documentation found in the project

<!-- source: p.visibility.orbiter.html -->

## DESCRIPTION

*p.visibility.orbiter* computes the fraction of time each surface pixel has a line-of-sight contact with a relay orbiter on a circular Keplerian orbit, simulating `norbits` complete orbits.

### Algorithm

1.  A Keplerian ground track is simulated for a circular orbit at altitude `altitude_km` and inclination `inclination`. At each of `norbits × steps_per_orbit` sample points the sub-satellite geographic coordinates are computed analytically.
2.  The orbiter's elevation and azimuth at the region centre are computed from the sub-satellite position and the region's geographic coordinates using the same spherical-trigonometry formula as *p.visibility.earth*.
3.  For each sample the corresponding pre-computed terrain horizon angle is interpolated linearly from *r.horizon* output maps.
4.  A pixel records contact if orbiter elevation \> horizon elevation + `min_elev_deg` and the orbiter is above the local horizon.
5.  Contact fraction = total contact samples / total samples.

### Keplerian orbit geometry

For a circular orbit at altitude h above a spherical body of radius R, the orbital period is:

<div class="code">

    T = 2π × sqrt((R + h)³ / (G × M))

</div>

The sub-satellite latitude φ<sub>s</sub> and longitude λ<sub>s</sub> are computed from the orbital inclination, RAAN, and elapsed time, projected onto the body's rotating reference frame.

## PARAMETERS

| Parameter       | Default    | Description                                             |
|-----------------|------------|---------------------------------------------------------|
| dem             | *required* | Input DEM raster (metres)                               |
| body            | *required* | Body descriptor JSON (provides G×M, radius)             |
| altitude_km     | 100        | Orbiter altitude in km                                  |
| inclination     | 90         | Orbital inclination in degrees (90 = polar)             |
| norbits         | 14         | Number of complete orbits to simulate                   |
| steps_per_orbit | 72         | Sample points per orbit                                 |
| min_elev_deg    | 5.0        | Minimum orbiter elevation above local horizon (degrees) |
| horizon_step    | 10.0       | Angular step for pre-computed horizon maps (degrees)    |
| prefix          | orbiter    | Output map name prefix                                  |

## OUTPUT MAPS

| Map                         | Description                                               |
|-----------------------------|-----------------------------------------------------------|
| `<prefix>_contact_fraction` | Orbiter contact fraction \[0=never, 1=always in contact\] |

## EXAMPLES

### Luna-26 relay orbit (60–80 km altitude, polar)

<div class="code">

    p.visibility.orbiter dem=lola_5m body=bodies/moon.json \
                         altitude_km=70 inclination=90 norbits=28 \
                         prefix=luna26_contact

</div>

## PERFORMANCE

The 16-azimuth horizon precompute dominates wall-clock on dense polar DEMs. Set `HORIZON_BACKEND=gpu` in the environment to swap the internal *r.horizon* call for [*p.horizon.gpu*](p.horizon.gpu.html) (OpenCL); on a Quadro P1000 this drops the 3000×3000 @5 m precompute from ~50 min to seconds. The GPU backend requires a conformal CRS (UTM, polar stereographic, Lambert Conformal Conic, Mercator and variants) and produces geometrically correct horizons (numerically distinct from *r.horizon* on polar DEMs).

<div class="code">

    HORIZON_BACKEND=gpu grass ~/grassdata/Moon_SouthPole_5m/mapset --exec \
        p.visibility.orbiter dem=lola_5m body=bodies/moon.json \
            altitude_km=70 inclination=90 norbits=28 prefix=luna26_contact

</div>

## SEE ALSO

*[p.visibility.earth](p.visibility.earth.html), [p.visibility.los](p.visibility.los.html), [r.horizon](r.horizon.html), [p.horizon.gpu](p.horizon.gpu.html)*

## REFERENCES

- Turchinskaya, O.I. & Slyuta, E.N. (2024) Landing site choice for Luna-27 mission in the Moon South Polar Region. *Acta Astronautica* 222, 346–358 (Luna-26 relay orbit context). doi:[10.1016/j.actaastro.2024.06.011](https://doi.org/10.1016/j.actaastro.2024.06.011)
- Bate, R.R., Mueller, D.D. & White, J.E. (1971) *Fundamentals of Astrodynamics*. Dover Publications. \[Keplerian orbit equations\]

## AUTHOR

Yann Chemin

<!-- source: p.visibility.orbiter.md -->

# p.visibility.orbiter — Orbiter LOS contact fraction for a circular relay orbit

## DESCRIPTION

**p.visibility.orbiter** computes the fraction of time each surface pixel has
line-of-sight contact with a relay orbiter on a circular Keplerian orbit.

### Algorithm

1. A Keplerian ground track is simulated for `norbits` complete orbits.
   At each of `norbits × steps_per_orbit` sample points the sub-satellite
   geographic coordinates are computed analytically.
2. The orbiter's elevation and azimuth at the region centre are computed from
   the sub-satellite position using spherical trigonometry.
3. The terrain horizon angle at that azimuth is linearly interpolated from
   pre-computed *r.horizon* maps.
4. A pixel records contact if orbiter elevation > horizon elevation +
   `min_elev_deg`.
5. Contact fraction = contact samples / total samples.

### Keplerian orbit period

For a circular orbit at altitude *h* above a body of radius *R*:

```
T = 2π × sqrt((R + h)³ / (G × M))
```

## PARAMETERS

| Parameter | Default | Description |
|-----------|---------|-------------|
| `dem` | *required* | Input DEM raster (metres) |
| `body` | *required* | Body descriptor JSON (provides G×M, radius) |
| `altitude_km` | 100 | Orbiter altitude in km |
| `inclination` | 90 | Orbital inclination in degrees (90 = polar) |
| `norbits` | 14 | Number of complete orbits to simulate |
| `steps_per_orbit` | 72 | Sample points per orbit |
| `min_elev_deg` | 5.0 | Minimum orbiter elevation above local horizon (degrees) |
| `horizon_step` | 10.0 | Angular step for pre-computed horizon maps (degrees) |
| `prefix` | `orbiter` | Output map name prefix |

## OUTPUT MAPS

| Map | Description |
|-----|-------------|
| `<prefix>_contact_fraction` | Orbiter contact fraction [0–1] |

## EXAMPLES

```bash
# Luna-26 relay orbit (60–80 km altitude, polar)
p.visibility.orbiter dem=lola_5m body=bodies/moon.json \
                     altitude_km=70 inclination=90 norbits=28 \
                     prefix=luna26_contact
```

## SEE ALSO

*p.visibility.earth*, *p.visibility.los*, *r.horizon*

## REFERENCES

- Turchinskaya, O.I. & Slyuta, E.N. (2024) Landing site choice for Luna-27
  mission in the Moon South Polar Region. *Acta Astronautica* 222, 346–358.
  doi:10.1016/j.actaastro.2024.06.011
- Bate, R.R., Mueller, D.D. & White, J.E. (1971) *Fundamentals of
  Astrodynamics*. Dover Publications. [Keplerian orbit equations]

## AUTHOR

Yann Chemin

