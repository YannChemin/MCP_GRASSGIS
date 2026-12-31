# p.visibility.earth

> **Provenance**: r_Landing_Planet: nested folder (local repo (not necessarily online)) - `/home/yann/dev/r_Landing_Planet/p.visibility.earth`
> **Language**: make, python. Entry point: `p.visibility.earth.py`.
> **Status**: local source; not necessarily published online.

Earth/relay visibility fraction over a full planetary cycle.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| dem |  | yes |  |  | Input DEM raster (metres) |
| body |  | yes |  |  | Body descriptor JSON file |
| nsteps | integer | no |  | 36 | Number of time steps to simulate |
| window_days | double | no |  | 0 | 0 (default) means sample across the body's full nutation cycle, the conventional long-term Earth-visibility integration. Set to a positive value to model a short mission window (e.g. 6.5 for an Artemis-style 6.5-day surface stay); the `nsteps` samples are then spread evenly across that window only. |
| min_elevation | double | no |  | 3.0 | Minimum Earth elevation angle above local horizon (degrees) |
| horizon_step | double | no |  | 22.5 | Angular step for pre-computing horizon angles (degrees) |
| scan_res | double | no |  | 0 | Coarsen to e.g. 30 or 100 m to speed up r.horizon and match published methodology resolutions. |
| ephemeris | string | no |  | auto | auto = SPICE if configured, else Meeus libration (Moon), else analytic; spice = force SPICE (needs p.spice.config); meeus = force Meeus (Moon only); analytic = force toy model. |
| start_epoch | string | no |  |  | Only used when ephemeris=auto/meeus. Defaults to body JSON 'start_epoch' or J2000. |
| prefix | string | no |  | earth_vis | Output map name prefix |
| nprocs | integer | no |  | 1 | OpenMP threads for r.horizon (parallelises the azimuth precompute) |
| memory | integer | no |  | 300 | r.horizon row-cache size in MB |

## Source map

- `p.visibility.earth.py`: `_cleanup@135`, `earth_position_moon@144`, `earth_position_generic@159`, `main@164`
- `testsuite/test_p_visibility_earth.py`: `_is_planetary@23`

## Documentation found in the project

<!-- source: p.visibility.earth.html -->

## DESCRIPTION

*p.visibility.earth* computes the fraction of time each surface pixel has a direct line-of-sight to Earth (or a relay body) over a complete planetary nutation cycle, using pre-computed horizon angles.

### Methodology (Turchinskaya & Slyuta 2024)

Earth visibility is determined at each timestep by checking whether the elevation of Earth above the local terrain horizon exceeds `min_elevation` (default 3°). The methodology follows Turchinskaya & Slyuta (2024), who required Earth elevation \> 3° above the horizon throughout the entire active mission period for uninterrupted communication with Luna-27.

1.  Horizon elevation angles in 16 or more directions are pre-computed once with *r.horizon* (step mode).
2.  At each timestep, the sub-Earth point (longitude, latitude) is determined from the Moon's libration model.
3.  Earth elevation and azimuth at the region centre are computed analytically from the sub-Earth position.
4.  The terrain horizon angle at that azimuth is interpolated linearly from the pre-computed horizon maps.
5.  A pixel is visible if Earth elevation \> horizon elevation + `min_elevation`.
6.  The visibility fraction is the proportion of timesteps for which the pixel is visible.

### Engineering criterion (Turchinskaya & Slyuta 2024)

Luna-27 requires Earth visibility \> 50% over the full nutation cycle. All five candidate landing sites in the South Polar Region reach 85–92% average Earth visibility (Table 4 of Turchinskaya & Slyuta 2024). The maximum is 100% over practically the entire territory of each ellipse, with the exception of small craters on the borders.

## PARAMETERS

| Parameter     | Default    | Description                                                                                                                                                                                                                                                             |
|---------------|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| dem           | *required* | Input DEM raster (metres)                                                                                                                                                                                                                                               |
| body          | *required* | Body descriptor JSON                                                                                                                                                                                                                                                    |
| nsteps        | 36         | Number of time steps over the nutation cycle. 1000+ recommended to capture libration cycles correctly per Turchinskaya & Slyuta 2024.                                                                                                                                   |
| min_elevation | 3.0        | Minimum Earth elevation above horizon (degrees)                                                                                                                                                                                                                         |
| horizon_step  | 22.5       | Angular step for pre-computing horizon maps (degrees)                                                                                                                                                                                                                   |
| scan_res      | 0          | Resolution in metres for `r.horizon`. 0 = native DEM resolution. Set to e.g. 30 to coarsen the DEM via a temporary region before horizon computation; speeds up the polar-stereographic horizon pass by 1–2 orders of magnitude. Computational region restored on exit. |
| prefix        | earth_vis  | Output map name prefix                                                                                                                                                                                                                                                  |

