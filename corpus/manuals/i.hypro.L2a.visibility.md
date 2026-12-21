<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hypro.L2a.visibility*** - Estimates the aerosol visibility of an L1a cube over dark dense vegetation.

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [atmospheric correction](keywords.html#atmospheric%20correction), [aerosol](keywords.html#aerosol), [L2a](keywords.html#L2a)

## SYNOPSIS

<div id="name">

**i.hypro.L2a.visibility**  

</div>

**i.hypro.L2a.visibility --help**  

<div id="synopsis">

**i.hypro.L2a.visibility** \[-**p**\] **input**=*name* **lut**=*name* **angles**=*basename* \[**mask**=*name*\] \[**wvc**=*float*\] **output**=*name* \[**ddv**=*name*\] \[**blue**=*name*\] \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-p**  
As HyPro: water vapour 14.2 mm, radiance linear in the albedo between the table's albedo nodes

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
L1a radiance cube with VNIR and SWIR bands (i.hypro.L1a.merge)

**lut**=*name* **\[required\]**  
Lookup table resampled onto the cube's bands (i.hypro.L2a.lutresample)

**angles**=*basename* **\[required\]**  
Base name of the angle maps of the cube's geometry (i.hypro.L1a.angles): \<angles\>\_vza, \<angles\>\_vaa, \<angles\>\_saa

**mask**=*name*  
Pixels to use (non-null, non-zero), e.g. the merge's \<output\>\_mask

**wvc**=*float*  
Water vapour column (mm) assumed for the retrieval (default: typical of the table's standard atmosphere)

**output**=*name* **\[required\]**  
Visibility (km) retrieved at the red band

**ddv**=*name*  
Dark dense vegetation mask (1) used

**blue**=*name*  
Visibility (km) retrieved at the blue band when the blue DDV constraint fires (the red visibility otherwise)

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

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

*i.hypro.L2a.visibility* estimates the aerosol visibility (km) of an L1a cube (from *i.hypro.L1a.merge*) over dark dense vegetation (DDV), with the lookup table resampled onto the cube's bands (from *i.hypro.L2a.lutresample*). It is the port of HyPro `VIS.estimate_vis`.

1\. The red (660 nm), NIR (850 nm) and SWIR (2130 nm, else 1650 nm) reflectances are computed at a first guess of 20 km and a water vapour column typical of the table's standard atmosphere (**wvc** to give another). 2. DDV pixels have an NDVI above 0.1 and a SWIR reflectance between 0.01 and a bound, the lowest of 0.05, 0.10, 0.12 (2130 nm; 0.10, 0.15, 0.18 at 1650 nm) that gives more than 2 % of the valid pixels. 3. On DDV, the red reflectance is taken as 0.5 times the 2130 nm reflectance (0.25 times at 1650 nm). The visibility is the one at which the red radiance over that reflectance equals the observed red radiance. 4. Blue DDV constraint (Kaufman 1997): when the blue reflectance retrieved at the red visibility is on median less than 0.9 times the expected one (half the red ratio times the SWIR), the aerosol model over-predicts the blue path radiance, and a visibility is also retrieved at 470 nm (**blue**). *i.hypro.L2a.reflectance* blends the two between 470 and 660 nm. Otherwise **blue** is the red visibility. 5. Pixels other than DDV take the mean visibility over DDV.

The radiance at each visibility node of the table is the physical L0 + F ρ / (1 − S ρ) (path radiance, flux term and spherical albedo from the table's albedo nodes 0, 0.5 and 1, as in HyPro `atm_corr_band`), and the visibility is interpolated linearly between the nodes **in whichever direction the radiance runs**. Where the observed radiance lies beyond the range the table predicts, the visibility is that of the nearest end (DDV value 2); where the radiance is not monotonic in the visibility, the pixel is left out (DDV value 3). The DDV map (**ddv**) is 0 (not DDV), 1 (retrieved), 2 (at an end of the grid) or 3 (left out).

Valid pixels are those with a view zenith, view azimuth and sun azimuth (`<angles>_vza`, `<angles>_vaa`, `<angles>_saa` from *i.hypro.L1a.angles*), with all the bands used, and non-null non-zero in **mask** when given (e.g. the `<output>_mask` of *i.hypro.L1a.merge*). The relative azimuth is

| sun azimuth − view azimuth | folded to 0-180°, as in |
|----------------------------|-------------------------|

*i.hypro.L1a.atmlut*; view angles are clamped inside the table's grid.

Without enough DDV pixels, the visibility is a constant 20 km, with a warning.

## <span id="notes">NOTES</span>

**-p** reproduces HyPro: water vapour 14.2 mm, the radiance linear in the albedo between the table's albedo nodes, and `numpy.interp` over the visibilities in decreasing order. On a 500-line Hourtin crop with the same inputs (constant sun azimuth, as HyPro takes one value), the DDV mask and every visibility equal HyPro's bit for bit.

HyPro assumes that the radiance decreases as the visibility increases (the path radiance of an airborne sensor). For a drone flying 117 m above ground, the path radiance is a small part of the signal and the radiance over dark vegetation *increases* with the visibility (more direct sun). `numpy.interp` given decreasing nodes then returns an end of the grid: on Hourtin, HyPro's DDV visibilities are all 5 or 60 km. The default mode inverts in the right direction.

On Hourtin, even so, the DDV method is ill-conditioned: the red radiance changes by only 13 % between 5 and 60 km, while the observed red reflectance of the DDV pixels is 0.77 times the 2130 nm one, not 0.5 (the observed red radiance is on median 46 % above the prediction). 72 % of the DDV pixels fall beyond the table's range and 21 % are not monotonic; 6.7 % are retrieved within it.

## <span id="examples">EXAMPLES</span>

<div class="code">

    i.hypro.L2a.visibility input=hourtin_d2f4_02_L1a \
        lut=hypro/hourtin_d2f4_02_atmlut_L1a angles=hourtin_d2f4_02_vnir \
        mask=hourtin_d2f4_02_L1a_mask output=hourtin_d2f4_02_vis \
        ddv=hourtin_d2f4_02_ddv blue=hourtin_d2f4_02_vis_blue

</div>

## <span id="see-also">SEE ALSO</span>

*[i.hypro](i.hypro.html), [i.hypro.L1a.angles](i.hypro.L1a.angles.html), [i.hypro.L1a.merge](i.hypro.L1a.merge.html), [i.hypro.L2a.lutresample](i.hypro.L2a.lutresample.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.hypro.L2a.visibility source code](https://github.com/OSGeo/grass-addons/tree/dev/i.hypro/i.hypro.L2a.visibility) ([history](https://github.com/OSGeo/grass-addons/commits/dev/i.hypro/i.hypro.L2a.visibility))

Latest change: Tuesday Sep 29 12:16:20 2026 in commit: c2f0132299fe7bfb511ba4eb2eab92255348f08a

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
