<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.mcdm.score*** - Two-phase MCDM suitability scoring for planetary landing sites.

## KEYWORDS

[Planetary](Planetary.html), [Decision Support](topic_Decision_Support.html), [MCDM](keywords.html#MCDM), [TOPSIS](keywords.html#TOPSIS), [landing](keywords.html#landing)

## SYNOPSIS

<div id="name">

**p.mcdm.score**  

</div>

**p.mcdm.score --help**  

<div id="synopsis">

**p.mcdm.score** \[**slope**=*name*\] \[**roughness**=*name*\] \[**illumination**=*name*\] \[**earth_vis**=*name*\] \[**orbiter_vis**=*name*\] \[**science**=*name*\] \[**exclusion_masks**=*string*\] \[**weights**=*string*\] \[**method**=*string*\] \[**prefix**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**--help**  
Print usage summary

**--verbose**  
Verbose module output

**--quiet**  
Quiet module output

**--ui**  
Force launching GUI dialog

</div>

<div id="parameters">

### Parameters:

**slope**=*name*  
Normalised slope hazard raster \[0=safe, 1=hazardous\]

Name of input raster map

**roughness**=*name*  
Normalised roughness hazard raster \[0=safe, 1=hazardous\]

Name of input raster map

**illumination**=*name*  
Illumination fraction raster \[0=dark, 1=always lit\]

Name of input raster map

**earth_vis**=*name*  
Earth visibility fraction raster \[0=never, 1=always\]

Name of input raster map

**orbiter_vis**=*name*  
Orbiter/relay contact fraction raster \[0=never, 1=always\]

Name of input raster map

**science**=*name*  
Science suitability raster \[0=low, 1=high\]

Name of input raster map

**exclusion_masks**=*string*  
Comma-separated hard exclusion mask rasters (1=excluded)

**weights**=*string*  
Criterion weights: slope,roughness,illumination,earth_vis,orbiter_vis,science

Must sum to 1.0. Missing criteria get weight 0. For backward compatibility a 5-element list (without orbiter_vis) is accepted; the 5th value is then taken as the science weight.

Default: *0.25,0.15,0.20,0.15,0.0,0.25*

**method**=*string*  
Scoring method

Options: *wlc, topsis, both*

Default: *both*

**prefix**=*string*  
Output map name prefix

Default: *suitability*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#phase-1-—-hard-exclusion-(binary-masking)" class="toc">Phase 1 — Hard exclusion (binary masking)</a>
  - <a href="#phase-2a-—-weighted-linear-combination-(wlc)" class="toc">Phase 2a — Weighted Linear Combination (WLC)</a>
  - <a href="#phase-2b-—-topsis-(hwang-&amp;-yoon-1981)" class="toc">Phase 2b — TOPSIS (Hwang &amp; Yoon 1981)</a>
- <a href="#parameters" class="toc">PARAMETERS</a>
- <a href="#output-maps" class="toc">OUTPUT MAPS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#standard-luna-27-mcdm-scoring-(wlc-+-topsis)" class="toc">Standard Luna-27 MCDM scoring (WLC + TOPSIS)</a>
  - <a href="#weighted-linear-combination-(wlc)-only-(fast-method)" class="toc">Weighted Linear Combination (WLC) only (fast method)</a>
  - <a href="#topsis-only-(prioritises-trade-offs)" class="toc">TOPSIS only (prioritises trade-offs)</a>
  - <a href="#science-focused-weighting-(55%-science-priority)" class="toc">Science-focused weighting (55% science priority)</a>
  - <a href="#multi-mission-comparison-with-different-weights" class="toc">Multi-mission comparison with different weights</a>
  - <a href="#inspect-hard-exclusions-and-score-bands" class="toc">Inspect hard exclusions and score bands</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

**p.mcdm.score** performs two-phase multi-criteria suitability scoring. Phase 1 applies hard binary exclusion masks. Phase 2 scores remaining pixels by weighted linear combination (WLC) and/or TOPSIS.

### <span id="phase-1-—-hard-exclusion-(binary-masking)">Phase 1 — Hard exclusion (binary masking)</span>

Masked pixels (value = 1) receive suitability = 0 regardless of subsequent scoring and are excluded from all further analysis.

### <span id="phase-2a-—-weighted-linear-combination-(wlc)">Phase 2a — Weighted Linear Combination (WLC)</span>

Each criterion raster is normalised to \[0, 1\] (hazard rasters are inverted so that 0 = safe maps to 1 after normalisation). The WLC score is:

<div class="code">

    S_WLC = Σ wᵢ × norm(cᵢ)      where Σ wᵢ = 1

</div>

This follows the weighted overlay approach of Golombek et al. (2003) and Turchinskaya & Slyuta (2024).

### <span id="phase-2b-—-topsis-(hwang-&-yoon-1981)">Phase 2b — TOPSIS (Hwang & Yoon 1981)</span>

TOPSIS closeness coefficient Cᵢ:

<div class="code">

    Cᵢ = dᵢ⁻ / (dᵢ⁺ + dᵢ⁻)

</div>

where dᵢ⁺ is the weighted Euclidean distance from the positive ideal solution and dᵢ⁻ is the distance from the negative ideal solution. Cᵢ ∈ \[0, 1\]; higher = better.

## <span id="parameters">PARAMETERS</span>

| Parameter         | Default                    | Description                                                           |
|-------------------|----------------------------|-----------------------------------------------------------------------|
| `slope`           | —                          | Normalised slope hazard raster \[0=safe, 1=hazardous\]                |
| `roughness`       | —                          | Normalised roughness hazard raster                                    |
| `illumination`    | —                          | Illumination fraction raster \[0=dark, 1=always lit\]                 |
| `earth_vis`       | —                          | Earth visibility fraction raster                                      |
| `science`         | —                          | Science suitability raster \[0=low, 1=high\]                          |
| `exclusion_masks` | —                          | Comma-separated hard exclusion mask rasters (1=excluded)              |
| `weights`         | `0.25,0.15,0.20,0.15,0.25` | Criterion weights: slope, roughness, illumination, earth_vis, science |
| `method`          | `both`                     | Scoring method: `wlc`, `topsis`, or `both`                            |
| `prefix`          | `suitability`              | Output map name prefix                                                |

## <span id="output-maps">OUTPUT MAPS</span>

| Map                 | Description                             |
|---------------------|-----------------------------------------|
| `<prefix>_wlc`      | WLC suitability score \[0–1\]           |
| `<prefix>_topsis`   | TOPSIS closeness coefficient \[0–1\]    |
| `<prefix>_combined` | Mean of WLC and TOPSIS (if method=both) |

## <span id="examples">EXAMPLES</span>

### <span id="standard-luna-27-mcdm-scoring-(wlc-+-topsis)">Standard Luna-27 MCDM scoring (WLC + TOPSIS)</span>

<div class="code">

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

</div>

### <span id="weighted-linear-combination-(wlc)-only-(fast-method)">Weighted Linear Combination (WLC) only (fast method)</span>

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

### <span id="topsis-only-(prioritises-trade-offs)">TOPSIS only (prioritises trade-offs)</span>

<div class="code">

    # TOPSIS identifies balanced scores (closer to ideal solution)
    p.mcdm.score slope=slope_30m roughness=roughness_rms \
                 illumination=illum_fraction earth_vis=earth_vis_fraction \
                 exclusion_masks=slope_composite_mask \
                 weights=0.25,0.15,0.20,0.15,0.25 \
                 method=topsis prefix=suitability_topsis

    # Compare with WLC
    r.univar map=suitability_wlc
    r.univar map=suitability_topsis

</div>

### <span id="science-focused-weighting-(55%-science-priority)">Science-focused weighting (55% science priority)</span>

<div class="code">

    # Favour science targets over engineering constraints
    p.mcdm.score slope=slope_30m roughness=roughness_rms \
                 illumination=illum_fraction earth_vis=earth_vis_fraction \
                 science=volatile_ice_likelihood \
                 weights=0.10,0.10,0.10,0.15,0.55 \
                 method=both prefix=suitability_science

    # Compare with default
    r.univar map=suitability_wlc
    r.univar map=suitability_science_wlc

</div>

### <span id="multi-mission-comparison-with-different-weights">Multi-mission comparison with different weights</span>

<div class="code">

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

</div>

### <span id="inspect-hard-exclusions-and-score-bands">Inspect hard exclusions and score bands</span>

<div class="code">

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

</div>

## <span id="notes">NOTES</span>

TOPSIS requires global ideal-best and ideal-worst distances, which are memory-intensive for large rasters; use `method=wlc` for quick pre-screening and switch to `method=topsis` for final analysis. Hard-exclusion masks (Phase 1) are applied before normalisation: masked pixels receive suitability = 0 and do not affect the global min/max used for Phase 2 normalisation.

## <span id="see-also">SEE ALSO</span>

*[p.mcdm.weight](p.mcdm.weight.html), [p.rank](p.rank.html), [r.mcda.topsis](https://grass.osgeo.org/grass-stable/manuals/addons/r.mcda.topsis.html)*

## <span id="references">REFERENCES</span>

- Golombek, M.P. et al. (2003) Selection of the Mars Exploration Rover landing sites. *Journal of Geophysical Research: Planets* 108(E12), 8072. doi:10.1029/2003JE002074
- Hwang, C.L. & Yoon, K. (1981) *Multiple Attribute Decision Making: Methods and Applications*. Springer. \[TOPSIS method\]
- Turchinskaya, O.I. & Slyuta, E.N. (2024) Landing site choice for Luna-27 mission in the Moon South Polar Region. *Acta Astronautica* 222, 346–358. doi:10.1016/j.actaastro.2024.06.011

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.mcdm.score source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.mcdm.score) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.mcdm.score))

Latest change: Sunday Jun 07 22:59:23 2026 in commit: 5742cda5d262f960bfa5dd6244853cd0d8ad2239

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
