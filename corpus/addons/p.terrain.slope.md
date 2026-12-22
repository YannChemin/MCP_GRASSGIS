# p.terrain.slope

> **Provenance**: r_Landing_Planet: nested folder (local repo (not necessarily online)) - `/home/yann/dev/r_Landing_Planet/p.terrain.slope`
> **Language**: make, python. Entry point: `p.terrain.slope.py`.
> **Status**: local source; not necessarily published online.

Multi-scale slope hazard maps for planetary landing.

## Interface (from parser directives / C definitions)

Flags:

- `-k` Keep per-scale resampled DEMs

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| dem |  | yes |  |  | Input DEM raster (metres) |
| scales | string | no |  | 30,100,1000,10000 | DEM is resampled to each scale before slope computation. |
| thresholds | string | no |  | 15,10,7,5 | Pixels exceeding the threshold at each scale are excluded. |
| prefix | string | no |  | slope | Output map name prefix |
| nprocs | integer | no |  | 1 | OpenMP threads for r.slope.aspect |
| memory | integer | no |  | 300 | r.slope.aspect row-cache size in MB |

## Source map

- `p.terrain.slope.py`: `_cleanup@86`, `slope_at_scale@93`, `main@172`

## Documentation found in the project

<!-- source: p.terrain.slope.html -->

## DESCRIPTION

*p.terrain.slope* computes terrain slope at multiple length scales relevant to planetary landing and generates a binary hazard exclusion mask at each scale and a composite worst-case mask.

At each scale, the DEM is resampled to the target resolution with *r.resamp.stats* (average), slope is computed with *r.slope.aspect*, and pixels exceeding the threshold are flagged as excluded (mask = 1). The composite mask is 1 wherever any scale flags the pixel as dangerous.

### Slope computation (Liu et al. 2023, Eq. 1–3)

Slope is computed from the 3 × 3 DEM neighbourhood using the standard finite-difference Horn (1981) formula, as implemented in *r.slope.aspect*:

<div class="code">

    dz/dx = [(c + 2f + i) − (a + 2d + g)] / (8 × L)
    dz/dy = [(g + 2h + i) − (a + 2b + c)] / (8 × L)
    S = arctan( sqrt( (dz/dx)² + (dz/dy)² ) )            [degrees]

</div>

where *a–i* are the elevations of the 3×3 neighbourhood (row-major, centre = *e*) and *L* is the pixel size in metres.

### Scale rationale (Turchinskaya & Slyuta 2024)

Safe landing requires slopes \< 7–10° on the landing-ellipse scale (tens of kilometres) and slopes \< 15° on the lander-footpad scale (metres). Recommended defaults:

- **30 m**: footpad hazard (threshold 15°)
- **100 m**: lander body clearance (threshold 10°)
- **1000 m**: decent guidance (threshold 7°)
- **10 000 m**: approach corridor (threshold 5°)

## PARAMETERS

| Parameter  | Default           | Description                                    |
|------------|-------------------|------------------------------------------------|
| dem        | *required*        | Input DEM raster (metres)                      |
| scales     | 30,100,1000,10000 | Analysis scales in metres (comma-separated)    |
| thresholds | 15,10,7,5         | Exclusion thresholds in degrees, one per scale |
| prefix     | slope             | Output map name prefix                         |

## FLAGS

| Flag | Description                          |
|------|--------------------------------------|
| -k   | Keep per-scale resampled DEM rasters |

## OUTPUT MAPS

| Map name                  | Contents                                          |
|---------------------------|---------------------------------------------------|
| `<prefix>_<scale>m`       | Slope in degrees at each scale                    |
| `<prefix>_mask_<scale>m`  | Binary exclusion mask (1=hazardous) at each scale |
| `<prefix>_composite_mask` | 1 where any scale exceeds its threshold           |

## EXAMPLES

### Default multi-scale slope analysis (Luna-27 recommended thresholds)

<div class="code">

    # Default: 30m/15°, 100m/10°, 1000m/7°, 10000m/5°
    p.terrain.slope dem=lola_5m prefix=slope

    # View generated maps
    g.list type=raster pattern="slope*"
    r.stats slope_30m columns=4 | head -20

</div>

### Single-scale slope at 30 m (footpad hazard)

<div class="code">

    # Footpad-scale hazard assessment with 15° threshold
    p.terrain.slope dem=lola_5m scales=30 thresholds=15 prefix=slope_footpad

    # Display the hazard mask (1=unsafe)
    r.colors map=slope_footpad_mask_30m color=red
    d.mon start=wx
    d.rast map=slope_footpad_mask_30m
    d.barscale

    # Count hazardous pixels
    r.univar map=slope_footpad_mask_30m

