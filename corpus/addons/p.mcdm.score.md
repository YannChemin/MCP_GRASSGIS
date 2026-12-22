# p.mcdm.score

> **Provenance**: r_Landing_Planet: nested folder (local repo (not necessarily online)) - `/home/yann/dev/r_Landing_Planet/p.mcdm.score`
> **Language**: make, python. Entry point: `p.mcdm.score.py`.
> **Status**: local source; not necessarily published online.

Two-phase MCDM suitability scoring for planetary landing sites.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| slope |  | no |  |  | Normalised slope hazard raster [0=safe, 1=hazardous] |
| roughness |  | no |  |  | Normalised roughness hazard raster [0=safe, 1=hazardous] |
| illumination |  | no |  |  | Illumination fraction raster [0=dark, 1=always lit] |
| earth_vis |  | no |  |  | Earth visibility fraction raster [0=never, 1=always] |
| orbiter_vis |  | no |  |  | Orbiter/relay contact fraction raster [0=never, 1=always] |
| science |  | no |  |  | Science suitability raster [0=low, 1=high] |
| exclusion_masks | string | no |  |  | Comma-separated hard exclusion mask rasters (1=excluded) |
| weights | string | no |  | 0.25,0.15,0.20,0.15,0.0,0.25 | Must sum to 1.0. Missing criteria get weight 0. For backward compatibility a 5-element list (without orbiter_vis) is accepted; the 5th value is then taken as the science weight. |
| method | string | no |  | both | Scoring method |
| prefix | string | no |  | suitability | Output map name prefix |

## Source map

- `p.mcdm.score.py`: `_cleanup@104`, `build_exclusion_mask@111`, `invert_raster@120`, `wlc_score@133`, `topsis_score@156`, `main@190`

## Documentation found in the project

<!-- source: p.mcdm.score.html -->

## DESCRIPTION

*p.mcdm.score* performs two-phase multi-criteria suitability scoring. Phase 1 applies hard binary exclusion masks (terrain hazard, permanent shadow). Phase 2 scores the remaining pixels by weighted linear combination (WLC) and/or TOPSIS.

### Phase 1 — Hard exclusion (binary masking)

Each exclusion mask (value 1 = excluded) is applied as a strict gate: masked pixels receive suitability = 0 regardless of the subsequent score and are not considered further.

### Phase 2a — Weighted Linear Combination (WLC)

Each criterion raster is first normalised to \[0, 1\] with direction-aware inversion (hazard rasters are inverted so that 0 = safe → 1 after inversion). The WLC score is then:

<div class="code">

    S_WLC = Σ wᵢ × norm(cᵢ)      subject to Σ wᵢ = 1

</div>

This is a standard weighted overlay following Golombek et al. (2003) and Turchinskaya & Slyuta (2024).

### Phase 2b — TOPSIS

If `method=topsis` or `method=both`, the module calls *r.mcda.topsis* (GRASS addon) to compute the TOPSIS closeness coefficient C<sub>i</sub>:

<div class="code">

    C_i = d_i^− / (d_i^+ + d_i^−)

</div>

where d<sub>i</sub><sup>+</sup> is the weighted Euclidean distance of pixel *i* from the positive ideal solution and d<sub>i</sub><sup>−</sup> is the distance from the negative ideal solution. C<sub>i</sub> ∈ \[0, 1\]; higher values indicate better performance.

## PARAMETERS

| Parameter       | Default                  | Description                                                       |
|-----------------|--------------------------|-------------------------------------------------------------------|
| slope           | —                        | Normalised slope hazard raster \[0=safe, 1=hazardous\]            |
| roughness       | —                        | Normalised roughness hazard raster                                |
| illumination    | —                        | Illumination fraction raster \[0=dark, 1=always lit\]             |
| earth_vis       | —                        | Earth visibility fraction raster                                  |
| science         | —                        | Science suitability raster \[0=low, 1=high\]                      |
| exclusion_masks | —                        | Comma-separated hard exclusion mask rasters (1=excluded)          |
| weights         | 0.25,0.15,0.20,0.15,0.25 | Criterion weights: slope,roughness,illumination,earth_vis,science |
| method          | both                     | Scoring method: wlc, topsis, or both                              |
| prefix          | suitability              | Output map name prefix                                            |

## OUTPUT MAPS

