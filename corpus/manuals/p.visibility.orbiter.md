<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.visibility.orbiter*** - Orbiter LOS contact fraction for a circular relay orbit.

## KEYWORDS

[Planetary](Planetary.html), [Visibility](topic_Visibility.html), [orbiter](keywords.html#orbiter), [landing](keywords.html#landing)

## SYNOPSIS

<div id="name">

**p.visibility.orbiter**  

</div>

**p.visibility.orbiter --help**  

<div id="synopsis">

**p.visibility.orbiter** **dem**=*name* **body**=*name* \[**altitude_km**=*float*\] \[**inclination**=*float*\] \[**norbits**=*integer*\] \[**steps_per_orbit**=*integer*\] \[**min_elev_deg**=*float*\] \[**horizon_step**=*float*\] \[**prefix**=*string*\] \[**nprocs**=*integer*\] \[**memory**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**body**=*name* **\[required\]**  
Body descriptor JSON

Name of input file

**altitude_km**=*float*  
Orbiter altitude in km

Default: *100*

**inclination**=*float*  
Orbital inclination in degrees (90 = polar)

Default: *90*

**norbits**=*integer*  
Number of complete orbits to simulate

Default: *14*

**steps_per_orbit**=*integer*  
Sample points per orbit (angular resolution of ground track)

Default: *72*

**min_elev_deg**=*float*  
Minimum orbiter elevation above local horizon for contact (degrees)

Default: *5.0*

**horizon_step**=*float*  
Angular step for pre-computed horizon maps (degrees)

Default: *10.0*

**prefix**=*string*  
Output map name prefix

Default: *orbiter*

**nprocs**=*integer*  
Number of OpenMP threads for r.horizon

Default: *1*

**memory**=*integer*  
r.horizon row-cache size in MB

Default: *300*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#algorithm" class="toc">Algorithm</a>
  - <a href="#keplerian-orbit-geometry" class="toc">Keplerian orbit geometry</a>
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

**p.visibility.orbiter** computes the fraction of time each surface pixel has line-of-sight contact with a relay orbiter on a circular Keplerian orbit.

### <span id="algorithm">Algorithm</span>

1.  A Keplerian ground track is simulated for `norbits` complete orbits. At each of `norbits × steps_per_orbit` sample points the sub-satellite geographic coordinates are computed analytically.
2.  The orbiter's elevation and azimuth at the region centre are computed from the sub-satellite position using spherical trigonometry.
3.  The terrain horizon angle at that azimuth is linearly interpolated from pre-computed *r.horizon* maps.
4.  A pixel records contact if orbiter elevation \> horizon elevation + `min_elev_deg`.
5.  Contact fraction = contact samples / total samples.

### <span id="keplerian-orbit-geometry">Keplerian orbit geometry</span>

For a circular orbit at altitude *h* above a spherical body of radius *R*, the orbital period is:

<div class="code">

    T = 2π × sqrt((R + h)³ / (G × M))

</div>

The sub-satellite latitude φ_s and longitude λ_s are computed from the orbital inclination, RAAN, and elapsed time, projected onto the body's rotating reference frame.

## <span id="parameters">PARAMETERS</span>

| Parameter         | Default    | Description                                             |
|-------------------|------------|---------------------------------------------------------|
| `dem`             | *required* | Input DEM raster (metres)                               |
| `body`            | *required* | Body descriptor JSON (provides G×M, radius)             |
| `altitude_km`     | 100        | Orbiter altitude in km                                  |
| `inclination`     | 90         | Orbital inclination in degrees (90 = polar)             |
| `norbits`         | 14         | Number of complete orbits to simulate                   |
| `steps_per_orbit` | 72         | Sample points per orbit                                 |
| `min_elev_deg`    | 5.0        | Minimum orbiter elevation above local horizon (degrees) |
| `horizon_step`    | 10.0       | Angular step for pre-computed horizon maps (degrees)    |
| `prefix`          | `orbiter`  | Output map name prefix                                  |

## <span id="output-maps">OUTPUT MAPS</span>

| Map                         | Description                      |
|-----------------------------|----------------------------------|
| `<prefix>_contact_fraction` | Orbiter contact fraction \[0–1\] |

## <span id="examples">EXAMPLES</span>

<div class="code">

    # Luna-26 relay orbit (60–80 km altitude, polar)
    p.visibility.orbiter dem=lola_5m body=bodies/moon.json \
                         altitude_km=70 inclination=90 norbits=28 \
                         prefix=luna26_contact

</div>

## <span id="performance">PERFORMANCE</span>

The 16-azimuth horizon precompute dominates wall-clock on dense polar DEMs. Set `HORIZON_BACKEND=gpu` in the environment to swap the internal *r.horizon* call for *[p.horizon.gpu](p.horizon.gpu.html)* (OpenCL); on a Quadro P1000 this drops the 3000×3000@5 m precompute from ~50 min to seconds. The GPU backend requires a conformal CRS (UTM, polar stereographic, Lambert Conformal Conic, Mercator and variants) and produces geometrically correct horizons (numerically distinct from *r.horizon* on polar DEMs).

<div class="code">

    HORIZON_BACKEND=gpu grass ~/grassdata/Moon_SouthPole_5m/mapset --exec \
        p.visibility.orbiter dem=lola_5m body=bodies/moon.json \
            altitude_km=70 inclination=90 norbits=28 prefix=luna26_contact

</div>

## <span id="notes">NOTES</span>

The Keplerian orbit model does not account for orbital precession, J2 oblateness perturbations, or eclipse interruptions. For low-altitude polar orbiters (\< 100 km altitude) J2 precession is significant; contact-fraction estimates are conservative upper bounds in that regime. Increase `steps_per_orbit` to reduce discretisation error at the cost of longer runtime.

## <span id="see-also">SEE ALSO</span>

*[p.visibility.earth](p.visibility.earth.html), [p.visibility.los](p.visibility.los.html), [r.horizon](https://grass.osgeo.org/grass-stable/manuals/r.horizon.html)*

## <span id="references">REFERENCES</span>

- Turchinskaya, O.I. & Slyuta, E.N. (2024) Landing site choice for Luna-27 mission in the Moon South Polar Region. *Acta Astronautica* 222, 346–358. doi:10.1016/j.actaastro.2024.06.011
- Bate, R.R., Mueller, D.D. & White, J.E. (1971) *Fundamentals of Astrodynamics*. Dover Publications. \[Keplerian orbit equations\]

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.visibility.orbiter source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.visibility.orbiter) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.visibility.orbiter))

Latest change: Sunday Jun 07 22:59:23 2026 in commit: 5742cda5d262f960bfa5dd6244853cd0d8ad2239

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
