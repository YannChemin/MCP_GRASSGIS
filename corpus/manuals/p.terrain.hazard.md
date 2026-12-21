<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.terrain.hazard*** - Composite terrain hazard map for planetary landing sites.

## KEYWORDS

[Planetary](Planetary.html), [Terrain Analysis](topic_Terrain_Analysis.html), [hazard](keywords.html#hazard), [landing](keywords.html#landing)

## SYNOPSIS

<div id="name">

**p.terrain.hazard**  

</div>

**p.terrain.hazard --help**  

<div id="synopsis">

**p.terrain.hazard** **dem**=*name* \[**slope**=*name*\] \[**roughness**=*name*\] \[**craters**=*name*\] \[**weights**=*string*\] \[**slope_max**=*float*\] \[**roughness_max**=*float*\] \[**prefix**=*string*\] \[**nprocs**=*integer*\] \[**memory**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Pre-computed slope raster (degrees) — computed if omitted

Name of input raster map

**roughness**=*name*  
Pre-computed RMS roughness raster (metres) — computed if omitted

Name of input raster map

**craters**=*name*  
Crater density raster — included if provided

Name of input raster map

**weights**=*string*  
Comma-separated criterion weights: slope,roughness,relief,craters,curvature

Default: *0.40,0.25,0.15,0.10,0.10*

**slope_max**=*float*  
Hard slope exclusion threshold (degrees)

Default: *15.0*

**roughness_max**=*float*  
Hard roughness exclusion threshold (metres RMS)

Default: *1.0*

**prefix**=*string*  
Output map name prefix

Default: *hazard*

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
  - <a href="#composite-hazard-formula" class="toc">Composite hazard formula</a>
  - <a href="#hard-exclusion-mask" class="toc">Hard exclusion mask</a>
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

**p.terrain.hazard** combines slope, roughness, local relief, crater density, and profile curvature into a single normalised composite hazard score \[0, 1\] and a hard binary exclusion mask. It is the summary terrain layer that feeds into *p.mcdm.score*.

### <span id="composite-hazard-formula">Composite hazard formula</span>

Each criterion is normalised to \[0, 1\] (0 = safe, 1 = hazardous) and combined with a weighted linear combination:

<div class="code">

    H = w_slope  × norm(slope)
      + w_rough  × norm(roughness_rms)
      + w_relief × norm(local_relief)
      + w_crater × norm(crater_density)
      + w_curv   × norm(|profile_curvature|)

</div>

where Σwᵢ = 1. Default weights (0.40, 0.25, 0.15, 0.10, 0.10) reflect the relative importance of slope and roughness (Golombek et al. 2003; Turchinskaya & Slyuta 2024).

### <span id="hard-exclusion-mask">Hard exclusion mask</span>

Pixels exceeding the slope threshold (default 15°) or roughness threshold (default 1.0 m RMS) are hard-excluded (mask = 1) regardless of score.

## <span id="parameters">PARAMETERS</span>

| Parameter       | Default                    | Description                                                     |
|-----------------|----------------------------|-----------------------------------------------------------------|
| `dem`           | *required*                 | Input DEM raster (metres)                                       |
| `slope`         | —                          | Pre-computed slope raster; computed if omitted                  |
| `roughness`     | —                          | Pre-computed RMS roughness raster; computed if omitted          |
| `craters`       | —                          | Crater density raster; included if provided                     |
| `weights`       | `0.40,0.25,0.15,0.10,0.10` | Criterion weights: slope, roughness, relief, craters, curvature |
| `slope_max`     | 15.0                       | Hard slope exclusion threshold (degrees)                        |
| `roughness_max` | 1.0                        | Hard roughness exclusion threshold (metres RMS)                 |
| `prefix`        | `hazard`                   | Output map name prefix                                          |

## <span id="output-maps">OUTPUT MAPS</span>

| Map              | Description                             |
|------------------|-----------------------------------------|
| `<prefix>_score` | Composite hazard score \[0–1\]          |
| `<prefix>_mask`  | Hard binary exclusion mask (1=excluded) |

## <span id="examples">EXAMPLES</span>

<div class="code">

    p.terrain.hazard dem=lola_5m slope=slope_30m roughness=roughness_rms \
                     prefix=hazard

</div>

## <span id="performance-and-hardware-tuning">PERFORMANCE AND HARDWARE TUNING</span>

| Parameter | Default | Effect                                                                  |
|-----------|---------|-------------------------------------------------------------------------|
| `nprocs`  | `1`     | OpenMP threads for the internal `r.slope.aspect` / `r.neighbors` calls. |
| `memory`  | `300`   | Row-cache size (MB) for the same calls.                                 |

Forwarded automatically when called via `p.landing`.

<div class="code">

    # Laptop
    p.terrain.hazard dem=lola_30m prefix=hazard

    # 16-core workstation
    p.terrain.hazard dem=lola_30m prefix=hazard nprocs=16 memory=6000

</div>

## <span id="notes">NOTES</span>

Default weights (slope 0.40, roughness 0.30, relief 0.10, crater density 0.10, curvature 0.10) reflect a conservative safety-first strategy. For science-driven landing (e.g. boulder-rich outcrops) consider reducing the slope weight and increasing the crater-density weight. The binary exclusion mask uses a hard threshold (default 0.60) on the composite hazard score.

## <span id="see-also">SEE ALSO</span>

*[p.terrain.slope](p.terrain.slope.html), [p.terrain.roughness](p.terrain.roughness.html), [p.mcdm.score](p.mcdm.score.html), [r.param.scale](https://grass.osgeo.org/grass-stable/manuals/addons/r.param.scale.html)*

## <span id="references">REFERENCES</span>

- Golombek, M.P. et al. (2003) Selection of the Mars Exploration Rover landing sites. *Journal of Geophysical Research: Planets* 108(E12), 8072. doi:10.1029/2003JE002074
- Turchinskaya, O.I. & Slyuta, E.N. (2024) Landing site choice for Luna-27 mission in the Moon South Polar Region. *Acta Astronautica* 222, 346–358. doi:10.1016/j.actaastro.2024.06.011

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.terrain.hazard source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.terrain.hazard) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.terrain.hazard))

Latest change: Sunday Jun 07 22:59:23 2026 in commit: 5742cda5d262f960bfa5dd6244853cd0d8ad2239

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
