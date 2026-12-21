<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.terrain.ellipse*** - Sliding-window landing-ellipse suitability scan (slope metrics + AHP rating).

## KEYWORDS

[Planetary](Planetary.html), [Terrain Analysis](topic_Terrain_Analysis.html), [landing ellipse](keywords.html#landing%20ellipse), [AHP](keywords.html#AHP)

## SYNOPSIS

<div id="name">

**p.terrain.ellipse**  

</div>

**p.terrain.ellipse --help**  

<div id="synopsis">

**p.terrain.ellipse** **dem**=*name* \[**slope**=*name*\] \[**ellipse_major**=*float*\] \[**ellipse_minor**=*float*\] \[**scan_res**=*float*\] \[**slope_threshold_low**=*float*\] \[**slope_threshold_high**=*float*\] \[**weights**=*string*\] \[**prefix**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**dem**=*name* **\[required\]**  
Input DEM (metres)

Name of input raster map

**slope**=*name*  
Pre-computed slope raster (degrees) — computed if omitted

Name of input raster map

**ellipse_major**=*float*  
Landing ellipse major axis in metres

Default: *30000*

**ellipse_minor**=*float*  
Landing ellipse minor axis in metres

Default: *15000*

**scan_res**=*float*  
Working resolution for the window scan in metres

DEM is resampled to this resolution before the window scan. Choose so the minor axis spans 10-50 cells.

Default: *1000*

**slope_threshold_low**=*float*  
Low slope threshold for threshold ratio (degrees)

Default: *8.0*

**slope_threshold_high**=*float*  
High slope threshold for threshold ratio (degrees)

Default: *20.0*

**weights**=*string*  
AHP weights: mean,ratio_low,ratio_high,cv,moransI

From Liu et al. 2023 Table 2. Must sum to 1.

Default: *0.3632,0.3632,0.0767,0.1578,0.0391*

**prefix**=*string*  
Output map name prefix

Default: *ellipse*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#metrics-computed-per-window" class="toc">Metrics computed per window</a>
  - <a href="#overall-rating-q-(liu-et-al.-2023,-eq.-11)" class="toc">Overall rating Q (Liu et al. 2023, Eq. 11)</a>
  - <a href="#ahp-consistency-check-(liu-et-al.-2023,-eq.-9–10)" class="toc">AHP consistency check (Liu et al. 2023, Eq. 9–10)</a>
- <a href="#parameters" class="toc">PARAMETERS</a>
- <a href="#output-maps" class="toc">OUTPUT MAPS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

**p.terrain.ellipse** scans the DEM with a sliding window of landing-ellipse dimensions and computes the AHP-weighted overall rating Q (Liu et al. 2023, Eq. 11) for each window position. High-Q windows are exported as ranked vector polygons.

### <span id="metrics-computed-per-window">Metrics computed per window</span>

**1. Mean slope** — average slope in degrees. A lower mean satisfies the basic flat-terrain requirement for safe touchdown (Turchinskaya & Slyuta 2024).

**2. Threshold ratio** (Liu et al. 2023, Eq. 4) — fraction of pixels below a slope threshold:

<div class="code">

    S = p(<threshold) / P

</div>

where p(\<threshold) = count of pixels below the threshold, P = total pixels. Computed at two thresholds: low (default 8°) and high (default 20°).

**3. Coefficient of Variation** (Liu et al. 2023, Eq. 5):

<div class="code">

    Cv = σ / μ

</div>

**4. Moran's I** (Liu et al. 2023, Eq. 6–8):

<div class="code">

             n    ΣᵢΣⱼ wᵢⱼ zᵢ zⱼ
    I = ——— × ———————————————      wᵢⱼ = 1 (Queen adjacency), else 0
            S₀       Σᵢ zᵢ²

</div>

### <span id="overall-rating-q-(liu-et-al.-2023,-eq.-11)">Overall rating Q (Liu et al. 2023, Eq. 11)</span>

AHP-weighted combination of the five metrics (weights from Liu et al. 2023 Table 2, CR = 2.5% ≤ 10%):

<div class="code">

    Q = 0.3632 × Mean
      + 0.3632 × Ratio(8°)
      + 0.07667 × Ratio(20°)
      + 0.15782 × (1 − Cv)
      + 0.03912 × Moran'sI

</div>

Mean is normalised to 1 if mean slope \< 8°, else 0. Q ∈ \[0, 1\].

### <span id="ahp-consistency-check-(liu-et-al.-2023,-eq.-9–10)">AHP consistency check (Liu et al. 2023, Eq. 9–10)</span>

<div class="code">

    CI = (λmax − n) / (n − 1)
    CR = CI / RI(n)

</div>

For the 5-criterion matrix: λmax = 5.1127, CI = 0.02818, RI(5) = 1.12, CR = 2.5% (accepted, \< 10%).

## <span id="parameters">PARAMETERS</span>

| Parameter              | Default                              | Description                                           |
|------------------------|--------------------------------------|-------------------------------------------------------|
| `dem`                  | *required*                           | Input DEM (metres)                                    |
| `slope`                | —                                    | Pre-computed slope raster; computed if omitted        |
| `ellipse_major`        | 30000                                | Landing ellipse major axis (metres)                   |
| `ellipse_minor`        | 15000                                | Landing ellipse minor axis (metres)                   |
| `scan_res`             | 1000                                 | Working resolution for window scan (metres)           |
| `slope_threshold_low`  | 8.0                                  | Low slope threshold for Ratio (degrees)               |
| `slope_threshold_high` | 20.0                                 | High slope threshold for Ratio (degrees)              |
| `weights`              | `0.3632,0.3632,0.0767,0.1578,0.0391` | AHP weights: mean, ratio_low, ratio_high, cv, moransI |
| `prefix`               | `ellipse`                            | Output map name prefix                                |

## <span id="output-maps">OUTPUT MAPS</span>

| Map                   | Description                                                                 |
|-----------------------|-----------------------------------------------------------------------------|
| `<prefix>_Q`          | Overall rating Q raster \[0–1\]                                             |
| `<prefix>_candidates` | Vector polygons of candidate windows, attributed with Q and all sub-metrics |

## <span id="examples">EXAMPLES</span>

<div class="code">

    # Standard Luna-27 scan (30 × 15 km ellipse)
    p.terrain.ellipse dem=lola_5m ellipse_major=30000 ellipse_minor=15000 \
                      scan_res=500 prefix=luna27_ellipse

</div>

## <span id="notes">NOTES</span>

The default window stride is `min(major_axis, minor_axis) / 4` pixels; reducing it improves coverage at the cost of quadratically increasing computation time. The Q rating (Liu et al. 2023, Eq. 11) integrates slope mean, threshold ratio, roughness, and crater density with AHP-derived weights; supply a weight JSON from *p.mcdm.weight* via `weights=` to override the defaults.

## <span id="see-also">SEE ALSO</span>

*[p.terrain.slope](p.terrain.slope.html), [p.terrain.roughness](p.terrain.roughness.html), [p.mcdm.weight](p.mcdm.weight.html)*

## <span id="references">REFERENCES</span>

- Liu, H. et al. (2023) A New Blind Selection Approach for Lunar Landing Zones Based on Engineering Constraints Using Sliding Window. *Remote Sensing* 15, 3184. doi:10.3390/rs15123184 **Eq. 1–3** (slope), **Eq. 4** (threshold ratio), **Eq. 5** (CV), **Eq. 6–8** (Moran's I), **Eq. 9–10** (AHP CI/CR), **Eq. 11** (Q).
- Saaty, T.L. (1977) A scaling method for priorities in hierarchical structures. *Journal of Mathematical Psychology* 15(3), 234–281.
- Turchinskaya, O.I. & Slyuta, E.N. (2024) Landing site choice for Luna-27 mission in the Moon South Polar Region. *Acta Astronautica* 222, 346–358. doi:10.1016/j.actaastro.2024.06.011

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.terrain.ellipse source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.terrain.ellipse) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.terrain.ellipse))

Latest change: Sunday Jun 07 22:59:23 2026 in commit: 5742cda5d262f960bfa5dd6244853cd0d8ad2239

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
