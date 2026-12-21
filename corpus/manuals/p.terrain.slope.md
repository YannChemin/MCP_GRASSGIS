<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.terrain.slope*** - Multi-scale slope hazard maps for planetary landing.

## KEYWORDS

[Planetary](Planetary.html), [Terrain Analysis](topic_Terrain_Analysis.html), [slope](keywords.html#slope), [landing](keywords.html#landing)

## SYNOPSIS

<div id="name">

**p.terrain.slope**  

</div>

**p.terrain.slope --help**  

<div id="synopsis">

**p.terrain.slope** \[-**k**\] **dem**=*name* \[**scales**=*string*\] \[**thresholds**=*string*\] \[**prefix**=*string*\] \[**nprocs**=*integer*\] \[**memory**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-k**  
Keep per-scale resampled DEMs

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

**scales**=*string*  
Comma-separated analysis scales in metres

DEM is resampled to each scale before slope computation.

Default: *30,100,1000,10000*

**thresholds**=*string*  
Comma-separated slope thresholds in degrees (one per scale)

Pixels exceeding the threshold at each scale are excluded.

Default: *15,10,7,5*

**prefix**=*string*  
Output map name prefix

Default: *slope*

**nprocs**=*integer*  
OpenMP threads for r.slope.aspect

Default: *1*

**memory**=*integer*  
r.slope.aspect row-cache size in MB

Default: *300*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#slope-computation-(liu-et-al.-2023,-eq.-1–3)" class="toc">Slope computation (Liu et al. 2023, Eq. 1–3)</a>
  - <a href="#scale-rationale-(turchinskaya-&amp;-slyuta-2024)" class="toc">Scale rationale (Turchinskaya &amp; Slyuta 2024)</a>
- <a href="#parameters" class="toc">PARAMETERS</a>
- <a href="#flags" class="toc">FLAGS</a>
- <a href="#output-maps" class="toc">OUTPUT MAPS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#default-multi-scale-slope-analysis-(luna-27-thresholds)" class="toc">Default multi-scale slope analysis (Luna-27 thresholds)</a>
  - <a href="#single-scale-slope-at-30-m-(footpad-hazard)" class="toc">Single-scale slope at 30 m (footpad hazard)</a>
  - <a href="#strict-multi-scale-analysis-(heavier-lander-requirements)" class="toc">Strict multi-scale analysis (heavier lander requirements)</a>
  - <a href="#inspect-multi-scale-slope-variations" class="toc">Inspect multi-scale slope variations</a>
- <a href="#performance-and-hardware-tuning" class="toc">PERFORMANCE AND HARDWARE TUNING</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

**p.terrain.slope** computes terrain slope at multiple length scales relevant to planetary landing and generates a binary hazard exclusion mask at each scale, plus a composite worst-case mask.

At each scale the DEM is resampled with *r.resamp.stats* (average), slope is computed with *r.slope.aspect*, and pixels exceeding the threshold are flagged as excluded (mask = 1). The composite mask is 1 wherever any scale flags the pixel as dangerous.

### <span id="slope-computation-(liu-et-al.-2023,-eq.-1–3)">Slope computation (Liu et al. 2023, Eq. 1–3)</span>

Slope is computed from the standard finite-difference Horn (1981) formula:

<div class="code">

    dz/dx = [(c + 2f + i) − (a + 2d + g)] / (8 × L)
    dz/dy = [(g + 2h + i) − (a + 2b + c)] / (8 × L)
    S = arctan( sqrt( (dz/dx)² + (dz/dy)² ) )    [degrees]

</div>

where *a–i* are the elevations of the 3×3 neighbourhood (row-major, centre = *e*) and *L* is the pixel size in metres.

### <span id="scale-rationale-(turchinskaya-&-slyuta-2024)">Scale rationale (Turchinskaya & Slyuta 2024)</span>

Safe landing requires slopes \< 7–10° on the landing-ellipse scale and \< 15° on the footpad scale. Recommended defaults:

| Scale    | Threshold | Meaning               |
|----------|-----------|-----------------------|
| 30 m     | 15°       | Footpad hazard        |
| 100 m    | 10°       | Lander body clearance |
| 1000 m   | 7°        | Descent guidance      |
| 10 000 m | 5°        | Approach corridor     |

## <span id="parameters">PARAMETERS</span>

| Parameter    | Default             | Description                     |
|--------------|---------------------|---------------------------------|
| `dem`        | *required*          | Input DEM raster (metres)       |
| `scales`     | `30,100,1000,10000` | Analysis scales in metres       |
| `thresholds` | `15,10,7,5`         | Exclusion thresholds in degrees |
| `prefix`     | `slope`             | Output map name prefix          |

## <span id="flags">FLAGS</span>

| Flag | Description                          |
|------|--------------------------------------|
| `-k` | Keep per-scale resampled DEM rasters |

## <span id="output-maps">OUTPUT MAPS</span>

| Map                       | Contents                                |
|---------------------------|-----------------------------------------|
| `<prefix>_<scale>m`       | Slope in degrees at each scale          |
| `<prefix>_mask_<scale>m`  | Binary exclusion mask (1=hazardous)     |
| `<prefix>_composite_mask` | 1 where any scale exceeds its threshold |

## <span id="examples">EXAMPLES</span>

### <span id="default-multi-scale-slope-analysis-(luna-27-thresholds)">Default multi-scale slope analysis (Luna-27 thresholds)</span>

<div class="code">

    # Default: 30m/15°, 100m/10°, 1000m/7°, 10000m/5°
    p.terrain.slope dem=lola_5m prefix=slope

    # View generated maps
    g.list type=raster pattern="slope*"
    r.stats slope_30m columns=4 | head -20

</div>

### <span id="single-scale-slope-at-30-m-(footpad-hazard)">Single-scale slope at 30 m (footpad hazard)</span>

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

### <span id="strict-multi-scale-analysis-(heavier-lander-requirements)">Strict multi-scale analysis (heavier lander requirements)</span>

<div class="code">

    # More stringent slope criteria
    p.terrain.slope dem=lola_5m \
                   scales=30,100,1000,10000 \
                   thresholds=12,8,5,3 \
                   prefix=slope_strict

    # Compare with default
    r.stats -c slope_composite_mask
    r.stats -c slope_strict_composite_mask

</div>

### <span id="inspect-multi-scale-slope-variations">Inspect multi-scale slope variations</span>

<div class="code">

    # Run multi-scale analysis and keep resampled DEMs
    p.terrain.slope dem=lola_5m prefix=slope -k

    # Summary statistics per scale
    r.univar map=slope_30m
    r.univar map=slope_100m
    r.univar map=slope_1000m
    r.univar map=slope_10000m

    # Composite hazard: fraction of scales exceeding threshold
    r.mapcalc "hazard_fraction = (slope_mask_30m + slope_mask_100m + slope_mask_1000m + slope_mask_10000m) / 4.0"

</div>

## <span id="performance-and-hardware-tuning">PERFORMANCE AND HARDWARE TUNING</span>

| Parameter | Default | Effect                                                                                                          |
|-----------|---------|-----------------------------------------------------------------------------------------------------------------|
| `nprocs`  | `1`     | OpenMP threads for `r.slope.aspect` (one of the few core GRASS modules that scales with `nprocs`).              |
| `memory`  | `300`   | Row-cache size (MB) for `r.slope.aspect`. Raise on machines with plenty of RAM to reduce row I/O on large DEMs. |

Called via `p.landing`, both are forwarded from the orchestrator (mission JSON keys win if set).

<div class="code">

    # Laptop — defaults are sensible
    p.terrain.slope dem=lola_30m scales=30,100,1000 thresholds=15,10,5

    # 16-core workstation
    p.terrain.slope dem=lola_30m scales=30,100,1000 thresholds=15,10,5 \
        nprocs=16 memory=6000

</div>

## <span id="notes">NOTES</span>

Scales are computed independently and the composite exclusion mask is a logical OR: a pixel excluded at any single scale is excluded in the composite. Slope scales should bracket the landing-ellipse major axis and the individual footpad spacing. Very fine scales (\< 5× pixel size) may amplify DEM noise; apply *p.dem.prep* smoothing first.

## <span id="see-also">SEE ALSO</span>

*[p.terrain.roughness](p.terrain.roughness.html), [p.terrain.hazard](p.terrain.hazard.html), [p.terrain.ellipse](p.terrain.ellipse.html), [r.slope.aspect](https://grass.osgeo.org/grass-stable/manuals/r.slope.aspect.html)*

## <span id="references">REFERENCES</span>

- Horn, B.K.P. (1981) Hill shading and the reflectance map. *Proc. IEEE* 69(1), 14–47. doi:10.1109/PROC.1981.11918
- Liu, H. et al. (2023) A New Blind Selection Approach for Lunar Landing Zones Based on Engineering Constraints Using Sliding Window. *Remote Sensing* 15, 3184, **Eq. 1–3** (slope formula). doi:10.3390/rs15123184
- Turchinskaya, O.I. & Slyuta, E.N. (2024) Landing site choice for Luna-27 mission in the Moon South Polar Region. *Acta Astronautica* 222, 346–358. doi:10.1016/j.actaastro.2024.06.011

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.terrain.slope source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.terrain.slope) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.terrain.slope))

Latest change: Sunday Jun 07 22:59:23 2026 in commit: 5742cda5d262f960bfa5dd6244853cd0d8ad2239

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
