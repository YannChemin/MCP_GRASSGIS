# p.terrain.hazard

> **Provenance**: r_Landing_Planet: nested folder (local repo (not necessarily online)) - `/home/yann/dev/r_Landing_Planet/p.terrain.hazard`
> **Language**: make, python. Entry point: `p.terrain.hazard.py`.
> **Status**: local source; not necessarily published online.

Composite terrain hazard map for planetary landing sites.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| dem |  | yes |  |  | Input DEM raster (metres) |
| slope |  | no |  |  | Pre-computed slope raster (degrees) — computed if omitted |
| roughness |  | no |  |  | Pre-computed RMS roughness raster (metres) — computed if omitted |
| craters |  | no |  |  | Crater density raster — included if provided |
| weights | string | no |  | 0.40,0.25,0.15,0.10,0.10 | Comma-separated criterion weights: slope,roughness,relief,craters,curvature |
| slope_max | double | no |  | 15.0 | Hard slope exclusion threshold (degrees) |
| roughness_max | double | no |  | 1.0 | Hard roughness exclusion threshold (metres RMS) |
| prefix | string | no |  | hazard | Output map name prefix |
| nprocs | integer | no |  | 1 | OpenMP threads for r.slope.aspect / r.neighbors |
| memory | integer | no |  | 300 | Row-cache size in MB for r.slope.aspect / r.neighbors |

## Source map

- `p.terrain.hazard.py`: `_cleanup@105`, `_ensure_slope@112`, `_ensure_roughness@120`, `main@137`

## Documentation found in the project

<!-- source: p.terrain.hazard.html -->

## DESCRIPTION

*p.terrain.hazard* combines slope, roughness, local relief, crater density, and terrain curvature into a single normalised composite hazard score \[0, 1\] and a hard binary exclusion mask. It is designed as a summary layer to feed into *p.mcdm.score*, replacing multiple separate criterion rasters with one terrain-hazard score.

### Composite hazard formula

Each criterion is normalised to \[0, 1\] (0 = safe, 1 = maximally hazardous) and then combined with user-specified weights using a weighted linear combination (WLC):

<div class="code">

    H = w_slope × norm(slope)
      + w_rough × norm(roughness_rms)
      + w_relief × norm(local_relief)
      + w_crater × norm(crater_density)
      + w_curv × norm(|profile_curvature|)

</div>

where Σ w<sub>i</sub> = 1. Default weights (0.40, 0.25, 0.15, 0.10, 0.10) were chosen to reflect the relative importance of slope and roughness in landing hazard assessments (Golombek et al. 2003; Turchinskaya & Slyuta 2024).

### Hard exclusion mask

Pixels exceeding either the slope threshold (default 15°) or the roughness threshold (default 1.0 m RMS) are flagged as hard exclusions (mask = 1) regardless of their composite score.

## PARAMETERS

| Parameter     | Default                  | Description                                                 |
|---------------|--------------------------|-------------------------------------------------------------|
| dem           | *required*               | Input DEM raster (metres)                                   |
| slope         | —                        | Pre-computed slope raster; computed if omitted              |
| roughness     | —                        | Pre-computed RMS roughness raster; computed if omitted      |
| craters       | —                        | Crater density raster; included if provided                 |
| weights       | 0.40,0.25,0.15,0.10,0.10 | Criterion weights: slope,roughness,relief,craters,curvature |
| slope_max     | 15.0                     | Hard slope exclusion threshold (degrees)                    |
| roughness_max | 1.0                      | Hard roughness exclusion threshold (metres RMS)             |
| prefix        | hazard                   | Output map name prefix                                      |

## OUTPUT MAPS

| Map              | Description                                    |
|------------------|------------------------------------------------|
| `<prefix>_score` | Composite hazard score \[0=safe, 1=hazardous\] |
| `<prefix>_mask`  | Hard binary exclusion mask (1=excluded)        |

## EXAMPLES

<div class="code">

    p.terrain.hazard dem=lola_5m slope=slope_30m roughness=roughness_rms \
                     prefix=hazard

</div>

## PERFORMANCE AND HARDWARE TUNING

| Parameter | Default | Effect                                                                  |
|-----------|---------|-------------------------------------------------------------------------|
| `nprocs`  | 1       | OpenMP threads for the internal *r.slope.aspect* / *r.neighbors* calls. |
| `memory`  | 300     | Row-cache size (MB) for the same calls.                                 |

Forwarded automatically when called via *p.landing*.