## OUTPUT MAPS

| Map                 | Description                                                 |
|---------------------|-------------------------------------------------------------|
| `<prefix>_fraction` | Earth visibility fraction \[0=never, 1=always visible\]     |
| `<prefix>_mask`     | 1 where visibility fraction meets the engineering criterion |

## EXAMPLES

### Quick test (default 36 steps)

<div class="code">

    p.visibility.earth dem=lola_5m body=bodies/moon.json \
                       nsteps=36 min_elevation=3.0 prefix=earth_vis

</div>

### Article-grade run (Turchinskaya & Slyuta 2024 methodology)

1000 timesteps captures lunar libration to ±1°; `scan_res=30` aligns the horizon computation with the article's working resolution.

<div class="code">

    p.visibility.earth dem=lola_5m body=bodies/moon.json \
                       nsteps=1000 min_elevation=3.0 \
                       horizon_step=22.5 scan_res=30 prefix=earth_vis_art

</div>

## PERFORMANCE AND HARDWARE TUNING

| Parameter | Default | Effect                                                                                                                                                                                                                              |
|-----------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `nprocs`  | 1       | OpenMP threads for the *r.horizon* precompute (16 azimuths). Set to your physical core count for production; the one-time precompute is the only opportunity to parallelise — the per-step visibility test is a scalar *r.mapcalc*. |
| `memory`  | 300     | Forwarded to *r.horizon*; current GRASS releases ignore the keyword but accept it.                                                                                                                                                  |

Forwarded automatically when called via *p.landing*; a mission JSON `"nprocs"`/`"memory"` overrides the CLI verbatim.

<div>

    # Laptop (4 cores) — defaults are fine
    p.visibility.earth dem=lola_30m body=bodies/moon.json nsteps=200 \
        horizon_step=22.5 prefix=earth_vis

    # 16-core workstation
    p.visibility.earth dem=lola_30m body=bodies/moon.json nsteps=1000 \
        horizon_step=22.5 nprocs=16 memory=6000 prefix=earth_vis

</div>

Approximate cost of the one-time horizon precompute on the Luna-27 sector at 30 m (62 M cells × 16 azimuths): single-thread ~3 h, `nprocs=16` ~10–15 min.

### GPU horizon backend (HORIZON_BACKEND)

Setting the environment variable `HORIZON_BACKEND=gpu` swaps the internal *r.horizon* precompute call for [*p.horizon.gpu*](p.horizon.gpu.html), which runs the ray-marching on an OpenCL device. On a Quadro P1000 the 16-azimuth precompute on a 3000×3000 @5 m polar DEM drops from ~50 min (*r.horizon* with `nprocs=16`) to seconds. The `nprocs`/`memory` options have no effect on the GPU path.

