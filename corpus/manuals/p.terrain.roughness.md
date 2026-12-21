<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.terrain.roughness*** - Sliding-window roughness metrics for planetary landing (RMS, CV, Moran's I).

## KEYWORDS

[Planetary](Planetary.html), [Terrain Analysis](topic_Terrain_Analysis.html), [roughness](keywords.html#roughness), [landing](keywords.html#landing)

## SYNOPSIS

<div id="name">

**p.terrain.roughness**  

</div>

**p.terrain.roughness --help**  

<div id="synopsis">

**p.terrain.roughness** **dem**=*name* \[**slope**=*name*\] \[**window**=*integer*\] \[**threshold**=*float*\] \[**prefix**=*string*\] \[**nprocs**=*integer*\] \[**memory**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Input DEM raster (metres)

Name of input raster map

**slope**=*name*  
Pre-computed slope raster (degrees) — computed from dem if omitted

Name of input raster map

**window**=*integer*  
Analysis window size in pixels (odd number)

Should approximate the landing ellipse minor axis at DEM resolution.

Default: *11*

**threshold**=*float*  
RMS roughness threshold in metres for exclusion mask

Default: *0.5*

**prefix**=*string*  
Output map name prefix

Default: *roughness*

**nprocs**=*integer*  
OpenMP threads for r.slope.aspect / r.neighbors

Default: *1*

**memory**=*integer*  
Row-cache size in MB for r.slope.aspect / r.neighbors

Default: *300*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#rms-roughness" class="toc">RMS roughness</a>
  - <a href="#coefficient-of-variation-(liu-et-al.-2023,-eq.-5)" class="toc">Coefficient of Variation (Liu et al. 2023, Eq. 5)</a>
  - <a href="#moran&#39;s-i-(liu-et-al.-2023,-eq.-6–8)" class="toc">Moran's I (Liu et al. 2023, Eq. 6–8)</a>
- <a href="#parameters" class="toc">PARAMETERS</a>
- <a href="#output-maps" class="toc">OUTPUT MAPS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#performance-and-hardware-tuning" class="toc">PERFORMANCE AND HARDWARE TUNING</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

**p.terrain.roughness** computes three complementary roughness metrics in a sliding window: RMS plane-detrended roughness, coefficient of variation of slope (CV), and Moran's I spatial autocorrelation. All three are used in *p.terrain.ellipse* to evaluate landing-zone suitability.

### <span id="rms-roughness">RMS roughness</span>

Root-mean-square of plane-detrended elevation residuals within the window. Computed via *r.neighbors*: residual = elevation − neighbourhood mean, RMS = sqrt(mean(residuals²)).

### <span id="coefficient-of-variation-(liu-et-al.-2023,-eq.-5)">Coefficient of Variation (Liu et al. 2023, Eq. 5)</span>

CV quantifies dispersion of slope values within the window:

<div class="code">

    Cv = σ / μ

</div>

where σ is the standard deviation and μ the mean slope in the window. A lower Cv indicates more spatially uniform terrain. Liu et al. (2023) note that binarising slope at **8°** before computing Cv gives a more uniformly distributed index than using 20° as a threshold.

### <span id="moran's-i-(liu-et-al.-2023,-eq.-6–8)">Moran's I (Liu et al. 2023, Eq. 6–8)</span>

Moran's I measures spatial clustering of low-slope pixels:

<div class="code">

             n    ΣᵢΣⱼ wᵢⱼ zᵢ zⱼ
    I = ——— × ———————————————
            S₀       Σᵢ zᵢ²

    S₀ = ΣᵢΣⱼ wᵢⱼ

    wᵢⱼ = 1  if pixels i and j share an edge or vertex (Queen proximity)
    wᵢⱼ = 0  otherwise

</div>

where zᵢ = xᵢ − X̄ (deviation from window mean slope). I ∈ \[−1, +1\]; values near +1 indicate strong clustering of safe (flat) terrain.

## <span id="parameters">PARAMETERS</span>

| Parameter   | Default     | Description                                             |
|-------------|-------------|---------------------------------------------------------|
| `dem`       | *required*  | Input DEM raster (metres)                               |
| `slope`     | —           | Pre-computed slope raster; computed from dem if omitted |
| `window`    | 11          | Analysis window size in pixels (must be odd)            |
| `threshold` | 0.5         | RMS roughness threshold in metres for exclusion mask    |
| `prefix`    | `roughness` | Output map name prefix                                  |

## <span id="output-maps">OUTPUT MAPS</span>

| Map                 | Description                                       |
|---------------------|---------------------------------------------------|
| `<prefix>_rms`      | RMS plane-detrended roughness (metres)            |
| `<prefix>_cv`       | Coefficient of variation of slope (dimensionless) |
| `<prefix>_morans_i` | Moran's I spatial autocorrelation (−1 to +1)      |
| `<prefix>_mask`     | Binary exclusion mask (1 = RMS above threshold)   |

## <span id="examples">EXAMPLES</span>

<div class="code">

    p.terrain.roughness dem=lola_5m prefix=roughness window=21 threshold=0.3

</div>

## <span id="performance-and-hardware-tuning">PERFORMANCE AND HARDWARE TUNING</span>

| Parameter | Default | Effect                                                                                                                                               |
|-----------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| `nprocs`  | `1`     | OpenMP threads for the many `r.slope.aspect` / `r.neighbors` calls inside the module (RMS roughness, CV of slope, Moran's I — eight calls in total). |
| `memory`  | `300`   | Row-cache size (MB) for the same calls.                                                                                                              |

Forwarded automatically when called via `p.landing`.

<div class="code">

    # Laptop
    p.terrain.roughness dem=lola_30m window=11 prefix=roughness

    # 16-core workstation
    p.terrain.roughness dem=lola_30m window=11 prefix=roughness \
        nprocs=16 memory=6000

</div>

## <span id="notes">NOTES</span>

RMS roughness window size should be at least 3× the expected landing-leg span to capture topography at the relevant scale (e.g. a 7-pixel window at 0.5 m/px for a 2 m leg-span lander). Moran's I is computed using a first-order queen contiguity weight matrix; values near +1 indicate spatially clustered roughness (ridge/valley terrain).

## <span id="see-also">SEE ALSO</span>

*[p.terrain.slope](p.terrain.slope.html), [p.terrain.ellipse](p.terrain.ellipse.html), [r.neighbors](https://grass.osgeo.org/grass-stable/manuals/r.neighbors.html), [r.roughness.vector](https://grass.osgeo.org/grass-stable/manuals/addons/r.roughness.vector.html)*

## <span id="references">REFERENCES</span>

- Liu, H. et al. (2023) A New Blind Selection Approach for Lunar Landing Zones Based on Engineering Constraints Using Sliding Window. *Remote Sensing* 15, 3184, **Eq. 5** (CV), **Eq. 6–8** (Moran's I). doi:10.3390/rs15123184
- Moran, P.A.P. (1950) Notes on continuous stochastic phenomena. *Biometrika* 37(1–2), 17–23. \[original Moran's I definition\]

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.terrain.roughness source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.terrain.roughness) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.terrain.roughness))

Latest change: Sunday Jun 07 22:59:23 2026 in commit: 5742cda5d262f960bfa5dd6244853cd0d8ad2239

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
