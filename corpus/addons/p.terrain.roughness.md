# p.terrain.roughness

> **Provenance**: r_Landing_Planet: nested folder (local repo (not necessarily online)) - `/home/yann/dev/r_Landing_Planet/p.terrain.roughness`
> **Language**: make, python. Entry point: `p.terrain.roughness.py`.
> **Status**: local source; not necessarily published online.

Sliding-window roughness metrics for planetary landing (RMS, CV, Moran's I).

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| dem |  | yes |  |  | Input DEM raster (metres) |
| slope |  | no |  |  | Pre-computed slope raster (degrees) — computed from dem if omitted |
| window | integer | no |  | 11 | Should approximate the landing ellipse minor axis at DEM resolution. |
| threshold | double | no |  | 0.5 | RMS roughness threshold in metres for exclusion mask |
| prefix | string | no |  | roughness | Output map name prefix |
| nprocs | integer | no |  | 1 | OpenMP threads for r.slope.aspect / r.neighbors |
| memory | integer | no |  | 300 | Row-cache size in MB for r.slope.aspect / r.neighbors |

## Source map

- `p.terrain.roughness.py`: `_cleanup@86`, `main@93`

## Documentation found in the project

<!-- source: p.terrain.roughness.html -->

## DESCRIPTION

*p.terrain.roughness* computes three complementary roughness metrics in a sliding window, characterising the dispersion and spatial structure of terrain slope within a landing-ellipse-sized neighbourhood. The three metrics are designed to be combined with slope data in *p.terrain.ellipse*.

### RMS roughness

Root-mean-square of plane-detrended elevation residuals. Computed via *r.neighbors* statistics: residual = elevation − neighbourhood mean, RMS = sqrt(mean(residuals²)).

### Coefficient of Variation of slope (Liu et al. 2023, Eq. 5)

The CV quantifies dispersion of slope data within the window:

<div class="code">

    Cv = σ / μ

</div>

where σ is the standard deviation and μ the mean of slope values within the window. A lower Cv indicates more uniform terrain. Liu et al. (2023) note that binarizing slope at 8° before computing Cv gives a more uniformly distributed index than using 20° as a threshold.

### Moran's I spatial autocorrelation (Liu et al. 2023, Eq. 6–8)

Moran's I measures the degree to which low slopes cluster with low slopes (positive I) versus scattered randomly (I ≈ 0):

<div class="code">

             n    ΣᵢΣⱼ wᵢⱼ zᵢ zⱼ
    I = ——— × ———————————————
            S₀       Σᵢ zᵢ²

</div>

where:

- *z<sub>i</sub>* = x<sub>i</sub> − X̄ (deviation of pixel slope from window mean)
- *w<sub>ij</sub>* = 1 if pixels *i* and *j* share an edge or vertex (Queen proximity), else 0 (Eq. 8)
- *S<sub>0</sub>* = Σ<sub>i</sub>Σ<sub>j</sub> w<sub>ij</sub> (sum of all weights, Eq. 7)
- *n* = total number of pixels in the window

I ∈ \[−1, 1\]. Values near +1 indicate strong spatial clustering of safe (flat) terrain — desirable for landing.

## PARAMETERS

| Parameter | Default    | Description                                              |
|-----------|------------|----------------------------------------------------------|
| dem       | *required* | Input DEM raster (metres)                                |
| slope     | —          | Pre-computed slope raster (computed from dem if omitted) |
| window    | 11         | Analysis window size in pixels (must be odd)             |
| threshold | 0.5        | RMS roughness threshold in metres for exclusion mask     |
| prefix    | roughness  | Output map name prefix                                   |

## OUTPUT MAPS

| Map                 | Description                                               |
|---------------------|-----------------------------------------------------------|
| `<prefix>_rms`      | RMS plane-detrended roughness in metres                   |
| `<prefix>_cv`       | Coefficient of variation of slope (dimensionless)         |
| `<prefix>_morans_i` | Moran's I spatial autocorrelation (−1 to +1)              |
| `<prefix>_mask`     | Binary exclusion mask (1 = RMS roughness above threshold) |

## EXAMPLES

<div class="code">

    p.terrain.roughness dem=lola_5m prefix=roughness window=21 threshold=0.3

</div>

## PERFORMANCE AND HARDWARE TUNING

| Parameter | Default | Effect                                                                                                                             |
|-----------|---------|------------------------------------------------------------------------------------------------------------------------------------|
| `nprocs`  | 1       | OpenMP threads for the many *r.slope.aspect* / *r.neighbors* calls (RMS roughness, CV of slope, Moran's I — eight calls in total). |
| `memory`  | 300     | Row-cache size (MB) for the same calls.                                                                                            |

Forwarded automatically when called via *p.landing*.

<div>

    # Laptop
    p.terrain.roughness dem=lola_30m window=11 prefix=roughness

    # 16-core workstation
    p.terrain.roughness dem=lola_30m window=11 prefix=roughness \
        nprocs=16 memory=6000

</div>

## SEE ALSO

*[p.terrain.slope](p.terrain.slope.html), [p.terrain.ellipse](p.terrain.ellipse.html), [r.neighbors](r.neighbors.html), [r.roughness.vector](r.roughness.vector.html)*

## REFERENCES

- Liu, H. et al. (2023) A New Blind Selection Approach for Lunar Landing Zones Based on Engineering Constraints Using Sliding Window. *Remote Sensing* 15, 3184, Eq. 5–8 (CV, Moran's I). doi:[10.3390/rs15123184](https://doi.org/10.3390/rs15123184)
- Moran, P.A.P. (1950) Notes on continuous stochastic phenomena. *Biometrika* 37(1–2), 17–23. \[original Moran's I\]

## AUTHOR

Yann Chemin

<!-- source: p.terrain.roughness.md -->

# p.terrain.roughness — Sliding-window roughness metrics for planetary landing

## DESCRIPTION

**p.terrain.roughness** computes three complementary roughness metrics in a
sliding window: RMS plane-detrended roughness, coefficient of variation of
slope (CV), and Moran's I spatial autocorrelation. All three are used in
*p.terrain.ellipse* to evaluate landing-zone suitability.

### RMS roughness

Root-mean-square of plane-detrended elevation residuals within the window.
Computed via *r.neighbors*: residual = elevation − neighbourhood mean,
RMS = sqrt(mean(residuals²)).

### Coefficient of Variation (Liu et al. 2023, Eq. 5)

CV quantifies dispersion of slope values within the window:

```
Cv = σ / μ
```

where σ is the standard deviation and μ the mean slope in the window.
A lower Cv indicates more spatially uniform terrain.

### Moran's I (Liu et al. 2023, Eq. 6–8)

Moran's I measures spatial clustering of low-slope pixels:

```
         n    ΣᵢΣⱼ wᵢⱼ zᵢ zⱼ
I = ——— × ———————————————
        S₀       Σᵢ zᵢ²

S₀ = ΣᵢΣⱼ wᵢⱼ

wᵢⱼ = 1  if pixels i and j share an edge or vertex (Queen proximity)
wᵢⱼ = 0  otherwise
```

where zᵢ = xᵢ − X̄ (deviation from window mean slope). I ∈ [−1, +1];
values near +1 indicate strong clustering of safe (flat) terrain.

## PARAMETERS

| Parameter | Default | Description |
|-----------|---------|-------------|
| `dem` | *required* | Input DEM raster (metres) |
| `slope` | — | Pre-computed slope raster; computed from dem if omitted |
| `window` | 11 | Analysis window size in pixels (must be odd) |
| `threshold` | 0.5 | RMS roughness threshold in metres for exclusion mask |
| `prefix` | `roughness` | Output map name prefix |

## OUTPUT MAPS

| Map | Description |
|-----|-------------|
| `<prefix>_rms` | RMS plane-detrended roughness (metres) |
| `<prefix>_cv` | Coefficient of variation of slope (dimensionless) |
| `<prefix>_morans_i` | Moran's I spatial autocorrelation (−1 to +1) |
| `<prefix>_mask` | Binary exclusion mask (1 = RMS above threshold) |

## EXAMPLES

```bash
p.terrain.roughness dem=lola_5m prefix=roughness window=21 threshold=0.3
```

## PERFORMANCE AND HARDWARE TUNING

| Parameter | Default | Effect |
|---|---|---|
| `nprocs` | `1` | OpenMP threads for the many `r.slope.aspect` / `r.neighbors` calls inside the module (RMS roughness, CV of slope, Moran's I — eight calls in total). |
| `memory` | `300` | Row-cache size (MB) for the same calls. |

Forwarded automatically when called via `p.landing`.

```bash
# Laptop
p.terrain.roughness dem=lola_30m window=11 prefix=roughness

# 16-core workstation
p.terrain.roughness dem=lola_30m window=11 prefix=roughness \
    nprocs=16 memory=6000
```

## SEE ALSO

*p.terrain.slope*, *p.terrain.ellipse*, *r.neighbors*, *r.roughness.vector*

## REFERENCES

- Liu, H. et al. (2023) A New Blind Selection Approach for Lunar Landing
  Zones Based on Engineering Constraints Using Sliding Window. *Remote
  Sensing* 15, 3184, **Eq. 5** (CV), **Eq. 6–8** (Moran's I).
  doi:10.3390/rs15123184
- Moran, P.A.P. (1950) Notes on continuous stochastic phenomena.
  *Biometrika* 37(1–2), 17–23. [original Moran's I definition]

## AUTHOR

Yann Chemin