</div>

### Strict multi-scale analysis (Artemis-style lander requirements)

<div class="code">

    # More stringent slope criteria for a heavy lander
    p.terrain.slope dem=lola_5m \
                   scales=30,100,1000,10000 \
                   thresholds=12,8,5,3 \
                   prefix=slope_strict

    # Compare with default
    r.stats -c slope_composite_mask
    r.stats -c slope_strict_composite_mask

</div>

### Inspect multi-scale slope variations

<div class="code">

    # Run default multi-scale analysis
    p.terrain.slope dem=lola_5m prefix=slope -k

    # Compare slope values at different scales
    g.region raster=lola_5m

    # Create a profile to show slope change with scale
    echo "300000 6300000
    300000 6310000" | r.profile input=slope_30m output=profile_30m
    echo "300000 6300000
    300000 6310000" | r.profile input=slope_100m output=profile_100m
    echo "300000 6300000
    300000 6310000" | r.profile input=slope_1000m output=profile_1000m

    # Summary statistics per scale
    r.univar map=slope_30m
    r.univar map=slope_100m
    r.univar map=slope_1000m
    r.univar map=slope_10000m

    # Composite hazard mask: fraction of scales where pixel exceeds threshold
    r.mapcalc "hazard_fraction = (slope_mask_30m + slope_mask_100m + slope_mask_1000m + slope_mask_10000m) / 4.0"

</div>

## PERFORMANCE AND HARDWARE TUNING

| Parameter | Default | Effect                                                             |
|-----------|---------|--------------------------------------------------------------------|
| `nprocs`  | 1       | OpenMP threads for *r.slope.aspect*.                               |
| `memory`  | 300     | Row-cache size (MB) for *r.slope.aspect*. Raise on RAM-rich hosts. |

Forwarded automatically when called via *p.landing*.

<div>

    # Laptop
    p.terrain.slope dem=lola_30m scales=30,100,1000 thresholds=15,10,5

    # 16-core workstation
    p.terrain.slope dem=lola_30m scales=30,100,1000 thresholds=15,10,5 \
        nprocs=16 memory=6000

</div>

## SEE ALSO

*[r.slope.aspect](r.slope.aspect.html), [p.terrain.roughness](p.terrain.roughness.html), [p.terrain.hazard](p.terrain.hazard.html), [p.terrain.ellipse](p.terrain.ellipse.html)*

## REFERENCES

