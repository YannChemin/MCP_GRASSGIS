<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hypro.L1a.preclass*** - Pre-classifies a radiance cube in sensor geometry: shadow, land, snow/ice, water (and clouds for airborne flights).

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [classification](keywords.html#classification), [L1a](keywords.html#L1a)

## SYNOPSIS

<div id="name">

**i.hypro.L1a.preclass**  

</div>

**i.hypro.L1a.preclass --help**  

<div id="synopsis">

**i.hypro.L1a.preclass** **input**=*name* \[**partner**=*name*\] \[**registration**=*string*\] \[**platform**=*string*\] \[**angles**=*string*\] \[**partner_angles**=*string*\] \[**sza**=*float*\] \[**date**=*YYYY-MM-DD*\] \[**solar_spectrum**=*name*\] \[**fwhm**=*string*\] **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Radiance cube of one camera (i.hypro.L1a.radiance)

**partner**=*name*  
Radiance cube of the other camera, for the key bands this one lacks (drone rules)

**registration**=*string*  
Base name of the registration of input on partner (i.hypro.L1a.registration)

**platform**=*string*  
Rule set

Options: *drone, airborne*

Default: *drone*

**drone**: Below any cloud: shadow, land, snow/ice, water

**airborne**: ATCOR rules with cloud, cloud shadow, cirrus and haze

**angles**=*string*  
Base name of the angle rasters (i.hypro.L1a.angles), for the sun zenith of each line

**partner_angles**=*string*  
Base name of the angle rasters of the partner camera (with angles= and partner=)

**sza**=*float*  
One sun zenith angle for the whole image, as HyPro (degrees)

**date**=*YYYY-MM-DD*  
UTC acquisition date (default: from the cube)

**solar_spectrum**=*name*  
Solar irradiance spectrum, wavelength (nm) and mW/(m2 nm) (default: Kurucz 1992, as HyPro)

**fwhm**=*string*  
Band widths for the solar irradiance

Options: *metadata, spacing*

Default: *metadata*

**metadata**: From the cube's metadata (the settings file)

**spacing**: From the band spacing, as HyPro

**output**=*name* **\[required\]**  
Pre-classification, in sensor geometry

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

*i.hypro.L1a.preclass* pre-classifies a radiance cube (from *i.hypro.L1a.radiance*) in sensor geometry, from the apparent reflectance at a few key wavelengths: blue 470, green 550, red 660, NIR 850, cirrus 1380, SWIR1 1650 and SWIR2 2200 nm, each taken from the closest band within 20 nm. The apparent reflectance is π L d² / (E0 cos θs), with the sun-Earth distance d of the date, the solar irradiance E0 of the band (Kurucz 1992 spectrum weighted by the band's Gaussian response, or **solar_spectrum**) and the sun zenith θs of each line (**angles**) or of the whole image (**sza**).

With **platform**=drone (default), for flights below any cloud:

- water (17): NIR \< 0.05 and SWIR1 \< 0.03;
- snow/ice (7): (blue \> 0.22 and NDSI \> 0.60) or (green \> 0.22, NDSI \> 0.25 and SWIR2 \< 0.5 green), with NDSI = (green − SWIR1)/(green + SWIR1);
- shadow (1), over any other class: green \< 0.01;
- land (5): the rest.

A camera covering only the VNIR or only the SWIR key wavelengths takes the others from the other camera (**partner**) at the pixel given by the registration (**registration**, from *i.hypro.L1a.registration*). Pixels without a partner pixel, or a camera without partner, use the camera's own water test (NIR or SWIR1) and no snow test.

With **platform**=airborne, the ATCOR rules of HyPro apply to the camera's own bands, with cloud, cloud shadow, cirrus and haze classes (class values and colours as HyPro).

Where a key band is null at a pixel (a bad detector pixel), the nearest band within 20 nm that is not null there is used; if there is none, the pixel is null.

## <span id="notes">NOTES</span>

With the same radiance, one sun zenith (**sza**) and band widths from the band spacing (**fwhm**=spacing), the classes equal HyPro `Classification.pre_classification` on every pixel of the Hourtin V1240 and S620 images, alone. With the partner camera, 99.6% (V1240) and 96.2% (S620) of the pixels are identical; every other pixel takes a different partner pixel, because HyPro finds it through the partner's GLT (*i.hypro.L1a.registration* explains the difference).

Differences from HyPro by default: the sun zenith of every line (**angles**), the band widths of the settings file (**fwhm**=metadata), the partner pixel of the registration, null rather than land where a key band has no data.

## <span id="examples">EXAMPLES</span>

<div class="code">

    i.hypro.L1a.preclass input=hourtin_d2f4_02_vnir_rdn \
        partner=hourtin_d2f4_02_swir_rdn \
        registration=hourtin_d2f4_02_vnir_to_swir \
        angles=hourtin_d2f4_02_vnir partner_angles=hourtin_d2f4_02_swir \
        output=hourtin_d2f4_02_vnir_preclass

</div>

## <span id="see-also">SEE ALSO</span>

*[i.hypro](i.hypro.html), [i.hypro.L1a.radiance](i.hypro.L1a.radiance.html), [i.hypro.L1a.registration](i.hypro.L1a.registration.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.hypro.L1a.preclass source code](https://github.com/OSGeo/grass-addons/tree/dev/i.hypro/i.hypro.L1a.preclass) ([history](https://github.com/OSGeo/grass-addons/commits/dev/i.hypro/i.hypro.L1a.preclass))

Latest change: Tuesday Sep 29 07:09:19 2026 in commit: 318b16f28d2dec6beee04500c8558613720aa15f

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
