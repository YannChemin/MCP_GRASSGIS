<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.slope.planet*** - Compute slope and aspect for a planetary DEM.  
Calculates slope (steepest descent angle from horizontal) and aspect (compass direction of steepest descent) using spherical arc-length distances between pixels. This is more accurate than r.slope.aspect for planetary bodies where the latitude-dependent arc lengths differ significantly. Input DEM must be in height above reference sphere \[m or km\]. Mean radius is used for arc-length scaling.

## KEYWORDS

[Planetary](Planetary.html), [Terrain Analysis](topic_Terrain_Analysis.html), [terrain](keywords.html#terrain), [slope](keywords.html#slope), [aspect](keywords.html#aspect)

## SYNOPSIS

<div id="name">

**p.slope.planet**  

</div>

**p.slope.planet --help**  

<div id="synopsis">

**p.slope.planet** **elevation**=*name* \[**slope**=*name*\] \[**aspect**=*name*\] \[**radius**=*float*\] \[**format**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**elevation**=*name* **\[required\]**  
Input DEM raster

**slope**=*name*  
Output slope raster \[degrees\]

**aspect**=*name*  
Output aspect raster \[degrees, N=0, E=90\]

**radius**=*float*  
Mean planetary radius \[same units as DEM heights\]

Default: *3390.0*

**format**=*string*  
Slope output format

Options: *degrees, radians, percent*

Default: *degrees*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*p.slope.planet* computes slope and aspect on a planetary DEM, accounting for the target body's spherical/ellipsoidal shape. Unlike *r.slope.aspect*, which assumes a flat (Euclidean) geometry, *p.slope.planet* corrects for surface curvature using the planet's equatorial radius **a** and polar radius **b** (computed from **flattening** = (a−b)/a).

The slope is the angle in degrees between the surface normal and the local vertical. Aspect is the azimuth of the downslope direction, measured clockwise from north.

Pixel resolution in metres/pixel must be specified with **ew_res** and **ns_res** (or a single **res**). For map-projected DEMs these are typically read from the raster metadata.

## <span id="notes">NOTES</span>

A 3×3 central-difference kernel is used. Edge pixels are set to NULL. For very small bodies (radius \< 100 km) the curvature correction is significant; for Moon-sized and larger bodies it has negligible effect at typical DEM resolutions.

## <span id="examples">EXAMPLES</span>

Compute slope and aspect of Mars MOLA DEM:

<div class="code">

    p.slope.planet input=mola_dem \
        a=3396190 flattening=0.00589 res=463 \
        slope=mola_slope aspect=mola_aspect

</div>

## <span id="references">REFERENCES</span>

- Horn, B.K.P. (1981). Hill shading and the reflectance map. *Proceedings of the IEEE* 69(1):14–47. doi:[10.1109/PROC.1981.11918](https://doi.org/10.1109/PROC.1981.11918)

- Archinal, B.A. et al. (2018). Report of the IAU WGCCRE: 2015. *Celestial Mechanics and Dynamical Astronomy* 130(3):22. doi:[10.1007/s10569-017-9805-5](https://doi.org/10.1007/s10569-017-9805-5)

## <span id="see-also">SEE ALSO</span>

*[p.dem.prep](p.dem.prep.html), [p.shadow.planet](p.shadow.planet.html), [r.slope.aspect](https://grass.osgeo.org/grass-stable/manuals/r.slope.aspect.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.slope.planet source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.slope.planet) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.slope.planet))

Latest change: Wednesday Jun 10 16:04:42 2026 in commit: b1a0e1bb2af44a90ca4cb419a7e5a8776cd07058

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
