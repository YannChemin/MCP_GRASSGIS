<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.object.spatialautocor*** - Spatial autocorrelation of raster objects

## KEYWORDS

[raster](raster.html), [statistics](topic_statistics.html), [spatial autocorrelation](keywords.html#spatial%20autocorrelation), [Moran I](keywords.html#Moran%20I), [Geary G](keywords.html#Geary%20G)

## SYNOPSIS

<div id="name">

**r.object.spatialautocor**  

</div>

**r.object.spatialautocor --help**  

<div id="synopsis">

**r.object.spatialautocor** \[-**d**\] **object_map**=*name* **variable_map**=*name* **method**=*string* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-d**  
Also take into account diagonal neighbors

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

**object_map**=*name* **\[required\]**  
Raster input map with objects

**variable_map**=*name* **\[required\]**  
Raster input map with variable

**method**=*string* **\[required\]**  
Method for spatial autocorrelation

Options: *moran, geary*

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

*r.object.spatialautocor* calculates global spatial autocorrelation of the raster objects in the *object_map* based on the values in the *variable_map*. The user can choose between Moran's I or Geary's G indicator using the *method* parameter.

At this stage, neighborhood is simply defined by an adjancy matrix. The user can choose whether to also accept diagonal neighborhood by setting the *-d* flag.

## <span id="notes">NOTES</span>

The module depends on the addon [r.neighborhoodmatrix](r.neighborhoodmatrix.html) which needs to be installed.

## <span id="example">EXAMPLE</span>

Calculate the spatial autocorrelation of altitude in the elevation map using individual patches in the landclass96 (North Carolina sample dataset) as objects:

<div class="code">

    g.region raster=elevation
    r.clump landclass96 output=objects
    r.object.spatialautocor ob=objects var=elevation method=moran
    r.object.spatialautocor ob=objects var=elevation method=geary

</div>

## <span id="references">REFERENCES</span>

Moran, P.A.P., 1950. Notes on Continuous Stochastic Phenomena. Biometrika 37, 17-23. <https://dx.doi.org/10.2307%2F2332142>  
  
Geary, R.C., 1954. The Contiguity Ratio and Statistical Mapping. The Incorporated Statistician 5, 115. <https://dx.doi.org/10.2307%2F2986645>

## <span id="see-also">SEE ALSO</span>

[r.neighborhoodmatrix](r.neighborhoodmatrix.html)  

## <span id="author">AUTHOR</span>

Moritz Lennert

## SOURCE CODE

Available at: [r.object.spatialautocor source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.object.spatialautocor) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.object.spatialautocor))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
