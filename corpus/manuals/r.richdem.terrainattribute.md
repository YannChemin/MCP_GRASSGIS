<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.richdem.terrainattribute*** - Calculate terrain attributes using RichDEM

## KEYWORDS

[raster](raster.html), [terrain](topic_terrain.html), [geomorphology](keywords.html#geomorphology)

## SYNOPSIS

<div id="name">

**r.richdem.terrainattribute**  

</div>

**r.richdem.terrainattribute --help**  

<div id="synopsis">

**r.richdem.terrainattribute** **input**=*name* **output**=*name* \[**attribute**=*string*\] \[**zscale**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*name* **\[required\]**  
Input elevation raster

**output**=*name* **\[required\]**  
Output terrain attribute raster

**attribute**=*string*  
Terrain attribute to calculate

Options: *slope_riserun, slope_percentage, slope_degrees, slope_radians, aspect, curvature, planform_curvature, profile_curvature*

**zscale**=*float*  
Z-axis scale factor applied before calculation

Default: *1.0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#slope" class="toc">Slope</a>
  - <a href="#aspect" class="toc">Aspect</a>
  - <a href="#curvature" class="toc">Curvature</a>
  - <a href="#z-axis-scaling" class="toc">Z-axis scaling</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

***r.richdem.terrainattribute*** calculates first- and second-order terrain attributes from a digital elevation model. Available attributes are slope (in four unit systems), aspect, and three curvature measures.

### <span id="slope">Slope</span>

Slope is the magnitude of the terrain gradient—the rate of elevation change in the steepest downhill direction. It is computed using the Horn (1981) method, which uses a weighted average of finite differences over a 3×3 neighborhood to estimate the east–west and north–south gradient components. Slope is available in four unit systems:

- **slope_riserun** — dimensionless rise/run ratio (tan of slope angle)
- **slope_percentage** — rise/run expressed as a percentage
- **slope_degrees** — angle in degrees from horizontal
- **slope_radians** — angle in radians from horizontal

### <span id="aspect">Aspect</span>

**aspect** is the compass direction of the steepest downhill gradient, measured in degrees clockwise from north (0–360°), using the Horn (1981) method.

### <span id="curvature">Curvature</span>

Curvature describes the rate of change of slope and is useful for identifying ridges, valleys, and areas of flow convergence or divergence. Three curvature attributes are available, following Zevenbergen and Thorne (1987):

- **curvature** — total (mean) curvature; positive values indicate convex surfaces, negative indicate concave surfaces.
- **planform_curvature** — curvature of the contour line perpendicular to the slope direction; positive values indicate flow divergence, negative indicate convergence.
- **profile_curvature** — curvature in the slope direction; positive values indicate slope acceleration (convex profile), negative indicate slope deceleration (concave profile).

### <span id="z-axis-scaling">Z-axis scaling</span>

The optional **zscale** parameter multiplies elevation values before computation. This is useful when the vertical and horizontal units differ (e.g., elevation in meters, horizontal units in degrees for geographic coordinates). A common choice for degree-unit data is zscale = 1/111000 to convert degrees to meters.

## <span id="notes">NOTES</span>

Computations use a 3×3 moving window and assume a planar local coordinate system. For data in geographic (latitude/longitude) coordinates, the horizontal scale varies with latitude and slope results will be approximate. In such cases, project to an equal-area or conformal coordinate system before computing terrain attributes, or apply an appropriate **zscale**.

To compute slope and aspect simultaneously in GRASS, consider *[r.slope.aspect](https://grass.osgeo.org/grass-stable/manuals/r.slope.aspect.html)*. For more morphometric parameters computed over variable window sizes, see *[r.param.scale](https://grass.osgeo.org/grass-stable/manuals/r.param.scale.html)*.

## <span id="requirements">REQUIREMENTS</span>

This module requires the [RichDEM](https://github.com/r-barnes/richdem) Python package, which is not a standard GRASS GIS dependency and must be installed separately:

<div class="code">

    pip install richdem

</div>

If `pip install richdem` fails (the package requires a C++ compiler), build from source:

<div class="code">

    git clone https://github.com/r-barnes/richdem.git
    cd richdem/wrappers/pyrichdem
    pip install -e .

</div>

Ensure that RichDEM is installed into the same Python environment used by GRASS GIS.

## <span id="examples">EXAMPLES</span>

Calculate slope in degrees:

<div class="code">

    r.richdem.terrainattribute input=dem output=slope attribute=slope_degrees

</div>

Calculate aspect:

<div class="code">

    r.richdem.terrainattribute input=dem output=aspect attribute=aspect

</div>

Calculate planform curvature:

<div class="code">

    r.richdem.terrainattribute input=dem output=planform_curv attribute=planform_curvature

</div>

Scale vertical units (elevation in feet, horizontal in feet):

<div class="code">

    r.richdem.terrainattribute input=dem_ft output=slope attribute=slope_degrees zscale=1.0

</div>

## <span id="references">REFERENCES</span>

- Horn, B.K.P. (1981). Hill shading and the reflectance map. *Proceedings of the IEEE* Vol 69(1), pp 14–47. DOI: [10.1109/PROC.1981.11918](https://doi.org/10.1109/PROC.1981.11918)
- Zevenbergen, L.W., Thorne, C.R. (1987). Quantitative analysis of land surface topography. *Earth Surface Processes and Landforms* Vol 12(1), pp 47–56. DOI: [10.1002/esp.3290120107](https://doi.org/10.1002/esp.3290120107)
- Barnes, R. (2016). RichDEM: Terrain Analysis Software. URL: <http://github.com/r-barnes/richdem>

## <span id="see-also">SEE ALSO</span>

*[r.slope.aspect](https://grass.osgeo.org/grass-stable/manuals/r.slope.aspect.html), [r.param.scale](https://grass.osgeo.org/grass-stable/manuals/r.param.scale.html), [r.richdem.flowaccumulation](r.richdem.flowaccumulation.html)*

## <span id="authors">AUTHORS</span>

Richard Barnes (RichDEM library)

GRASS GIS bindings: Andrew D. Wickert, with assistance from Claude Sonnet 4.6

## SOURCE CODE

Available at: [r.richdem.terrainattribute source code](https://github.com/OSGeo/grass-addons/tree/raster/r.richdem/r.richdem.terrainattribute) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.richdem/r.richdem.terrainattribute))

Latest change: Saturday May 30 11:40:25 2026 in commit: 6b92b3683d38e4bda357b11ae56563b8ba60d0ce

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
