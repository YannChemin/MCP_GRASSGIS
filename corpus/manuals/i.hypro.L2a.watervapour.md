<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hypro.L2a.watervapour*** - Estimates the water vapour column of every pixel of an L1a cube by spectral fitting.

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [atmospheric correction](keywords.html#atmospheric%20correction), [water vapour](keywords.html#water%20vapour), [L2a](keywords.html#L2a)

## SYNOPSIS

<div id="name">

**i.hypro.L2a.watervapour**  

</div>

**i.hypro.L2a.watervapour --help**  

<div id="synopsis">

**i.hypro.L2a.watervapour** \[-**p**\] **input**=*name* \[**estimate**=*string*\] \[**vnir**=*name*\] \[**swir**=*name*\] \[**registration**=*basename*\] \[**atmlut**=*name*\] \[**lut**=*name*\] **angles**=*basename* \[**mask**=*name*\] \[**visibility**=*float*\] \[**date**=*yyyy-mm-dd*\] \[**solar**=*name*\] **output**=*name* \[**windows**=*basename*\] \[**memory**=*memory in MB*\] \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-p**  
As HyPro (estimate=merged): windows across the splice of a merged cube, sub-grid minimum as if the water vapour nodes were evenly spaced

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
L1a radiance cube (i.hypro.L1a.merge): geometry, date and bright pixels, and the windows of estimate=merged

**estimate**=*string*  
Water vapour written to output

Options: *merged, both940, vnir940, swir940, swir1130*

Default: *merged*

**merged**: Mean of the merged cube's 940 and 1130 nm windows, as HyPro (lut=)

**both940**: Mean of the VNIR and SWIR cameras' 940 nm windows, 940-1000 nm (vnir=, swir=, registration=, atmlut=)

**vnir940**: VNIR camera's 940 nm window, 940-1000 nm (vnir=, atmlut=)

**swir940**: SWIR camera's 940 nm window, 940-1000 nm (swir=, registration=, atmlut=)

**swir1130**: SWIR camera's 1130 nm window, 1050-1220 nm (swir=, registration=, atmlut=)

**vnir**=*name*  
VNIR radiance cube merged into input (i.hypro.L1a.desmile or i.hypro.L1a.radiance)

**swir**=*name*  
SWIR radiance cube merged into input (i.hypro.L1a.desmile or i.hypro.L1a.radiance)

**registration**=*basename*  
Base name of the VNIR to SWIR registration (i.hypro.L1a.registration): \<registration\>\_row, \_col

**atmlut**=*name*  
Lookup table of i.hypro.L1a.atmlut, resampled here onto the cameras' bands

**lut**=*name*  
Lookup table resampled onto input's bands (i.hypro.L2a.lutresample), for estimate=merged

**angles**=*basename* **\[required\]**  
Base name of the angle maps of the cube's geometry (i.hypro.L1a.angles): \<angles\>\_sza

**mask**=*name*  
Pixels to use (non-null, non-zero), e.g. the merge's \<output\>\_mask

**visibility**=*float*  
Visibility (km) of the model

Default: *40*

**date**=*yyyy-mm-dd*  
Acquisition date (default: from the cube's metadata)

**solar**=*name*  
Solar irradiance spectrum (nm, mW/(m2 nm)); default: Kurucz 1992

**output**=*name* **\[required\]**  
Water vapour column (mm)

**windows**=*basename*  
Base name of the water vapour maps of every window fitted, fitted pixels only: \<windows\>\_940 and \_1130 (merged cube), \_vnir940, \_swir940, \_swir1130 (camera cubes)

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
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.hypro.L2a.watervapour* estimates the water vapour column (mm) of every pixel of an L1a cube (from *i.hypro.L1a.merge*) by spectral fitting over water vapour absorption windows. It is the port of HyPro `WVC.build_wvc_model` and `WVC.estimate_wvc`, with windows fitted on each camera's own radiance cube.

In each window, the radiance of a pixel is modelled as

L(λ) = L\<sub\>path\</sub\>(λ, W) + p(λ) L\<sub\>surf\</sub\>(λ, W)

where L\<sub\>path\</sub\> is the table's radiance at albedo 0, L\<sub\>surf\</sub\> the difference between albedo 1 and albedo 0 (the table's first view zenith and relative azimuth nodes, at the **visibility**, 40 km by default), and p a polynomial of degree 2 in the wavelength, the surface reflectance. For every water vapour node W of the table, p is fitted by least squares; the node with the smallest residual, refined by the vertex of the parabola through it and its neighbours, is the pixel's water vapour in that window.

The windows:

- **VNIR 940 nm**: 940-1000 nm of the VNIR camera's cube (**vnir**).
- **SWIR 940 nm**: 940-1000 nm of the SWIR camera's cube (**swir**).
- **SWIR 1130 nm**: 1050-1220 nm of the SWIR camera's cube.
- **940 nm** and **1130 nm** of the merged cube (**input**), as HyPro: 880-1000 and 1050-1220 nm, each stopping at the splice, so that the 940 nm window is the VNIR camera's and the 1130 nm window the SWIR camera's (**-p**: HyPro's windows run across the splice, mixing the two cameras).

**estimate** chooses the output:

- **merged** (default): the mean of the merged cube's two windows, as HyPro, on the table resampled onto the merged cube's bands (**lut**, from *i.hypro.L2a.lutresample*).
- **both940**: the mean of the two cameras' 940 nm windows, the same wavelengths seen by each camera.
- **vnir940**, **swir940**, **swir1130**: one window.

The camera windows are fitted on the raw table of *i.hypro.L1a.atmlut* (**atmlut**), whose wavelengths are resampled onto each window's bands as *i.hypro.L2a.lutresample* does (the exact integral of each band's Gaussian response over the linearly interpolated table). The SWIR windows are fitted on the SWIR pixels and given to the L1a pixels through the VNIR to SWIR registration (**registration**, from *i.hypro.L1a.registration*); pixels without a SWIR partner have no SWIR window. The VNIR cube has the L1a cube's geometry. Every camera window whose inputs are given is fitted and reported, whatever the estimate.

A window needs at least 5 bands. Every band of a window must be positive for the pixel to be fitted there, except that up to a fifth of a camera window's bands (with 10 bands or more) may be null at either end, as the smile correction leaves them at the swath edges; the pixel is then fitted on the remaining bands.

The windows see the same water vapour column, so their differences tell how far the result can be trusted. The module reports the mean and standard deviation of the per-pixel differences over the pixels fitted in both windows: SWIR 940 − VNIR 940 nm (the cameras), SWIR 1130 − SWIR 940 nm (the windows), and 1130 − 940 nm on the merged cube. It warns when an estimate averages two windows whose mean difference exceeds 20 % of the mean water vapour. With **windows**, each fitted window's water vapour is also written, as `<windows>_vnir940`, `_swir940` and `_swir1130` (camera windows) and `<windows>_940` and `_1130` (merged cube), null where the window could not be fitted; the output's own name is a valid base name.

Only bright pixels are fitted, as in HyPro: apparent reflectance of the L1a cube above 0.01 at 470 nm and above 0.10 at 850 and 1600 nm (bands within 20 nm), with the sun zenith of each pixel (`<angles>_sza`, from *i.hypro.L1a.angles*), the solar irradiance (Kurucz 1992, or **solar**) over each band's width and the sun-Earth distance of the acquisition date (from the metadata, or **date**). The other pixels, and those that the estimate's windows could not fit, take the mean of the fitted ones. Pixels without a sun zenith, or null or zero in **mask**, are null.

With estimate=merged, the rows of the merged cube are read in blocks within **memory**. The camera windows read their bands whole: on Hourtin, 49 VNIR bands (1.7 GB) and 64 SWIR bands (0.5 GB).

## <span id="notes">NOTES</span>

The residual of each fit is computed from an orthonormal basis of the three model columns (the polynomial times L\<sub\>surf\</sub\>), which is HyPro's projector `I - A pinv(A)` without its per-node matrices.

**-p** (estimate=merged only) gives HyPro's windows and its sub-grid step, which assumes evenly spaced water vapour nodes (HyPro's default grid is not: 30, 40 mm). With a table resampled with *i.hypro.L2a.lutresample* **-p** (HyPro builds its model from the raw table with the same weights), a 200-line Hourtin crop gives HyPro's water vapour within 0.0005 mm at every pixel (median difference 5e-7 mm, the float32 rounding of the resampled table).

