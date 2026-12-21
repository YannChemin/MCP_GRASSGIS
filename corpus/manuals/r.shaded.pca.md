<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.shaded.pca*** - Creates relief shades from various directions and combines them into RGB composition.  
The combined shades highlight terrain features which wouldn't be visible using standard shading technique.

## KEYWORDS

[raster](raster.html), [elevation](topic_elevation.html), [terrain](keywords.html#terrain), [visualization](keywords.html#visualization), [parallel](keywords.html#parallel)

## SYNOPSIS

<div id="name">

**r.shaded.pca**  

</div>

**r.shaded.pca --help**  

<div id="synopsis">

**r.shaded.pca** **input**=*string* **output**=*string* \[**altitude**=*float*\] \[**nazimuths**=*integer*\] \[**zscale**=*float*\] \[**scale**=*float*\] \[**units**=*string*\] \[**shades_basename**=*string*\] \[**pca_shades_basename**=*string*\] \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*string* **\[required\]**  
Name of the input elevation raster map

**output**=*string* **\[required\]**  
Name for output PCA shaded relief map

**altitude**=*float*  
Altitude of the sun in degrees above the horizon

Options: *0-90*

Default: *30*

**nazimuths**=*integer*  
The number of azimuths (suggested values are 4, 8, 16, 32)

Default: *8*

**zscale**=*float*  
Factor for exaggerating relief

Default: *1*

**scale**=*float*  
Azimuth of the sun in degrees to the east of north

Default: *1*

**units**=*string*  
Elevation units (overrides scale factor)

Options: *intl, survey*

**intl**: international feet

**survey**: survey feet

**shades_basename**=*string*  
Base name for output shades map

A base of the name of shades maps for all azimuths. An underscore ('\_') and a azimuth will be added to the base name. When empty, no maps will be outputted (although they need to be generated).

**pca_shades_basename**=*string*  
Base name for output PCA shades map

A base of the name of PCA shades maps. An underscore ('\_') and a azimuth will be added to the base name. When empty, no maps will be outputted (although they need to be generated).

**nprocs**=*integer*  
Number of r.shade.relief processes to run in parallel

Options: *1-*

Default: *1*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#input-parameters-explanation" class="toc">Input parameters explanation</a>
  - <a href="#output-parameters-explanation" class="toc">Output parameters explanation</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.shaded.pca* is a tool for the generation of RGB composite of the three main components of PCA created from different hill shades (created by *[r.relief](https://grass.osgeo.org/grass-stable/manuals/r.relief.html)*).

### <span id="input-parameters-explanation">Input parameters explanation</span>

Input parameters are the same as for *[r.relief](https://grass.osgeo.org/grass-stable/manuals/r.relief.html)* module except for an *azimuth* parameter which is replaced by *nazimuths* parameter (we need to specify number of different azimuths rather than one) and for an *nprocs* parameter which adds the possibility to run the shades creation (*[r.relief](https://grass.osgeo.org/grass-stable/manuals/r.relief.html)*) in parallel. However, the speed of *[i.pca](https://grass.osgeo.org/grass-stable/manuals/i.pca.html)* limits the overall speed of this module. In order to provide simple interface, it is not possible to customize principal component analyses which uses the default settings of the *[i.pca](https://grass.osgeo.org/grass-stable/manuals/i.pca.html)* module.

### <span id="output-parameters-explanation">Output parameters explanation</span>

The the standard output map is an RGB composition of first three principal components where components are assigned to red, green and blue colors in this order. If you want to create your own RGB composition, HIS composition or do another analyses you can specify the *pca_shades_basename* parameter. If this parameter is specified, the module outputs the PCA maps as created during the process by *[i.pca](https://grass.osgeo.org/grass-stable/manuals/i.pca.html)*. Moreover, if you would like to add one of the shades to your composition, you can specify the *shades_basename* parameter then the module will output also the hill shade maps as created during the process by *[r.relief](https://grass.osgeo.org/grass-stable/manuals/r.relief.html)*. One of the shades can be used to subtract the intensity channel in HIS composition or just as an overlay in your visualization tool.

## <span id="example">EXAMPLE</span>

<div class="code">

    # basic example with changed vertical exaggeration
    r.shaded.pca input=elevation output=elevation_pca_shaded zscale=100

    # example of more complicated settings
    # including output shades and principal component maps
    r.shaded.pca input=elevation output=elevation_pca_shaded \
     zscale=100 altitude=15  nazimuths=16 nprocs=4 \
     shades_basename=elevation_pca_shaded_shades pca_shades_basename=elevation_pca_shaded_pcs

</div>

![3 PCA RGB composition](r.shaded.pca.png)

Figure: The RGB composition of first 3 PCA components (output from *r.shaded.pca* with default values)

## <span id="see-also">SEE ALSO</span>

*[r.relief](https://grass.osgeo.org/grass-stable/manuals/r.relief.html), [i.pca](https://grass.osgeo.org/grass-stable/manuals/i.pca.html), [r.local.relief](r.local.relief.html), [r.skyview](r.skyview.html)*

## <span id="references">REFERENCES</span>

Devereux, B. J., Amable, G. S., & Crow, P. P. (2008). Visualisation of LiDAR terrain models for archaeological feature detection. Antiquity, 82(316), 470-479.

## <span id="author">AUTHOR</span>

Vaclav Petras, [NCSU OSGeoREL](http://gis.ncsu.edu/osgeorel/)

## SOURCE CODE

Available at: [r.shaded.pca source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.shaded.pca) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.shaded.pca))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