- Horn, B.K.P. (1981) Hill shading and the reflectance map. *Proc. IEEE* 69(1), 14–47. doi:[10.1109/PROC.1981.11918](https://doi.org/10.1109/PROC.1981.11918)
- Liu, H. et al. (2023) A New Blind Selection Approach for Lunar Landing Zones Based on Engineering Constraints Using Sliding Window. *Remote Sensing* 15, 3184, Eq. 1–3. doi:[10.3390/rs15123184](https://doi.org/10.3390/rs15123184)
- Turchinskaya, O.I. & Slyuta, E.N. (2024) Landing site choice for Luna-27 mission in the Moon South Polar Region. *Acta Astronautica* 222, 346–358. doi:[10.1016/j.actaastro.2024.06.011](https://doi.org/10.1016/j.actaastro.2024.06.011)

## AUTHOR

Yann Chemin

<!-- source: p.terrain.slope.md -->

# p.terrain.slope — Multi-scale slope hazard maps for planetary landing

## DESCRIPTION

**p.terrain.slope** computes terrain slope at multiple length scales relevant
to planetary landing and generates a binary hazard exclusion mask at each
scale, plus a composite worst-case mask.

At each scale the DEM is resampled with *r.resamp.stats* (average), slope is
computed with *r.slope.aspect*, and pixels exceeding the threshold are flagged
as excluded (mask = 1). The composite mask is 1 wherever any scale flags the
pixel as dangerous.

### Slope computation (Liu et al. 2023, Eq. 1–3)

Slope is computed from the standard finite-difference Horn (1981) formula:

```
dz/dx = [(c + 2f + i) − (a + 2d + g)] / (8 × L)
dz/dy = [(g + 2h + i) − (a + 2b + c)] / (8 × L)
S = arctan( sqrt( (dz/dx)² + (dz/dy)² ) )    [degrees]
```

where *a–i* are the elevations of the 3×3 neighbourhood (row-major, centre
= *e*) and *L* is the pixel size in metres.

### Scale rationale (Turchinskaya & Slyuta 2024)

Safe landing requires slopes < 7–10° on the landing-ellipse scale and
< 15° on the footpad scale. Recommended defaults:

| Scale | Threshold | Meaning |
|-------|-----------|---------|
| 30 m | 15° | Footpad hazard |
| 100 m | 10° | Lander body clearance |
| 1000 m | 7° | Descent guidance |
| 10 000 m | 5° | Approach corridor |

## PARAMETERS

| Parameter | Default | Description |
|-----------|---------|-------------|
| `dem` | *required* | Input DEM raster (metres) |
| `scales` | `30,100,1000,10000` | Analysis scales in metres |
| `thresholds` | `15,10,7,5` | Exclusion thresholds in degrees |
| `prefix` | `slope` | Output map name prefix |

## FLAGS

| Flag | Description |
|------|-------------|
| `-k` | Keep per-scale resampled DEM rasters |

## OUTPUT MAPS

| Map | Contents |
|-----|----------|
| `<prefix>_<scale>m` | Slope in degrees at each scale |
| `<prefix>_mask_<scale>m` | Binary exclusion mask (1=hazardous) |
| `<prefix>_composite_mask` | 1 where any scale exceeds its threshold |

## EXAMPLES

### Default multi-scale slope analysis (Luna-27 thresholds)

```bash
# Default: 30m/15°, 100m/10°, 1000m/7°, 10000m/5°
p.terrain.slope dem=lola_5m prefix=slope

# View generated maps
g.list type=raster pattern="slope*"
r.stats slope_30m columns=4 | head -20
```

### Single-scale slope at 30 m (footpad hazard)

```bash
# Footpad-scale hazard assessment with 15° threshold
p.terrain.slope dem=lola_5m scales=30 thresholds=15 prefix=slope_footpad

# Display the hazard mask (1=unsafe)
r.colors map=slope_footpad_mask_30m color=red
d.mon start=wx
d.rast map=slope_footpad_mask_30m
d.barscale

# Count hazardous pixels
r.univar map=slope_footpad_mask_30m
```

### Strict multi-scale analysis (heavier lander requirements)

```bash
# More stringent slope criteria
p.terrain.slope dem=lola_5m \
               scales=30,100,1000,10000 \
               thresholds=12,8,5,3 \
               prefix=slope_strict

# Compare with default
r.stats -c slope_composite_mask
r.stats -c slope_strict_composite_mask
```

### Inspect multi-scale slope variations

```bash
# Run multi-scale analysis and keep resampled DEMs
p.terrain.slope dem=lola_5m prefix=slope -k

# Summary statistics per scale
r.univar map=slope_30m
r.univar map=slope_100m
r.univar map=slope_1000m
r.univar map=slope_10000m

# Composite hazard: fraction of scales exceeding threshold
r.mapcalc "hazard_fraction = (slope_mask_30m + slope_mask_100m + slope_mask_1000m + slope_mask_10000m) / 4.0"
```

## PERFORMANCE AND HARDWARE TUNING

| Parameter | Default | Effect |
|---|---|---|
| `nprocs` | `1` | OpenMP threads for `r.slope.aspect` (one of the few core GRASS modules that scales with `nprocs`). |
| `memory` | `300` | Row-cache size (MB) for `r.slope.aspect`. Raise on machines with plenty of RAM to reduce row I/O on large DEMs. |

Called via `p.landing`, both are forwarded from the orchestrator (mission
JSON keys win if set).

```bash
# Laptop — defaults are sensible
p.terrain.slope dem=lola_30m scales=30,100,1000 thresholds=15,10,5

# 16-core workstation
p.terrain.slope dem=lola_30m scales=30,100,1000 thresholds=15,10,5 \
    nprocs=16 memory=6000
```

## SEE ALSO

*p.terrain.roughness*, *p.terrain.hazard*, *p.terrain.ellipse*, *r.slope.aspect*

## REFERENCES

- Horn, B.K.P. (1981) Hill shading and the reflectance map. *Proc. IEEE*
  69(1), 14–47. doi:10.1109/PROC.1981.11918
- Liu, H. et al. (2023) A New Blind Selection Approach for Lunar Landing
  Zones Based on Engineering Constraints Using Sliding Window. *Remote
  Sensing* 15, 3184, **Eq. 1–3** (slope formula).
  doi:10.3390/rs15123184
- Turchinskaya, O.I. & Slyuta, E.N. (2024) Landing site choice for Luna-27
  mission in the Moon South Polar Region. *Acta Astronautica* 222, 346–358.
  doi:10.1016/j.actaastro.2024.06.011

## AUTHOR

Yann Chemin