On Hourtin (18 November 2025, 12:58 UTC, radiance desmiled with the vendor smile tables), 61 % of the pixels are too dark for the fit (forest, water, shadows at a sun zenith of 66°). ERA5 gives 7.57 mm (hourly total column water vapour at the flight's time and place). The windows, over the same 3.35 million bright pixels:

| Window                           | Mean    | sd      | Pixels at 1 or 40 mm |
|----------------------------------|---------|---------|----------------------|
| VNIR 940 nm, 940-1000 nm         | 6.05 mm | 4.69 mm | 328,622              |
| SWIR 940 nm, 940-1000 nm         | 7.63 mm | 1.34 mm | 895                  |
| SWIR 1130 nm                     | 8.67 mm | 0.53 mm | 0                    |
| merged 940 nm (VNIR, 881-973 nm) | 6.18 mm | 0.97 mm | 108                  |
| merged, mean of 940 and 1130 nm  | 7.43 mm | 0.55 mm |                      |

The SWIR camera's 940 nm window is the closest to ERA5, and is the estimate of the Hourtin configuration. On the same 940-1000 nm, the VNIR camera's fit is unstable: 10 % of the pixels run to the table's ends. The VNIR camera is at the end of its range there, and the long-wavelength half of the absorption band alone leaves the fit poorly constrained; over 881-1000 nm, the VNIR window gives 6.29 ± 0.97 mm.

The windows disagree by more than the fit's scatter. On the merged cube, 1130 nm gives 2.49 ± 1.11 mm more than 940 nm, nearly the same over bare soil (2.77 mm), grassland (2.64 mm) and needleleaf forest (2.42 mm), so liquid water in the leaves, which absorbs within the 1130 nm window, does not explain it. Fitting at the retrieved mean visibility (33.92 km) instead of 40 km moves both windows by 0.02 mm. The gap splits into the camera (the SWIR camera's 940 nm window gives 1.35 mm more than the VNIR camera's over 881-1000 nm), the window (within the SWIR camera, 1130 nm gives 1.05 mm more than 940 nm) and the splice (0.11 mm). The VNIR and SWIR radiances differ in the same way where the cameras overlap: relative to the 974-996 nm shoulder, the SWIR camera sees the 940 nm band 7 % deeper than the VNIR camera.

## <span id="examples">EXAMPLES</span>

The Hourtin configuration: the SWIR camera's 940 nm window, with every window written:

<div class="code">

    i.hypro.L2a.watervapour input=hourtin_d2f4_02_L1a estimate=swir940 \
        vnir=hourtin_d2f4_02_vnir_rdn_ds swir=hourtin_d2f4_02_swir_rdn_ds \
        registration=hourtin_d2f4_02_vnir_to_swir \
        atmlut=hypro/hourtin_d2f4_02_atmlut_w1 angles=hourtin_d2f4_02_vnir \
        mask=hourtin_d2f4_02_L1a_mask output=hourtin_d2f4_02_wvc \
        windows=hourtin_d2f4_02_wvc
    r.mapcalc "hourtin_d2f4_02_wvc_diff = hourtin_d2f4_02_wvc_swir940 - hourtin_d2f4_02_wvc_vnir940"

</div>

HyPro's retrieval on the merged cube:

<div class="code">

    i.hypro.L2a.watervapour input=hourtin_d2f4_02_L1a estimate=merged -p \
        lut=hypro/hourtin_d2f4_02_atmlut_w1_L1a angles=hourtin_d2f4_02_vnir \
        mask=hourtin_d2f4_02_L1a_mask output=hourtin_d2f4_02_wvc_hypro \
        memory=3000

</div>

## <span id="see-also">SEE ALSO</span>

*[i.hypro](i.hypro.html), [i.hypro.L1a.angles](i.hypro.L1a.angles.html), [i.hypro.L1a.atmlut](i.hypro.L1a.atmlut.html), [i.hypro.L1a.registration](i.hypro.L1a.registration.html), [i.hypro.L2a.lutresample](i.hypro.L2a.lutresample.html), [i.hypro.L2a.visibility](i.hypro.L2a.visibility.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.hypro.L2a.watervapour source code](https://github.com/OSGeo/grass-addons/tree/dev/i.hypro/i.hypro.L2a.watervapour) ([history](https://github.com/OSGeo/grass-addons/commits/dev/i.hypro/i.hypro.L2a.watervapour))

Latest change: Wednesday Sep 30 23:49:14 2026 in commit: 38d3b9a9408ceadf2228d2f5fcb2cd49b1795a69

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
