<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hypro.L2a.brdf*** - Normalises an L2a reflectance cube to nadir view (RTLS BRDF kernels).

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [BRDF](keywords.html#BRDF), [reflectance](keywords.html#reflectance), [L2a](keywords.html#L2a)

## SYNOPSIS

<div id="name">

**i.hypro.L2a.brdf**  

</div>

**i.hypro.L2a.brdf --help**  

<div id="synopsis">

**i.hypro.L2a.brdf** \[-**cp**\] **input**=*name* **angles**=*basename* \[**mask**=*name*\] **output**=*name* \[**classes**=*name*\] \[**memory**=*memory in MB*\] \[**nprocs**=*integer*\] \[**precision**=*bits*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Clip the reflectance to 0-1, as HyPro

**-p**  
As HyPro: -c, the scene's mean sun zenith, and the relative azimuth \|sun - view\| given to the kernels as is (mirrored)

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
L2a surface reflectance cube (i.hypro.L2a.reflectance)

**angles**=*basename* **\[required\]**  
Base name of the angle maps of the cube's geometry (i.hypro.L1a.angles): \<angles\>\_vza, \<angles\>\_vaa, \<angles\>\_sza, \<angles\>\_saa

**mask**=*name*  
Pixels to normalise (non-null, non-zero)

**output**=*name* **\[required\]**  
Nadir-view (BRDF-normalised) reflectance

**classes**=*name*  
Surface class map used (1 needleleaf, 3 grassland, 4 bare soil, 17 water)

**memory**=*memory in MB*  
Maximum memory to be used (in MB)

Cache size for raster rows

Default: *300*

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

**precision**=*bits*  
Mantissa bits kept in the output cube (0-23, or max for lossless)

Default: *14*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.hypro.L2a.brdf* normalises an L2a surface reflectance cube (from *i.hypro.L2a.reflectance*) to nadir view: the reflectance each pixel would have if seen straight down, under the same sun. It is the port of HyPro `BRDF.apply_brdf_correction`.

The bidirectional reflectance is modelled with the Ross-Thick Li-Sparse reciprocal kernels (RTLS, h/b = 2, b/r = 1, as MODIS MCD43),

ρ(θ\<sub\>s\</sub\>, θ\<sub\>v\</sub\>, φ) = f\<sub\>iso\</sub\> + f\<sub\>vol\</sub\> K\<sub\>vol\</sub\> + f\<sub\>geo\</sub\> K\<sub\>geo\</sub\>

with the MODIS MCD43 climatological weights of HyPro for needleleaf forest, broadleaf forest, grassland and bare soil at eight wavelengths, interpolated linearly to each band (held beyond 450 and 2130 nm). Each band is multiplied by ρ(θ\<sub\>s\</sub\>, 0, 0) / ρ(θ\<sub\>s\</sub\>, θ\<sub\>v\</sub\>, φ), limited to 0.5-2.

The surface class of each pixel comes from its reflectance, as in HyPro: water where the 860 nm reflectance is below 0.02 (not normalised), bare soil where the NDVI (660, 860 nm) is below 0.10, grassland below 0.30, needleleaf forest otherwise (**classes** writes the map). The view zenith, view azimuth and sun angles of every pixel come from *i.hypro.L1a.angles* (`<angles>_vza`, `_vaa`, `_sza`, `_saa`).

The kernels' relative azimuth φ is 0 when the sun is behind the sensor (the hotspot, where the reflectance peaks). With the view azimuth of *i.hypro.L1a.angles* (from the camera to the ground), φ = 180 -

| sun azimuth - view azimuth | , folded to 0-180. |
|----------------------------|--------------------|

Reflectance outside 0-1 is kept; **-c** clips it. Null values and pixels without angles, or null or zero in **mask**, are null. The metadata is the input's, with the model under `extended_metadata.brdf`.

The output cube keeps **precision** mantissa bits of each value (14 by default; **precision**=max for lossless): the other bits are zeroed, a change of less than 2\<sup\>-14\</sup\> (6.1e-5) of the value.

## <span id="notes">NOTES</span>

**-p** reproduces HyPro: **-c**, the scene's mean sun zenith, and the relative azimuth \|sun azimuth - view azimuth\| given to the kernels as is. HyPro's view azimuth also points from the camera to the ground, so its kernels saw the hotspot on the forward-scattering side: HyPro's normalisation is mirrored, raising the reflectance where it should lower it. (The atmospheric lookup table is right: libRadtran's `phi - phi0` is 180° when the sun is behind the sensor.)

The broadleaf class is never assigned by the NDVI rules (HyPro's own choice); the weights are those of a climatology, not fitted to the scene.

## <span id="examples">EXAMPLES</span>

<div class="code">

    i.hypro.L2a.brdf input=hourtin_d2f4_02_L2a angles=hourtin_d2f4_02_vnir \
        mask=hourtin_d2f4_02_L1a_mask output=hourtin_d2f4_02_L2a_brdf \
        classes=hourtin_d2f4_02_brdf_classes memory=3000

</div>

## <span id="see-also">SEE ALSO</span>

*[i.hypro](i.hypro.html), [i.hypro.L1a.angles](i.hypro.L1a.angles.html), [i.hypro.L2a.reflectance](i.hypro.L2a.reflectance.html), [i.hypro.L2b.ortho](i.hypro.L2b.ortho.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.hypro.L2a.brdf source code](https://github.com/OSGeo/grass-addons/tree/dev/i.hypro/i.hypro.L2a.brdf) ([history](https://github.com/OSGeo/grass-addons/commits/dev/i.hypro/i.hypro.L2a.brdf))

Latest change: Tuesday Sep 29 20:25:53 2026 in commit: b02a8456a06fabc0d63e0d41cedb45dcd9bf64db

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
