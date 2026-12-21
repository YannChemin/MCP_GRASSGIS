<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.roughness.vector*** - Calculates surface roughness in a moving-window, as the orientation of vectors normal to surface planes.

## KEYWORDS

[raster](raster.html), [terrain](topic_terrain.html), [aspect](keywords.html#aspect), [slope](keywords.html#slope), [roughness](keywords.html#roughness)

## SYNOPSIS

<div id="name">

**r.roughness.vector**  

</div>

**r.roughness.vector --help**  

<div id="synopsis">

**r.roughness.vector** **elevation**=*name* **slope**=*string* **aspect**=*string* \[**window**=*integer*\] \[**strength**=*string*\] \[**fisher**=*string*\] \[**compass**=*string*\] \[**colatitude**=*string*\] \[**xcos**=*string*\] \[**ycos**=*string*\] \[**zcos**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**slope**=*string* **\[required\]**  
Input slope map

**aspect**=*string* **\[required\]**  
Input aspect map

**window**=*integer*  
Moving-window size (uses r.neighbors)

Default: *3*

**strength**=*string*  
Output "vector strength" map

**fisher**=*string*  
Output "Fisher's K parameter" map

**compass**=*string*  
Input compass aspect map (optional)

**colatitude**=*string*  
Input colatitude map (optional)

**xcos**=*string*  
Input x directional cosine map (optional)

**ycos**=*string*  
Input y directional cosine map (optional)

**zcos**=*string*  
Input z directional cosine map (optional)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

In this script surface roughness is taken as the dispersion of vectors normal to surface areas (pixels). Normal vectors are defined by slope and aspect.

This script will create several temporary maps, for the directional cosines in each direction (x,y,z), for the sum of these cosines and vector strength.

The options *compass*, *colatitude*, *xcos*, *ycosm* and *zcos* are created as temporary files each time the script is run. If the user wants to create several map (with different window sizes, for instance), it is recommended to create those maps with *r.mapcalc* and use them as input:

<div class="code">

      r.mapcalc compass = "if(aspect==0,0,if(aspect < 90, 90-aspect, 360+90-aspect))"
      r.mapcalc colatitude = "90 - slope"
      r.mapcalc xcos = "sin(colatitude)*cos(compass)"
      r.mapcalc ycos = "sin(colatitude)*sin(compass)"
      r.mapcalc zcos = "cos(colatitude)"
     

</div>

If the user does not specify the output maps names, they will be set to

<div class="code">

    INPUT_MAP_vector_strength_NxN

</div>

and

<div class="code">

      INPUT_MAP_fisher_K_NxN

</div>

where N is the window size.

## <span id="example">EXAMPLE</span>

<div class="code">

      # calculate roughness factor by search window = 5
      r.roughness.vector elevation=DEM slope=slope aspect=aspect window=5

</div>

## <span id="see-also">SEE ALSO</span>

*[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html), [r.slope.aspect](https://grass.osgeo.org/grass-stable/manuals/r.slope.aspect.html)*

## <span id="references">REFERENCES</span>

Hobson, R.D., 1972. Surface roughness in topography: quantitative approach. In: Chorley, R.J. (ed). *Spatial analysis in geomorphology*. Methuer, London, p.225-245.  
  
McKean, J. & Roering, J., 2004. Objective landslide detection and surface morphology mapping using high-resolution airborne laser altimetry. *Geomorphology*, 57:331-351. <a href="https://doi.org/10.1016/S0169-555X(03)00164-8" target="_blank">https://doi.org/10.1016/S0169-555X(03)00164-8</a>.  
  
Grohmann, C.H., Smith, M.J. & Riccomini, C., 2011. Multiscale Analysis of Topographic Surface Roughness in the Midland Valley, Scotland. *Geoscience and Remote Sensing, IEEE Transactions on*, 49:1200-1213. <a href="https://doi.org/10.1109/TGRS.2010.2053546" target="_blank">https://doi.org/10.1109/TGRS.2010.2053546</a>

## <span id="authors">AUTHORS</span>

Carlos Henrique Grohmann - Institute of Energy and Environment, University of São Paulo, Brazil. (<a href="http://carlosgrohmann.com" target="_blank">http://carlosgrohmann.com</a>)  
Helmut Kudrnovsky

## SOURCE CODE

Available at: [r.roughness.vector source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.roughness.vector) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.roughness.vector))

Latest change: Monday Feb 09 14:40:56 2026 in commit: 1c1a231381feff2de567cc2a514475e38696f432

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