The GPU backend requires a **conformal** projection (UTM, polar stereographic, Lambert Conformal Conic, Mercator and variants); non-conformal CRS produce a fatal error. Numerics differ from *r.horizon* on polar DEMs (*p.horizon.gpu* uses a geometrically correct local-tangent walk; *r.horizon*'s 0.0001-rad direction estimator drifts by tens of metres laterally near the pole). See [*p.horizon.gpu*](p.horizon.gpu.html) for details.

<div>

    HORIZON_BACKEND=gpu grass ~/grassdata/Moon_SouthPole_5m/mapset --exec \
        p.visibility.earth dem=lola_5m body=bodies/moon.json nsteps=200 \
            horizon_step=22.5 prefix=earth_vis

</div>

## SEE ALSO

*[p.visibility.los](p.visibility.los.html), [p.visibility.orbiter](p.visibility.orbiter.html), [r.horizon](r.horizon.html), [p.horizon.gpu](p.horizon.gpu.html)*

## REFERENCES

- Turchinskaya, O.I. & Slyuta, E.N. (2024) Landing site choice for Luna-27 mission in the Moon South Polar Region. *Acta Astronautica* 222, 346–358 (Earth visibility \> 3° criterion, Table 4). doi:[10.1016/j.actaastro.2024.06.011](https://doi.org/10.1016/j.actaastro.2024.06.011)

## AUTHOR

Yann Chemin

<!-- source: p.visibility.earth.md -->

# p.visibility.earth — Earth/relay visibility fraction over a full planetary cycle

## DESCRIPTION

**p.visibility.earth** computes the fraction of time each surface pixel has
a direct line-of-sight to Earth over a complete planetary nutation cycle,
using pre-computed terrain horizon angles.

### Methodology (Turchinskaya & Slyuta 2024)

Earth visibility is checked at each timestep by comparing Earth's elevation
above the local terrain horizon to `min_elevation` (default 3°). This
follows Turchinskaya & Slyuta (2024), who required Earth elevation > 3° for
uninterrupted Luna-27 communication throughout its active mission period.

1. Horizon elevation angles in 16+ directions are pre-computed once with
   *r.horizon* (step mode).
2. At each timestep the sub-Earth point is determined from the Moon's
   libration model (±8° in longitude, ±7° in latitude over the nutation
   cycle).
3. Earth elevation and azimuth at the region centre are computed
   analytically.
4. The terrain horizon angle at that azimuth is linearly interpolated from
   the pre-computed horizon maps.
5. A pixel is Earth-visible if Earth elevation > horizon elevation +
   `min_elevation`.
6. Visibility fraction = fraction of timesteps the condition is satisfied.

### Engineering criterion (Turchinskaya & Slyuta 2024)

Luna-27 requires Earth visibility > 50%. All five South Polar candidate
sites achieve 85–92% average visibility, with peak values of 100% over
most of the ellipse area (Table 4 of Turchinskaya & Slyuta 2024).

## PARAMETERS

| Parameter | Default | Description |
|-----------|---------|-------------|
| `dem` | *required* | Input DEM raster (metres) |
| `body` | *required* | Body descriptor JSON |
| `nsteps` | 36 | Number of time steps over the nutation cycle. 1000+ recommended to capture libration cycles correctly per Turchinskaya & Slyuta 2024 |
| `min_elevation` | 3.0 | Minimum Earth elevation above horizon (degrees) |
| `horizon_step` | 22.5 | Angular step for pre-computing horizon maps (degrees) |
| `scan_res` | 0 | Resolution in metres for `r.horizon`. 0 = native DEM resolution. Set to e.g. 30 to coarsen the DEM before horizon computation — speeds up the polar-stereographic horizon pass by 1–2 orders of magnitude on dense DEMs. Computational region restored on exit. |
| `prefix` | `earth_vis` | Output map name prefix |

## OUTPUT MAPS

| Map | Description |
|-----|-------------|
| `<prefix>_fraction` | Earth visibility fraction [0–1] |
| `<prefix>_mask` | 1 where fraction meets the engineering criterion |

## EXAMPLES

### Quick test (default 36 steps)
```bash
p.visibility.earth dem=lola_5m body=bodies/moon.json \
                   nsteps=36 min_elevation=3.0 prefix=earth_vis
```

### Article-grade run (Turchinskaya & Slyuta 2024 methodology)
1000 timesteps captures lunar libration to ±1°; `scan_res=30` aligns the
horizon computation with the article's working resolution and finishes in
minutes instead of hours.
```bash
p.visibility.earth dem=lola_5m body=bodies/moon.json \
                   nsteps=1000 min_elevation=3.0 \
                   horizon_step=22.5 scan_res=30 prefix=earth_vis_art
```

## PERFORMANCE AND HARDWARE TUNING

| Parameter | Default | Effect |
|---|---|---|
| `nprocs` | `1` | OpenMP threads for the `r.horizon` precompute (16 azimuths). Set to your physical core count for the production run; this one-time precompute is the only opportunity to parallelise. |
| `memory` | `300` | Forwarded to `r.horizon`; current GRASS releases ignore the keyword but accept it. |

Called via `p.landing`, both keys are forwarded automatically — and a
mission JSON `"nprocs"` / `"memory"` overrides the CLI verbatim.

Hardware-tuned examples (called directly):

```bash
# Laptop (4 cores)
p.visibility.earth dem=lola_30m body=bodies/moon.json nsteps=200 \
    horizon_step=22.5 prefix=earth_vis

# 16-core workstation
p.visibility.earth dem=lola_30m body=bodies/moon.json nsteps=1000 \
    horizon_step=22.5 nprocs=16 memory=6000 prefix=earth_vis
```

Approximate cost of the one-time horizon precompute on the Luna-27 sector
(62 M cells × 16 azimuths at 30 m): single-thread ~3 h, `nprocs=16`
~10–15 min. The per-step accumulator is a scalar `r.mapcalc` and does not
benefit from `nprocs`.

## SEE ALSO

*p.visibility.los*, *p.visibility.orbiter*, *r.horizon*

## REFERENCES

- Turchinskaya, O.I. & Slyuta, E.N. (2024) Landing site choice for Luna-27
  mission in the Moon South Polar Region. *Acta Astronautica* 222, 346–358.
  doi:10.1016/j.actaastro.2024.06.011
  *(Earth visibility > 3° above horizon criterion; Table 4: 85–92% results)*

## AUTHOR

Yann Chemin

