<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hypro.L2a.reflectance*** - Corrects an L1a cube for the atmosphere: surface reflectance, the L2a product.

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [atmospheric correction](keywords.html#atmospheric%20correction), [reflectance](keywords.html#reflectance), [L2a](keywords.html#L2a)

## SYNOPSIS

<div id="name">

**i.hypro.L2a.reflectance**  

</div>

**i.hypro.L2a.reflectance --help**  

<div id="synopsis">

**i.hypro.L2a.reflectance** \[-**copl**\] **input**=*name* **lut**=*name* **angles**=*basename* \[**visibility**=*name*\] \[**visibility_value**=*float*\] \[**blue**=*name*\] \[**water_vapour**=*name*\] \[**water_vapour_value**=*float*\] \[**mask**=*name*\] **output**=*name* \[**memory**=*memory in MB*\] \[**device**=*string*\] \[**platform**=*string*\] \[**nprocs**=*integer*\] \[**precision**=*bits*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Clip the reflectance to 0-1, as HyPro

**-o**  
Replace visibility and water vapour values more than two standard deviations from the mean by the mean, as HyPro

**-p**  
As HyPro: -c and -o, parameters clamped 0.1 inside the table's grid, HyPro's water absorption bands set to 0

**-l**  
List OpenCL platforms and devices and exit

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
L1a radiance cube (i.hypro.L1a.merge)

**lut**=*name* **\[required\]**  
Lookup table resampled onto the cube's bands (i.hypro.L2a.lutresample)

**angles**=*basename* **\[required\]**  
Base name of the angle maps of the cube's geometry (i.hypro.L1a.angles): \<angles\>\_vza, \<angles\>\_vaa, \<angles\>\_saa

**visibility**=*name*  
Visibility map (km, i.hypro.L2a.visibility)

**visibility_value**=*float*  
Visibility (km) of every pixel

**blue**=*name*  
Visibility retrieved at the blue band (i.hypro.L2a.visibility), blended with the red one between 470 and 660 nm

**water_vapour**=*name*  
Water vapour column map (mm, i.hypro.L2a.watervapour)

**water_vapour_value**=*float*  
Water vapour column (mm) of every pixel

**mask**=*name*  
Pixels to correct (non-null, non-zero), e.g. the merge's \<output\>\_mask

**output**=*name* **\[required\]**  
Surface reflectance (L2a)

**memory**=*memory in MB*  
Maximum memory to be used (in MB)

Cache size for raster rows

Default: *300*

**device**=*string*  
Compute device

Options: *auto, opencl_gpu, opencl_cpu, openmp*

Default: *auto*

**auto**: OpenCL GPU if available, else OpenCL CPU, else OpenMP

**opencl_gpu**: OpenCL GPU only (fails if none)

**opencl_cpu**: OpenCL CPU only (fails if none)

**openmp**: OpenMP on the host CPU

**platform**=*string*  
OpenCL platform name filter

Only consider OpenCL platforms whose name contains this text (case-insensitive), e.g. rusticl or Portable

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

*i.hypro.L2a.reflectance* corrects an L1a radiance cube (from *i.hypro.L1a.merge*) for the atmosphere. Its output, the surface reflectance cube, is the L2a product. It is the port of HyPro `AtmCorr.atm_corr_image`.

At each pixel, the lookup table resampled onto the cube's bands (from *i.hypro.L2a.lutresample*) is interpolated linearly at the pixel's water vapour, visibility, view zenith and relative azimuth, at the table's albedo nodes 0, 0.5 and 1. These give the path radiance L0, the spherical albedo S and the flux term F of

L = L0 + F ρ / (1 − S ρ)

which is inverted for the surface reflectance ρ of every band.

The visibility is a map (**visibility**, from *i.hypro.L2a.visibility*) or one value (**visibility_value**, km); so is the water vapour (**water_vapour**, from *i.hypro.L2a.watervapour*, or **water_vapour_value**, mm). A null pixel of either map takes the map's mean over the valid pixels. With **blue**, the visibility retrieved at the blue band applies below 470 nm and is blended linearly with the red one up to 660 nm (the blue DDV constraint of *i.hypro.L2a.visibility*). The relative azimuth is \|sun azimuth − view azimuth\| folded to 0-180°, from `<angles>_vaa` and `<angles>_saa` (*i.hypro.L1a.angles*). Parameters beyond the table's grid take the value at its end.

Bands marked invalid in the cube's metadata (the water absorption bands of *i.hypro.L1a.merge*) are null. Negative reflectance, and reflectance above 1, are kept; **-c** clips to 0-1. **-o** replaces visibility and water vapour values more than two standard deviations from the mean by the mean.

**-p** reproduces HyPro: **-c** and **-o**, the parameters clamped 0.1 inside the table's grid, and HyPro's water absorption bands (1340-1440, 1800-1980 nm and from 2460 nm) set to 0.

Pixels without a view angle, or null or zero in **mask**, are null. The metadata is the L1a cube's, as surface reflectance of product level L2a, with the table and the visibility and water vapour used under `extended_metadata.atmosphere`.

The rows are read in blocks within **memory**; the pixels of a block are corrected in parallel, one OpenCL work-item per pixel on a GPU or CPU device (**device**, **platform**; the table stays on the device), or with OpenMP threads (**nprocs**). **device**=auto takes an OpenCL GPU, then an OpenCL CPU, then OpenMP. The OpenCL kernel computes in single precision and gives the OpenMP (double precision) reflectance within 1e-5.

The output cube keeps **precision** mantissa bits of each value (14 by default; **precision**=max for lossless): the other bits are zeroed, a change of less than 2\<sup\>-14\</sup\> (6.1e-5) of the value, far below the sensor noise, and the lossless tile compression then stores the cube in about two thirds of the space (Hourtin SWIR radiance: 1.9 instead of 2.8 GB). Fewer bits save a little more (12 bits: 2.4e-4, 1.8 GB). Nulls are unchanged.

## <span id="notes">NOTES</span>

HyPro's lookup table is computed at one ground altitude, so the correction has no elevation dimension.

## <span id="examples">EXAMPLES</span>

<div class="code">

    i.hypro.L2a.reflectance input=hourtin_d2f4_02_L1a \
        lut=hypro/hourtin_d2f4_02_atmlut_L1a angles=hourtin_d2f4_02_vnir \
        visibility=hourtin_d2f4_02_vis water_vapour=hourtin_d2f4_02_wvc \
        mask=hourtin_d2f4_02_L1a_mask output=hourtin_d2f4_02_L2a memory=3000

</div>

## <span id="see-also">SEE ALSO</span>

*[i.hypro](i.hypro.html), [i.hypro.L1a.angles](i.hypro.L1a.angles.html), [i.hypro.L2a.lutresample](i.hypro.L2a.lutresample.html), [i.hypro.L2a.visibility](i.hypro.L2a.visibility.html), [i.hypro.L2a.watervapour](i.hypro.L2a.watervapour.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.hypro.L2a.reflectance source code](https://github.com/OSGeo/grass-addons/tree/dev/i.hypro/i.hypro.L2a.reflectance) ([history](https://github.com/OSGeo/grass-addons/commits/dev/i.hypro/i.hypro.L2a.reflectance))

Latest change: Tuesday Sep 29 20:39:10 2026 in commit: 0dd73d220dbc86c5a24ba1daee25f335e1649000

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
