<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hypro.L2b.ortho*** - Orthorectifies an L2a reflectance cube and its atmosphere maps: the L2b product.

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [orthorectification](keywords.html#orthorectification), [L2b](keywords.html#L2b)

## SYNOPSIS

<div id="name">

**i.hypro.L2b.ortho**  

</div>

**i.hypro.L2b.ortho --help**  

<div id="synopsis">

**i.hypro.L2b.ortho** **input**=*name* **sensor_project**=*string* \[**sensor_mapset**=*string*\] **glt**=*basename* **output**=*name* \[**precision**=*bits*\] \[**memory**=*memory in MB*\] \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
L2a reflectance cube in the sensor project (i.hypro.L2a.reflectance)

**sensor_project**=*string* **\[required\]**  
XY project (in the current database) holding the input

**sensor_mapset**=*string*  
Mapset of the sensor project

Default: *PERMANENT*

**glt**=*basename* **\[required\]**  
Base name of the GLT rasters \<glt\>\_row, \_col (i.hypro.L1b.glt)

**output**=*name* **\[required\]**  
L2b reflectance cube; atmosphere maps as \<output\>\_\<name\>

**precision**=*bits*  
Mantissa bits kept in the output cube (0-23, or max for lossless)

Default: *14*

**memory**=*memory in MB*  
Maximum memory to be used (in MB)

Cache size for raster rows

Default: *300*

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.hypro.L2b.ortho* orthorectifies an L2a surface reflectance cube (from *i.hypro.L2a.reflectance*) through the flight's geographic lookup table (GLT, from *i.hypro.L1b.glt*): the L2b product. It runs in the map project of the GLT and reads its input from the XY sensor project, as *i.hypro.L1b.ortho*, which it runs.

The atmosphere maps the L2a metadata names (visibility, blue visibility and water vapour given as maps to *i.hypro.L2a.reflectance*) are orthorectified in the same pass, as `<output>_vis`, `<output>_vis_blue` and `<output>_wvc`. The metadata of the output is that of the L2a cube at product level L2b, its atmosphere entries pointing to the orthorectified maps (`map_name`), with the sensor maps kept as `sensor_map_name`.

The input must be of product level L2a. The module contains no resampling of its own; it exists so that every ORUS product level has its module.

The output cube keeps **precision** mantissa bits of each value (14 by default; **precision**=max for lossless): the other bits are zeroed, a change of less than 2\<sup\>-14\</sup\> (6.1e-5) of the value, far below the sensor noise, and the lossless tile compression then stores the cube in about two thirds of the space (Hourtin SWIR radiance: 1.9 instead of 2.8 GB). Fewer bits save a little more (12 bits: 2.4e-4, 1.8 GB). Nulls are unchanged.

## <span id="examples">EXAMPLES</span>

<div class="code">

    i.hypro.L2b.ortho input=hourtin_d2f4_02_L2a sensor_project=hourtin_sensor \
        glt=hourtin_d2f4_02_vnir_glt output=hourtin_d2f4_02_L2b memory=4000

</div>

## <span id="see-also">SEE ALSO</span>

*[i.hypro](i.hypro.html), [i.hypro.L1b.glt](i.hypro.L1b.glt.html), [i.hypro.L1b.ortho](i.hypro.L1b.ortho.html), [i.hypro.L2a.reflectance](i.hypro.L2a.reflectance.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.hypro.L2b.ortho source code](https://github.com/OSGeo/grass-addons/tree/dev/i.hypro/i.hypro.L2b.ortho) ([history](https://github.com/OSGeo/grass-addons/commits/dev/i.hypro/i.hypro.L2b.ortho))

Latest change: Tuesday Sep 29 20:06:23 2026 in commit: d65d1ec098649a443c0dddf9bc6c5c5461e30fe5

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