<div>

    # Laptop
    p.terrain.hazard dem=lola_30m prefix=hazard

    # 16-core workstation
    p.terrain.hazard dem=lola_30m prefix=hazard nprocs=16 memory=6000

</div>

## SEE ALSO

*[p.terrain.slope](p.terrain.slope.html), [p.terrain.roughness](p.terrain.roughness.html), [p.mcdm.score](p.mcdm.score.html), [r.param.scale](r.param.scale.html)*

## REFERENCES

- Golombek, M.P. et al. (2003) Selection of the Mars Exploration Rover landing sites. *Journal of Geophysical Research: Planets* 108(E12), 8072. doi:[10.1029/2003JE002074](https://doi.org/10.1029/2003JE002074)
- Turchinskaya, O.I. & Slyuta, E.N. (2024) Landing site choice for Luna-27 mission in the Moon South Polar Region. *Acta Astronautica* 222, 346–358. doi:[10.1016/j.actaastro.2024.06.011](https://doi.org/10.1016/j.actaastro.2024.06.011)

## AUTHOR

Yann Chemin

<!-- source: p.terrain.hazard.md -->

# p.terrain.hazard — Composite terrain hazard map for planetary landing sites

## DESCRIPTION

**p.terrain.hazard** combines slope, roughness, local relief, crater density,
and profile curvature into a single normalised composite hazard score [0, 1]
and a hard binary exclusion mask. It is the summary terrain layer that feeds
into *p.mcdm.score*.

### Composite hazard formula

Each criterion is normalised to [0, 1] (0 = safe, 1 = hazardous) and
combined with a weighted linear combination:

```
H = w_slope  × norm(slope)
  + w_rough  × norm(roughness_rms)
  + w_relief × norm(local_relief)
  + w_crater × norm(crater_density)
  + w_curv   × norm(|profile_curvature|)
```

where Σwᵢ = 1. Default weights (0.40, 0.25, 0.15, 0.10, 0.10) reflect the
relative importance of slope and roughness (Golombek et al. 2003;
Turchinskaya & Slyuta 2024).

### Hard exclusion mask

Pixels exceeding the slope threshold (default 15°) or roughness threshold
(default 1.0 m RMS) are hard-excluded (mask = 1) regardless of score.

## PARAMETERS

| Parameter | Default | Description |
|-----------|---------|-------------|
| `dem` | *required* | Input DEM raster (metres) |
| `slope` | — | Pre-computed slope raster; computed if omitted |
| `roughness` | — | Pre-computed RMS roughness raster; computed if omitted |
| `craters` | — | Crater density raster; included if provided |
| `weights` | `0.40,0.25,0.15,0.10,0.10` | Criterion weights: slope, roughness, relief, craters, curvature |
| `slope_max` | 15.0 | Hard slope exclusion threshold (degrees) |
| `roughness_max` | 1.0 | Hard roughness exclusion threshold (metres RMS) |
| `prefix` | `hazard` | Output map name prefix |

## OUTPUT MAPS

| Map | Description |
|-----|-------------|
| `<prefix>_score` | Composite hazard score [0–1] |
| `<prefix>_mask` | Hard binary exclusion mask (1=excluded) |

## EXAMPLES

```bash
p.terrain.hazard dem=lola_5m slope=slope_30m roughness=roughness_rms \
                 prefix=hazard
```

## PERFORMANCE AND HARDWARE TUNING

| Parameter | Default | Effect |
|---|---|---|
| `nprocs` | `1` | OpenMP threads for the internal `r.slope.aspect` / `r.neighbors` calls. |
| `memory` | `300` | Row-cache size (MB) for the same calls. |

Forwarded automatically when called via `p.landing`.

```bash
# Laptop
p.terrain.hazard dem=lola_30m prefix=hazard

# 16-core workstation
p.terrain.hazard dem=lola_30m prefix=hazard nprocs=16 memory=6000
```

## SEE ALSO

*p.terrain.slope*, *p.terrain.roughness*, *p.mcdm.score*, *r.param.scale*

## REFERENCES

- Golombek, M.P. et al. (2003) Selection of the Mars Exploration Rover
  landing sites. *Journal of Geophysical Research: Planets* 108(E12), 8072.
  doi:10.1029/2003JE002074
- Turchinskaya, O.I. & Slyuta, E.N. (2024) Landing site choice for Luna-27
  mission in the Moon South Polar Region. *Acta Astronautica* 222, 346–358.
  doi:10.1016/j.actaastro.2024.06.011

## AUTHOR

Yann Chemin