| Map                 | Description                                                      |
|---------------------|------------------------------------------------------------------|
| `<prefix>_wlc`      | WLC suitability score \[0–1\]                                    |
| `<prefix>_topsis`   | TOPSIS closeness coefficient \[0–1\] (if method includes topsis) |
| `<prefix>_combined` | Mean of WLC and TOPSIS (if method=both)                          |

## EXAMPLES

### Standard Luna-27 MCDM scoring (WLC + TOPSIS)

<div class="code">

    # Assuming prior p.landing stages have generated these rasters:
    # - slope_30m, roughness_rms, illum_fraction, earth_vis_fraction
    # - slope_composite_mask, illum_psr_mask (exclusion masks)

    p.mcdm.score slope=slope_30m roughness=roughness_rms \
                 illumination=illum_fraction earth_vis=earth_vis_fraction \
                 exclusion_masks=slope_composite_mask,illum_psr_mask \
                 weights=0.25,0.15,0.20,0.15,0.25 \
                 method=both prefix=suitability

    # View results
    r.univar map=suitability_wlc
    r.univar map=suitability_topsis
    r.univar map=suitability_combined

</div>

### Weighted Linear Combination (WLC) only (fast method)

<div class="code">

    # WLC is faster and more interpretable than TOPSIS
    p.mcdm.score slope=slope_30m roughness=roughness_rms \
                 illumination=illum_fraction earth_vis=earth_vis_fraction \
                 exclusion_masks=slope_composite_mask \
                 weights=0.25,0.15,0.20,0.15,0.25 \
                 method=wlc prefix=suitability_wlc

    # Check distribution
    r.univar map=suitability_wlc
    r.stats suitability_wlc columns=3 | tail -10

</div>

### TOPSIS only (prioritises trade-offs)

<div class="code">

    # TOPSIS identifies pixels with balanced scores (closer to ideal solution)
    p.mcdm.score slope=slope_30m roughness=roughness_rms \
                 illumination=illum_fraction earth_vis=earth_vis_fraction \
                 exclusion_masks=slope_composite_mask \
                 weights=0.25,0.15,0.20,0.15,0.25 \
                 method=topsis prefix=suitability_topsis

    # Compare with WLC
    d.mon start=wx
    d.rast map=suitability_wlc
    d.rast map=suitability_topsis

</div>

### Science-focused weighting (55% science, 45% engineering)

<div class="code">

    # Favour science targets over engineering constraints
    p.mcdm.score slope=slope_30m roughness=roughness_rms \
                 illumination=illum_fraction earth_vis=earth_vis_fraction \
                 science=volatile_ice_likelihood \
                 exclusion_masks=slope_composite_mask,illum_psr_mask \
                 weights=0.10,0.10,0.10,0.15,0.55 \
                 method=both prefix=suitability_science

    # Compare with default balanced weighting
    r.univar map=suitability_wlc
    r.univar map=suitability_science_wlc

</div>

### Multi-mission comparison with different weights

<div class="code">

    # Luna-27: balanced criteria
    p.mcdm.score slope=slope_30m roughness=roughness_rms \
                 illumination=illum_fraction earth_vis=earth_vis_fraction \
                 exclusion_masks=slope_composite_mask,illum_psr_mask \
                 weights=0.25,0.15,0.20,0.15,0.25 \
                 method=both prefix=suitability_luna27

    # Artemis: higher illumination/thermal priority
    p.mcdm.score slope=slope_30m roughness=roughness_rms \
                 illumination=illum_fraction earth_vis=earth_vis_fraction \
                 exclusion_masks=slope_composite_mask,illum_psr_mask \
                 weights=0.20,0.10,0.35,0.15,0.20 \
                 method=both prefix=suitability_artemis

    # Visualize comparison
    r.colors map=suitability_luna27_combined color=viridis
    d.mon start=wx
    d.rast map=suitability_luna27_combined
    d.rast map=suitability_artemis_combined

</div>

### Inspect hard exclusions and scored regions

<div class="code">

    # Show where hard exclusions eliminated candidates
    r.mapcalc "scored_region = if(isnull(suitability_combined), 0, 1)"
    r.mapcalc "excluded_region = if(isnull(suitability_combined), 1, 0)"

    # Count pixels by score band
    r.mapcalc "suitability_band = \
      if(suitability_combined >= 0.8, 5, \
      if(suitability_combined >= 0.6, 4, \
      if(suitability_combined >= 0.4, 3, \
      if(suitability_combined >= 0.2, 2, 1))))"

    r.stats -c suitability_band
    # Band 5 (0.8-1.0): excellent candidates
    # Band 4 (0.6-0.8): good candidates
    # Band 3 (0.4-0.6): fair candidates
    # Band 2 (0.2-0.4): marginal candidates
    # Band 1 (0.0-0.2): poor candidates

