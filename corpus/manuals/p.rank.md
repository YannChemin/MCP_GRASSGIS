<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.rank*** - Rank candidate landing sites and quantify weight-sensitivity uncertainty.

## KEYWORDS

[Planetary](Planetary.html), [Decision Support](topic_Decision_Support.html), [ranking](keywords.html#ranking), [uncertainty](keywords.html#uncertainty), [landing](keywords.html#landing)

## SYNOPSIS

<div id="name">

**p.rank**  

</div>

**p.rank --help**  

<div id="synopsis">

**p.rank** **suitability**=*name* \[**criteria**=*string*\] \[**min_area_km2**=*float*\] \[**top_percentile**=*float*\] \[**n_candidates**=*integer*\] \[**mc_samples**=*integer*\] \[**prefix**=*string*\] \[**report**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**--overwrite**  
Allow output files to overwrite existing files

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

**suitability**=*name* **\[required\]**  
Final suitability raster \[0=unsuitable, 1=best\]

Name of input raster map

**criteria**=*string*  
Comma-separated criterion rasters (for per-site diagnostic statistics)

**min_area_km2**=*float*  
Minimum candidate region area in km²

Default: *50.0*

**top_percentile**=*float*  
Suitability percentile threshold to extract candidates

Default: *85.0*

**n_candidates**=*integer*  
Maximum number of candidates to report

Default: *10*

**mc_samples**=*integer*  
Monte Carlo weight perturbation samples for sensitivity

Default: *200*

**prefix**=*string*  
Output map name prefix

Default: *rank*

**report**=*name*  
Output JSON report filename

Name for output file

Default: *landing_ranking_report.json*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#candidate-extraction" class="toc">Candidate extraction</a>
  - <a href="#monte-carlo-sensitivity-analysis" class="toc">Monte Carlo sensitivity analysis</a>
- <a href="#parameters" class="toc">PARAMETERS</a>
- <a href="#output" class="toc">OUTPUT</a>
  - <a href="#graceful-failure-when-no-candidates-meet-the-threshold" class="toc">Graceful failure when no candidates meet the threshold</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#standard-luna-27-candidate-extraction-and-ranking" class="toc">Standard Luna-27 candidate extraction and ranking</a>
  - <a href="#high-precision-sensitivity-analysis-(1000-mc-samples)" class="toc">High-precision sensitivity analysis (1000 MC samples)</a>
  - <a href="#relaxed-candidate-extraction-(90th-percentile,-larger-pool)" class="toc">Relaxed candidate extraction (90th percentile, larger pool)</a>
  - <a href="#strict-candidate-extraction-(top-3-finalists-only)" class="toc">Strict candidate extraction (top 3 finalists only)</a>
  - <a href="#visualize-candidates-and-their-robustness" class="toc">Visualize candidates and their robustness</a>
  - <a href="#interpret-monte-carlo-sensitivity-report" class="toc">Interpret Monte Carlo sensitivity report</a>
  - <a href="#multi-mission-candidate-comparison" class="toc">Multi-mission candidate comparison</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

**p.rank** extracts top candidate landing sites from a suitability map, ranks them by composite score, runs Monte Carlo weight sensitivity analysis, and produces a ranked vector map and a JSON report.

### <span id="candidate-extraction">Candidate extraction</span>

1.  Suitability is thresholded at the `top_percentile` (default 85th) computed over non-zero pixels only.
2.  Pixels above the threshold are binarised to 1; others become NULL.
3.  *r.clump* labels connected regions. Regions smaller than `min_area_km2` (default 50 km²) are discarded.
4.  Zonal statistics (mean suitability, area, per-criterion means) are computed with *r.univar*.
5.  Regions are ranked 1 (best) to N by mean suitability.

### <span id="monte-carlo-sensitivity-analysis">Monte Carlo sensitivity analysis</span>

For each of `mc_samples` iterations:

1.  Criterion weights are randomly perturbed with Dirichlet noise, re-normalised to sum to 1.
2.  Each candidate's composite score is recomputed as the weighted mean of its per-criterion zonal averages.
3.  Candidates are re-ranked.

The report records the fraction of MC runs in which each candidate ranks first (robustness) and the standard deviation of its rank (sensitivity).

## <span id="parameters">PARAMETERS</span>

| Parameter        | Default                       | Description                                               |
|------------------|-------------------------------|-----------------------------------------------------------|
| `suitability`    | *required*                    | Final suitability raster \[0–1\]                          |
| `criteria`       | —                             | Comma-separated criterion rasters for per-site statistics |
| `min_area_km2`   | 50.0                          | Minimum candidate region area in km²                      |
| `top_percentile` | 85.0                          | Suitability percentile threshold                          |
| `n_candidates`   | 10                            | Maximum number of candidates to report                    |
| `mc_samples`     | 200                           | Monte Carlo weight perturbation samples                   |
| `prefix`         | `rank`                        | Output map name prefix                                    |
| `report`         | `landing_ranking_report.json` | Output JSON report filename                               |

## <span id="output">OUTPUT</span>

| Output                   | Description                                                                           |
|--------------------------|---------------------------------------------------------------------------------------|
| `<prefix>_candidates`    | Raster map of candidates labelled by rank                                             |
| `<prefix>_ranked_vector` | Vector polygons with rank, area, mean suitability, per-criterion means, MC robustness |
| report JSON              | Machine-readable ranking and sensitivity results                                      |

### <span id="graceful-failure-when-no-candidates-meet-the-threshold">Graceful failure when no candidates meet the threshold</span>

When the area filter rejects every clump (a common situation with very strict `top_percentile` or large `min_area_km2`), p.rank **does not abort**. It emits a warning, exits 0, and writes a diagnostic JSON report containing the largest contiguous region found, e.g.:

<div class="code">

    {
      "n_candidates_found": 0,
      "status": "no_candidates_above_threshold",
      "threshold_percentile": 85.0,
      "threshold_value": 0.5874,
      "min_area_km2": 353.43,
      "largest_candidate": {
        "clump_cat": 42,
        "area_km2": 12.7,
        "n_clumps": 318
      },
      "candidates": []
    }

</div>

This lets a pipeline (e.g. p.landing) record the failure cleanly and suggests how to tune parameters. If the suitability map has no clumps at all above the threshold, `largest_candidate.area_km2` is `0`.

## <span id="examples">EXAMPLES</span>

### <span id="standard-luna-27-candidate-extraction-and-ranking">Standard Luna-27 candidate extraction and ranking</span>

<div class="code">

    # Extract top 5 candidates using 85th percentile, 500 MC iterations
    p.rank suitability=suitability_combined \
           criteria=slope_30m,roughness_rms,illum_fraction,earth_vis_fraction \
           min_area_km2=50 top_percentile=85 n_candidates=5 \
           mc_samples=500 prefix=rank report=luna27_ranking.json

    # View results
    jq '.candidates[0]' luna27_ranking.json
    r.univar map=rank_candidates

</div>

### <span id="high-precision-sensitivity-analysis-(1000-mc-samples)">High-precision sensitivity analysis (1000 MC samples)</span>

<div class="code">

    # More MC iterations for robust estimates
    p.rank suitability=suitability_combined \
           criteria=slope_30m,roughness_rms,illum_fraction,earth_vis_fraction \
           min_area_km2=50 top_percentile=85 n_candidates=5 \
           mc_samples=1000 prefix=rank_robust report=landing_robust.json

    # Check ranking stability
    jq '.candidates[] | {rank, robustness}' landing_robust.json

</div>

### <span id="relaxed-candidate-extraction-(90th-percentile,-larger-pool)">Relaxed candidate extraction (90th percentile, larger pool)</span>

<div class="code">

    # Extract more candidates with looser threshold
    p.rank suitability=suitability_combined \
           criteria=slope_30m,roughness_rms,illum_fraction,earth_vis_fraction \
           min_area_km2=20 top_percentile=90 n_candidates=10 \
           mc_samples=500 prefix=rank_relaxed report=candidates_relaxed.json

</div>

### <span id="strict-candidate-extraction-(top-3-finalists-only)">Strict candidate extraction (top 3 finalists only)</span>

<div class="code">

    # Extract only very best candidates
    p.rank suitability=suitability_combined \
           criteria=slope_30m,roughness_rms,illum_fraction,earth_vis_fraction \
           min_area_km2=100 top_percentile=75 n_candidates=3 \
           mc_samples=500 prefix=rank_strict report=top3_candidates.json

    # View top finalists
    jq '.candidates[] | select(.robustness > 0.8)' top3_candidates.json

</div>

### <span id="visualize-candidates-and-their-robustness">Visualize candidates and their robustness</span>

<div class="code">

    # Display candidates coloured by rank
    d.mon start=wx
    d.rast map=suitability_combined
    d.vect map=rank_ranked_vector attribute=rank_position

    # Export for GIS analysis
    v.out.ogr input=rank_ranked_vector output=candidates.gpkg format=GPKG

</div>

### <span id="interpret-monte-carlo-sensitivity-report">Interpret Monte Carlo sensitivity report</span>

<div class="code">

    # View overall report structure
    jq '.' luna27_ranking.json | head -30

    # Extract robustness: fraction of MC runs where candidate ranked 1st
    # robustness > 0.8 = stable, insensitive to weight changes
    # robustness < 0.3 = sensitive, ranking depends on weight assumptions

    jq '.candidates[] | {rank, robustness, mean_suitability}' luna27_ranking.json

    # Top candidate's component scores
    jq '.candidates[0] | {terrain_score, illumination_score, visibility_score, science_score}' luna27_ranking.json

</div>

### <span id="multi-mission-candidate-comparison">Multi-mission candidate comparison</span>

<div class="code">

    # Luna-27 ranking
    p.rank suitability=suitability_luna27 \
           criteria=slope_30m,roughness_rms,illum_fraction,earth_vis_fraction \
           n_candidates=5 mc_samples=500 prefix=rank_luna27 report=luna27_ranking.json

    # Artemis ranking
    p.rank suitability=suitability_artemis \
           criteria=slope_30m,roughness_rms,illum_fraction,earth_vis_fraction \
           n_candidates=5 mc_samples=500 prefix=rank_artemis report=artemis_ranking.json

    # Compare top 3 candidates
    jq '.candidates[0:3]' luna27_ranking.json
    jq '.candidates[0:3]' artemis_ranking.json

</div>

## <span id="notes">NOTES</span>

The Monte Carlo weight-perturbation analysis draws weights from a Dirichlet distribution centred on the input weights with concentration parameter controlled by `mc_sigma`. The reported rank-1 probability is the fraction of Monte Carlo trials in which a candidate remains the top-ranked site — a direct measure of ranking robustness to weight uncertainty.

## <span id="see-also">SEE ALSO</span>

*[p.mcdm.score](p.mcdm.score.html), [r.clump](https://grass.osgeo.org/grass-stable/manuals/r.clump.html), [r.univar](https://grass.osgeo.org/grass-stable/manuals/r.univar.html)*

## <span id="references">REFERENCES</span>

- Golombek, M.P. et al. (2003) Selection of the Mars Exploration Rover landing sites. *Journal of Geophysical Research: Planets* 108(E12), 8072. doi:10.1029/2003JE002074 *(multi-criteria ranking methodology)*
- Turchinskaya, O.I. & Slyuta, E.N. (2024) Landing site choice for Luna-27 mission in the Moon South Polar Region. *Acta Astronautica* 222, 346–358. doi:10.1016/j.actaastro.2024.06.011 *(priority 1–5 ranking of five sites)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.rank source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.rank) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.rank))

Latest change: Sunday Jun 07 22:59:23 2026 in commit: 5742cda5d262f960bfa5dd6244853cd0d8ad2239

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
