<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.northerness.easterness*** - Calculation of northerness, easterness and the interaction between northerness and slope

## KEYWORDS

[raster](raster.html), [terrain](topic_terrain.html), [aspect](keywords.html#aspect), [slope](keywords.html#slope), [sun](keywords.html#sun)

## SYNOPSIS

<div id="name">

**r.northerness.easterness**  

</div>

**r.northerness.easterness --help**  

<div id="synopsis">

**r.northerness.easterness** **elevation**=*name* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**elevation**=*name* **\[required\]**  
Name of elevation raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.northerness.easterness* calculates northerness, easterness and the interaction between northerness and slope (northerness\*slope). The user must specify the input **elevation raster** map.

## <span id="notes">NOTES</span>

As aspect is a circular land-surface parameter, in ecology a sine or cosine transformation is often used to obtain a continuous gradient, stressing the north-south or east-west gradient (northness or eastness).

The GRASS GIS default aspect angles (cartesian) are converted to compass angles.

Calculated raster maps are:

- northerness: *cos(aspect)*
- easterness: *sin(aspect)*
- interaction between northerness and slope: *northerness\*slope*

The color of these raster maps are set to *grey*.

## <span id="example">EXAMPLE</span>

<div class="code">

      # align region to DEM and habitat vector
      g.region -a raster=DEM align=DEM

      # run r.northerness.easterness
      r.northerness.easterness elevation=DEM
     

</div>

## <span id="references">REFERENCES</span>

Olaya, V. 2009. Basic Land-Surface Parameters. In: Hengl, T. & Reuter, H.I. (eds.) 2009. Geomorphometry. Concepts, Software, Applications. Developments in Soil Science, Volume 33. Elsevier.

## <span id="see-also">SEE ALSO</span>

*[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html), [r.slope.aspect](https://grass.osgeo.org/grass-stable/manuals/r.slope.aspect.html)*

## <span id="author">AUTHOR</span>

Helmut Kudrnovsky

## SOURCE CODE

Available at: [r.northerness.easterness source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.northerness.easterness) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.northerness.easterness))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