</div>

### Iterative refinement (manual weight adjustment)

<div class="code">

    # Try different weight combinations to explore sensitivity
    for w_science in 0.15 0.25 0.35 0.55; do
      w_other=$(echo "scale=2; (1.0 - $w_science) / 4" | bc)
      p.mcdm.score slope=slope_30m roughness=roughness_rms \
                   illumination=illum_fraction earth_vis=earth_vis_fraction \
                   weights=0.25,0.15,0.20,0.15,$w_science \
                   method=wlc prefix=suitability_science_${w_science}
      r.univar map=suitability_science_${w_science}_wlc
    done

</div>

## SEE ALSO

*[p.mcdm.weight](p.mcdm.weight.html), [p.rank](p.rank.html), [r.mcda.topsis](r.mcda.topsis.html)*

## REFERENCES

- Golombek, M.P. et al. (2003) Selection of the Mars Exploration Rover landing sites. *Journal of Geophysical Research: Planets* 108(E12), 8072. doi:[10.1029/2003JE002074](https://doi.org/10.1029/2003JE002074)
- Hwang, C.L. & Yoon, K. (1981) *Multiple Attribute Decision Making: Methods and Applications*. Springer. \[TOPSIS method\]
- Turchinskaya, O.I. & Slyuta, E.N. (2024) Landing site choice for Luna-27 mission in the Moon South Polar Region. *Acta Astronautica* 222, 346–358. doi:[10.1016/j.actaastro.2024.06.011](https://doi.org/10.1016/j.actaastro.2024.06.011)

## AUTHOR

Yann Chemin

<!-- source: p.mcdm.score.md -->

# p.mcdm.score — Two-phase MCDM suitability scoring for planetary landing sites

## DESCRIPTION

**p.mcdm.score** performs two-phase multi-criteria suitability scoring.
Phase 1 applies hard binary exclusion masks. Phase 2 scores remaining pixels
by weighted linear combination (WLC) and/or TOPSIS.

### Phase 1 — Hard exclusion (binary masking)

Masked pixels (value = 1) receive suitability = 0 regardless of subsequent
scoring and are excluded from all further analysis.

### Phase 2a — Weighted Linear Combination (WLC)

Each criterion raster is normalised to [0, 1] (hazard rasters are inverted
so that 0 = safe maps to 1 after normalisation). The WLC score is:

```
S_WLC = Σ wᵢ × norm(cᵢ)      where Σ wᵢ = 1
```

This follows the weighted overlay approach of Golombek et al. (2003) and
Turchinskaya & Slyuta (2024).

### Phase 2b — TOPSIS (Hwang & Yoon 1981)

TOPSIS closeness coefficient Cᵢ:

```
Cᵢ = dᵢ⁻ / (dᵢ⁺ + dᵢ⁻)
```

where dᵢ⁺ is the weighted Euclidean distance from the positive ideal
solution and dᵢ⁻ is the distance from the negative ideal solution.
Cᵢ ∈ [0, 1]; higher = better.

## PARAMETERS

| Parameter | Default | Description |
|-----------|---------|-------------|
| `slope` | — | Normalised slope hazard raster [0=safe, 1=hazardous] |
| `roughness` | — | Normalised roughness hazard raster |
| `illumination` | — | Illumination fraction raster [0=dark, 1=always lit] |
| `earth_vis` | — | Earth visibility fraction raster |
| `science` | — | Science suitability raster [0=low, 1=high] |
| `exclusion_masks` | — | Comma-separated hard exclusion mask rasters (1=excluded) |
| `weights` | `0.25,0.15,0.20,0.15,0.25` | Criterion weights: slope, roughness, illumination, earth_vis, science |
| `method` | `both` | Scoring method: `wlc`, `topsis`, or `both` |
| `prefix` | `suitability` | Output map name prefix |

## OUTPUT MAPS

| Map | Description |
|-----|-------------|
| `<prefix>_wlc` | WLC suitability score [0–1] |
| `<prefix>_topsis` | TOPSIS closeness coefficient [0–1] |
| `<prefix>_combined` | Mean of WLC and TOPSIS (if method=both) |

## EXAMPLES

### Standard Luna-27 MCDM scoring (WLC + TOPSIS)

```bash
# Assuming prior stages have generated these rasters:
# - slope_30m, roughness_rms, illum_fraction, earth_vis_fraction
# - slope_composite_mask, illum_psr_mask (exclusion masks)

p.mcdm.score slope=slope_30m roughness=roughness_rms \
             illumination=illum_fraction earth_vis=earth_vis_fraction \
             exclusion_masks=slope_composite_mask,illum_psr_mask \
             weights=0.25,0.15,0.20,0.15,0.25 \
             method=both prefix=suitability

# View results
r.univar map=suitability_wlc
r.univar map=suitability_topsis
r.univar map=suitability_combined
```

### Weighted Linear Combination (WLC) only (fast method)

```bash
# WLC is faster and more interpretable than TOPSIS
p.mcdm.score slope=slope_30m roughness=roughness_rms \
             illumination=illum_fraction earth_vis=earth_vis_fraction \
             exclusion_masks=slope_composite_mask \
             weights=0.25,0.15,0.20,0.15,0.25 \
             method=wlc prefix=suitability_wlc

# Check distribution
r.univar map=suitability_wlc
r.stats suitability_wlc columns=3 | tail -10
```

### TOPSIS only (prioritises trade-offs)

```bash
# TOPSIS identifies balanced scores (closer to ideal solution)
p.mcdm.score slope=slope_30m roughness=roughness_rms \
             illumination=illum_fraction earth_vis=earth_vis_fraction \
             exclusion_masks=slope_composite_mask \
             weights=0.25,0.15,0.20,0.15,0.25 \
             method=topsis prefix=suitability_topsis

# Compare with WLC
r.univar map=suitability_wlc
r.univar map=suitability_topsis
```

### Science-focused weighting (55% science priority)

```bash
# Favour science targets over engineering constraints
p.mcdm.score slope=slope_30m roughness=roughness_rms \
             illumination=illum_fraction earth_vis=earth_vis_fraction \
             science=volatile_ice_likelihood \
             weights=0.10,0.10,0.10,0.15,0.55 \
             method=both prefix=suitability_science

# Compare with default
r.univar map=suitability_wlc
r.univar map=suitability_science_wlc
```

### Multi-mission comparison with different weights

```bash
# Luna-27: balanced criteria
p.mcdm.score slope=slope_30m roughness=roughness_rms \
             illumination=illum_fraction earth_vis=earth_vis_fraction \
             weights=0.25,0.15,0.20,0.15,0.25 \
             method=both prefix=suitability_luna27

# Artemis: higher illumination priority
p.mcdm.score slope=slope_30m roughness=roughness_rms \
             illumination=illum_fraction earth_vis=earth_vis_fraction \
             weights=0.20,0.10,0.35,0.15,0.20 \
             method=both prefix=suitability_artemis

# Visualize comparison
d.mon start=wx
d.rast map=suitability_luna27_combined
d.rast map=suitability_artemis_combined
```

### Inspect hard exclusions and score bands

```bash
# Count pixels by score band
r.mapcalc "suitability_band = \
  if(suitability_combined >= 0.8, 5, \
  if(suitability_combined >= 0.6, 4, \
  if(suitability_combined >= 0.4, 3, \
  if(suitability_combined >= 0.2, 2, 1))))"

r.stats -c suitability_band
# Band 5 (0.8–1.0): excellent candidates
# Band 4 (0.6–0.8): good candidates
# Band 3 (0.4–0.6): fair candidates
# Band 2 (0.2–0.4): marginal candidates
# Band 1 (0.0–0.2): poor candidates
```

## SEE ALSO

*p.mcdm.weight*, *p.rank*, *r.mcda.topsis*

## REFERENCES

- Golombek, M.P. et al. (2003) Selection of the Mars Exploration Rover
  landing sites. *Journal of Geophysical Research: Planets* 108(E12), 8072.
  doi:10.1029/2003JE002074
- Hwang, C.L. & Yoon, K. (1981) *Multiple Attribute Decision Making: Methods
  and Applications*. Springer. [TOPSIS method]
- Turchinskaya, O.I. & Slyuta, E.N. (2024) Landing site choice for Luna-27
  mission in the Moon South Polar Region. *Acta Astronautica* 222, 346–358.
  doi:10.1016/j.actaastro.2024.06.011

## AUTHOR

Yann Chemin

