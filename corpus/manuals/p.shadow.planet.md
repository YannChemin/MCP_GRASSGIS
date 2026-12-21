<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.shadow.planet*** - Compute a shadow mask for a planetary DEM.  
Generates a binary shadow mask (1=sunlit, 0=shadow) for a planetary elevation raster given the solar azimuth and elevation angles. Uses ray-marching along the solar direction. Input DEM should be height above reference \[m or km\]; consistent units with planet radius.

## KEYWORDS

[Planetary](Planetary.html), [Terrain Analysis](topic_Terrain_Analysis.html), [shadow](keywords.html#shadow), [terrain](keywords.html#terrain), [solar](keywords.html#solar)

## SYNOPSIS

<div id="name">

**p.shadow.planet**  

</div>

**p.shadow.planet --help**  

<div id="synopsis">

**p.shadow.planet** **elevation**=*name* **output**=*name* **solar_azimuth**=*float* **solar_elevation**=*float* \[**radius**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Input height-above-reference DEM

**output**=*name* **\[required\]**  
Name for output raster map

**solar_azimuth**=*float* **\[required\]**  
Solar azimuth \[degrees, N=0, E=90\]

**solar_elevation**=*float* **\[required\]**  
Solar elevation angle above horizon \[degrees, 0–90\]

**radius**=*float*  
Mean planetary radius \[same units as DEM heights\]

Default: *3390000.0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#isis3-equivalent-workflow" class="toc">ISIS3-equivalent workflow</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*p.shadow.planet* computes a shadow mask for a planetary DEM given the solar illumination direction. For each surface pixel the algorithm ray-marches toward the sun along the terrain and tests whether any intervening topography blocks the solar ray, using the DEM elevation values.

The sun direction is specified either as solar azimuth and elevation angles (typically from *p.phocube* or *p.caminfo*) or as a sun vector in body-fixed Cartesian coordinates.

Output is a binary raster (1 = illuminated, NULL = self-shadowed or cast-shadowed). An optional **shadow_depth** output raster contains the length of shadow behind each shadowed pixel.

## <span id="notes">NOTES</span>

Ray-marching step size defaults to one DEM pixel. Sub-pixel accuracy can be increased at the cost of computation time. The maximum shadow trace distance is bounded by the image diagonal.

OpenMP parallelism is used across rows.

## <span id="examples">EXAMPLES</span>

Compute shadow mask using sun angles from p.caminfo:

<div class="code">

    p.shadow.planet input=mola_dem \
        sun_azimuth=247.3 sun_elevation=32.1 \
        output=shadow_mask

</div>

### <span id="isis3-equivalent-workflow">ISIS3-equivalent workflow</span>

ISIS3 ships a `shadow` application that ray-marches each pixel back toward the sun and flags those occluded by the DEM. To replicate

<div class="code">

    shade   from=mola.cub  to=mola_shaded.cub \
            azimuth=247.3 zenith=57.9    # zenith = 90 - elevation
    shadow  from=mola.cub  to=mola_shadow.cub \
            sunazimuth=247.3 sunzenith=57.9

</div>

in GRASS, the equivalent chain is:

<div class="code">

    # 1. ISIS3 .cub -> GRASS DEM raster
    p.in.isis input=mola.cub output=mola_dem
    # 2. Shadow mask (replaces ISIS3 shadow)
    p.shadow.planet input=mola_dem \
        sun_azimuth=247.3 sun_elevation=32.1 \
        output=mola_shadow
    # 3. (optional) export back to ISIS3 .cub
    p.out.isis input=mola_shadow output=mola_shadow.cub

</div>

`mola_shadow` is a binary raster with 1 = shadowed, NULL = sunlit, matching ISIS3's `shadow.cub` semantics. For a continuous shadow-depth output (relief shading rather than binary occlusion), add the `-d` flag.

## <span id="references">REFERENCES</span>

- Oakley, A. (2005). *Planetary topographic mapping.* PhD thesis, University of London.

- Wilhelms, D.E. (1987). *The Geologic History of the Moon.* USGS Professional Paper 1348. doi:[10.3133/pp1348](https://doi.org/10.3133/pp1348)

## <span id="see-also">SEE ALSO</span>

*[p.dem.prep](p.dem.prep.html), [p.slope.planet](p.slope.planet.html), [p.phocube](p.phocube.html), [r.sunmask](https://grass.osgeo.org/grass-stable/manuals/r.sunmask.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.shadow.planet source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.shadow.planet) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.shadow.planet))

Latest change: Wednesday Jun 10 16:04:42 2026 in commit: b1a0e1bb2af44a90ca4cb419a7e5a8776cd07058

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
