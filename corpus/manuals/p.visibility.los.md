<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.visibility.los*** - Horizon masking angle map and LOS to base/relay stations.

## KEYWORDS

[Planetary](Planetary.html), [Visibility](topic_Visibility.html), [horizon](keywords.html#horizon), [LOS](keywords.html#LOS), [landing](keywords.html#landing)

## SYNOPSIS

<div id="name">

**p.visibility.los**  

</div>

**p.visibility.los --help**  

<div id="synopsis">

**p.visibility.los** **dem**=*name* \[**body**=*name*\] \[**directions**=*integer*\] \[**sites**=*string*\] \[**observer_elev**=*float*\] \[**target_elev**=*float*\] \[**max_distance**=*float*\] \[**scan_res**=*float*\] \[**prefix**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**body**=*name*  
Body descriptor JSON file (used for curvature correction)

Name of input file

**directions**=*integer*  
Number of horizon directions (evenly spaced 0-360°)

Default: *16*

**sites**=*string*  
Base/relay site coordinates as lon,lat pairs separated by semicolons

e.g. "0.0,-89.5;15.0,-81.0" for two sites. Leave empty to skip viewshed.

**observer_elev**=*float*  
Observer (lander/rover) height above ground in metres

Default: *2.0*

**target_elev**=*float*  
Target (relay antenna) height above ground in metres

Default: *10.0*

**max_distance**=*float*  
Maximum LOS search distance in metres (0 = unlimited)

Default: *0*

**scan_res**=*float*  
Resolution for horizon computation in metres (0 = native DEM resolution)

Coarsen to e.g. 30 or 100 m to speed up r.horizon on large DEMs.

Default: *0*

**prefix**=*string*  
Output map name prefix

Default: *los*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#horizon-map" class="toc">Horizon map</a>
  - <a href="#los-viewshed" class="toc">LOS viewshed</a>
- <a href="#parameters" class="toc">PARAMETERS</a>
- <a href="#output-maps" class="toc">OUTPUT MAPS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#performance" class="toc">PERFORMANCE</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

**p.visibility.los** computes the maximum terrain horizon elevation angle map and the line-of-sight (LOS) viewshed to one or more base/relay stations.

### <span id="horizon-map">Horizon map</span>

*r.horizon* is called in step mode for `directions` evenly-spaced azimuths. The output `<prefix>_horizon_max` is the maximum horizon elevation across all directions — a proxy for sky blockage. Low values indicate good locations for solar panels and antennas.

### <span id="los-viewshed">LOS viewshed</span>

For each site in `sites=`, *r.viewshed* computes the binary visibility raster. A multi-site coverage map counts how many sites are simultaneously visible from each pixel.

## <span id="parameters">PARAMETERS</span>

| Parameter       | Default    | Description                                                 |
|-----------------|------------|-------------------------------------------------------------|
| `dem`           | *required* | Input DEM raster (metres)                                   |
| `body`          | —          | Body descriptor JSON (for curvature correction)             |
| `directions`    | 16         | Number of horizon directions (evenly spaced 0–360°)         |
| `sites`         | —          | Base/relay sites as `lon,lat` pairs separated by semicolons |
| `observer_elev` | 2.0        | Observer (lander/rover) height above ground (metres)        |
| `target_elev`   | 10.0       | Target (relay antenna) height above ground (metres)         |
| `max_distance`  | 0          | Maximum LOS search distance in metres (0 = unlimited)       |
| `scan_res`      | 0          | Working resolution for horizon computation (0 = native DEM) |
| `prefix`        | `los`      | Output map name prefix                                      |

## <span id="output-maps">OUTPUT MAPS</span>

| Map                     | Description                                           |
|-------------------------|-------------------------------------------------------|
| `<prefix>_horizon_max`  | Maximum terrain horizon elevation (degrees)           |
| `<prefix>_los_site_N`   | Binary LOS to site N (1=visible)                      |
| `<prefix>_los_coverage` | Count of sites simultaneously visible from each pixel |

## <span id="examples">EXAMPLES</span>

<div class="code">

    # Horizon map only
    p.visibility.los dem=lola_5m directions=32 prefix=los

    # LOS to two relay stations
    p.visibility.los dem=lola_5m \
                     sites="17.5,-81.44;5.95,-80.33" \
                     observer_elev=2.0 target_elev=10.0 prefix=los

</div>

## <span id="performance">PERFORMANCE</span>

Set `HORIZON_BACKEND=gpu` in the environment to swap the internal *r.horizon* call for *[p.horizon.gpu](p.horizon.gpu.html)* (OpenCL). Requires a conformal CRS (UTM, polar stereographic, Lambert Conformal Conic, Mercator and variants). On a Quadro P1000 the 16-azimuth precompute on a 3000×3000@5 m DEM drops from ~50 min to seconds.

<div class="code">

    HORIZON_BACKEND=gpu grass ~/grassdata/Moon_SouthPole_5m/mapset --exec \
        p.visibility.los dem=lola_5m directions=16 prefix=los

</div>

## <span id="notes">NOTES</span>

The horizon-maximum raster is a useful standalone product for antenna placement: it directly quantifies the minimum elevation clearance a communications link needs. LOS viewsheds use Bresenham ray tracing via *r.viewshed* and are not corrected for atmospheric refraction or Earth curvature; both effects are negligible for planetary surface applications.

## <span id="see-also">SEE ALSO</span>

*[p.visibility.earth](p.visibility.earth.html), [p.visibility.orbiter](p.visibility.orbiter.html), [r.horizon](https://grass.osgeo.org/grass-stable/manuals/r.horizon.html), [r.viewshed](https://grass.osgeo.org/grass-stable/manuals/r.viewshed.html)*

## <span id="references">REFERENCES</span>

- Turchinskaya, O.I. & Slyuta, E.N. (2024) Landing site choice for Luna-27 mission in the Moon South Polar Region. *Acta Astronautica* 222, 346–358. doi:10.1016/j.actaastro.2024.06.011

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.visibility.los source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.visibility.los) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.visibility.los))

Latest change: Sunday Jun 07 22:59:23 2026 in commit: 5742cda5d262f960bfa5dd6244853cd0d8ad2239

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
