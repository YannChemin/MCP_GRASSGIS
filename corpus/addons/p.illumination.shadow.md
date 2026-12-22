# p.illumination.shadow

> **Provenance**: r_Landing_Planet: nested folder (local repo (not necessarily online)) - `/home/yann/dev/r_Landing_Planet/p.illumination.shadow`
> **Language**: make, python. Entry point: `p.illumination.shadow.py`.
> **Status**: local source; not necessarily published online.

Shadow frequency and extreme lighting masks for any planetary body.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| dem |  | yes |  |  | Input DEM raster (metres) |
| body |  | yes |  |  | Body descriptor JSON file |
| nsteps | integer | no |  | 36 | Number of time steps to simulate |
| shadow_threshold | double | no |  | 0.70 | Shadow frequency above which a pixel is flagged as hazardous (0-1) |
| grazing_threshold | double | no |  | 5.0 | Solar elevation below which lighting is considered extreme grazing (degrees) |
| prefix | string | no |  | shadow | Output map name prefix |
| sunmask_module | string | no |  | p.sunmask | Use p.sunmask for OpenMP+OpenCL acceleration (recommended). |
| ephemeris | string | no |  | auto | auto = SPICE if configured, else Meeus (Moon), else analytic; spice = force SPICE (needs p.spice.config); meeus = force Meeus (Moon only); analytic = force toy model. |
| start_epoch | string | no |  |  | Only used when ephemeris=auto/meeus/spice. Defaults to body JSON 'start_epoch' or J2000. |

## Source map

- `p.illumination.shadow.py`: `_cleanup@106`, `main@113`
- `testsuite/test_p_illumination_shadow.py`: `_is_planetary@23`

## Documentation found in the project

<!-- source: p.illumination.shadow.html -->

## DESCRIPTION

*p.illumination.shadow* computes the shadow frequency, solar incidence angle statistics, and extreme lighting condition masks over a full planetary cycle. It complements *p.illumination.sunfraction* by providing the shadow side of the illumination picture.

### Outputs

- **Shadow frequency**: fraction of timesteps for which each pixel is in shadow (1 − illumination fraction). Pixels above `shadow_threshold` (default 0.70, i.e. in shadow \> 70% of the time) are flagged as hazardous cold traps.
- **Grazing-light frequency**: fraction of illuminated timesteps where solar elevation is below `grazing_threshold` (default 5°). Grazing light creates long shadows and extreme thermal gradients that stress solar panels and instruments.
- **Maximum solar elevation**: peak solar elevation reached across the full cycle. Permanently low maxima indicate PSR adjacency.

### Methodology

Same simulation engine as *p.illumination.sunfraction*: sub-solar position at each timestep → solar elevation/azimuth at region centre → shadow mask via `sunmask_module` → aggregation with *r.series*. The shadow frequency is `1 − illumination_fraction`.

The approach follows Turchinskaya & Slyuta (2024), who simulated 1-h timesteps over the full ~18.6-year nutation cycle for Luna-27 candidate sites.

### Ephemeris model

The sub-solar point at each timestep is computed with the `ephemeris=` cascade shared with *p.illumination.sunfraction*:

- **spice** — true NAIF positions for any body with kernels; requires *p.in.spice* + *p.spice.config* (and `libcspice.so`).
- **meeus** — self-contained truncated analytic ephemeris (Earth's Moon only); no external kernels.
- **analytic** — low-fidelity single-sine toy model (any body).

**auto** (default) picks the best available. The start epoch comes from `start_epoch=`, the body JSON, or defaults to J2000.

## PARAMETERS

| Parameter         | Default    | Description                                                       |
|-------------------|------------|-------------------------------------------------------------------|
| dem               | *required* | Input DEM raster (metres)                                         |
| body              | *required* | Body descriptor JSON                                              |
| nsteps            | 36         | Number of time steps to simulate                                  |
| shadow_threshold  | 0.70       | Shadow frequency above which pixel is flagged hazardous (0–1)     |
| grazing_threshold | 5.0        | Solar elevation below which lighting is extreme grazing (degrees) |
| prefix            | shadow     | Output map name prefix                                            |
| sunmask_module    | p.sunmask  | Shadow-mask module to call                                        |
| ephemeris         | auto       | Sub-solar model: auto, spice, meeus, analytic                     |
| start_epoch       | J2000      | UTC start epoch (ISO-8601) for the real ephemeris                 |

## OUTPUT MAPS

| Map                      | Description                                               |
|--------------------------|-----------------------------------------------------------|
| `<prefix>_frequency`     | Shadow frequency \[0=never shadowed, 1=permanent shadow\] |
| `<prefix>_hazard_mask`   | 1 where shadow frequency exceeds threshold                |
| `<prefix>_grazing_freq`  | Fraction of illuminated steps with grazing light          |
| `<prefix>_max_elevation` | Maximum solar elevation reached in the cycle (degrees)    |

## EXAMPLES

<div class="code">

    p.illumination.shadow dem=lola_5m body=bodies/moon.json \
                          nsteps=36 shadow_threshold=0.65 prefix=shadow

</div>

## SEE ALSO

*[p.illumination.sunfraction](p.illumination.sunfraction.html), [p.sunmask](p.sunmask.html), [r.series](r.series.html)*

## REFERENCES

- Turchinskaya, O.I. & Slyuta, E.N. (2024) Landing site choice for Luna-27 mission in the Moon South Polar Region. *Acta Astronautica* 222, 346–358. doi:[10.1016/j.actaastro.2024.06.011](https://doi.org/10.1016/j.actaastro.2024.06.011)

## AUTHOR

Yann Chemin

<!-- source: p.illumination.shadow.md -->

# p.illumination.shadow — Shadow frequency and extreme lighting masks

## DESCRIPTION

**p.illumination.shadow** computes shadow frequency, grazing-light frequency,
and maximum solar elevation over a full planetary cycle. It complements
*p.illumination.sunfraction* by characterising the shadow side of the
illumination picture.

### Outputs

- **Shadow frequency**: fraction of timesteps each pixel is in shadow.
  Pixels above `shadow_threshold` (default 0.70 = shadowed > 70% of the
  time) are flagged as hazardous cold traps.
- **Grazing-light frequency**: fraction of illuminated timesteps where solar
  elevation is below `grazing_threshold` (default 5°). Grazing light creates
  long shadows and extreme thermal gradients.
- **Maximum solar elevation**: peak solar elevation across the full cycle.

### Methodology (Turchinskaya & Slyuta 2024)

Same simulation engine as *p.illumination.sunfraction*: sub-solar position
→ solar elevation/azimuth → shadow mask via `sunmask_module` → aggregation.
Shadow frequency = 1 − illumination fraction.

The approach follows Turchinskaya & Slyuta (2024), who used 1-h timesteps
over the full ~18.6-year lunar nutation cycle for Luna-27 candidate sites.

## PARAMETERS

| Parameter | Default | Description |
|-----------|---------|-------------|
| `dem` | *required* | Input DEM raster (metres) |
| `body` | *required* | Body descriptor JSON |
| `nsteps` | 36 | Number of time steps |
| `shadow_threshold` | 0.70 | Shadow frequency threshold for hazard flag (0–1) |
| `grazing_threshold` | 5.0 | Solar elevation for grazing-light flag (degrees) |
| `prefix` | `shadow` | Output map name prefix |
| `sunmask_module` | `p.sunmask` | Shadow-mask module to call |
| `ephemeris` | `auto` | Sub-solar model: `auto`, `spice`, `meeus`, `analytic` (cascade spice→meeus→analytic) |
| `start_epoch` | J2000 | UTC start epoch (ISO-8601) for the real ephemeris |

## OUTPUT MAPS

| Map | Description |
|-----|-------------|
| `<prefix>_frequency` | Shadow frequency [0–1] |
| `<prefix>_hazard_mask` | 1 where shadow frequency exceeds threshold |
| `<prefix>_grazing_freq` | Fraction of illuminated steps with grazing light |
| `<prefix>_max_elevation` | Maximum solar elevation in the cycle (degrees) |

## EXAMPLES

```bash
p.illumination.shadow dem=lola_5m body=bodies/moon.json \
                      nsteps=36 shadow_threshold=0.65 prefix=shadow
```

## SEE ALSO

*p.illumination.sunfraction*, *p.sunmask*, *r.series*

## REFERENCES

- Turchinskaya, O.I. & Slyuta, E.N. (2024) Landing site choice for Luna-27
  mission in the Moon South Polar Region. *Acta Astronautica* 222, 346–358.
  doi:10.1016/j.actaastro.2024.06.011

## AUTHOR

Yann Chemin

