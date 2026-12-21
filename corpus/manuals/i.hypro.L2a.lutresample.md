<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hypro.L2a.lutresample*** - Resamples an atmospheric lookup table onto the bands of a cube.

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [atmospheric correction](keywords.html#atmospheric%20correction), [libRadtran](keywords.html#libRadtran), [L2a](keywords.html#L2a)

## SYNOPSIS

<div id="name">

**i.hypro.L2a.lutresample**  

</div>

**i.hypro.L2a.lutresample --help**  

<div id="synopsis">

**i.hypro.L2a.lutresample** \[-**p**\] **lut**=*name* **input**=*name* **output**=*name* \[**fwhm**=*string*\] \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-p**  
Weight the table wavelengths as HyPro (Gaussian sampled at each wavelength, whatever its spacing)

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

**lut**=*name* **\[required\]**  
Raw lookup table (i.hypro.L1a.atmlut, or HyPro \_RawALT), with \<lut\>.meta

**input**=*name* **\[required\]**  
Cube whose bands the table is resampled onto (its metadata)

**output**=*name* **\[required\]**  
Resampled lookup table (float32, HyPro \_ResampledALT layout), with \<output\>.meta

**fwhm**=*string*  
Band widths

Options: *metadata, spacing*

Default: *metadata*

**metadata**: From the cube's metadata (the settings file)

**spacing**: From the band spacing, as HyPro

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

*i.hypro.L2a.lutresample* resamples the raw atmospheric lookup table of a flight (from *i.hypro.L1a.atmlut*, or HyPro's `_RawALT`) onto the bands of a cube, usually the merged L1a radiance (from *i.hypro.L1a.merge*). The result is the table that *i.hypro.L2a.visibility*, *i.hypro.L2a.watervapour* and *i.hypro.L2a.reflectance* read, in HyPro's `_ResampledALT` layout.

The raw table holds libRadtran spectra (every albedo, water vapour, visibility, view zenith and relative azimuth node) on libRadtran's wavelengths: 2 nm steps, 0.5 nm in the water vapour windows. Each band is a Gaussian response of the band's centre wavelength and full width at half maximum. The table's spectra are taken as linear between its wavelengths, and each band value is the exact integral of the band response over that spectrum, divided by the integral of the response over the table's range. This is right on the uneven grid, and for bands narrower than the grid step.

With **-p**, the weights are HyPro's: the response is sampled at each table wavelength (averaged over ±0.5 nm) and the samples are normalised, whatever the spacing of the wavelengths. The denser 0.5 nm samples then weigh four times as much as the 2 nm ones, which pulls the bands next to the water vapour windows towards them.

The band widths come from the cube's metadata (**fwhm**=metadata), which *i.hypro.L0.import* records from the HySpex settings file, or from the band spacing (**fwhm**=spacing, as HyPro), the mean of the gaps to the neighbouring bands. On a merged cube, the spacing is taken on each side of the splice separately; a merged cube with interleaved bands (no splice) has no meaningful spacing and is refused.

A band centred outside the table's wavelengths is left as NaN when the cube marks it invalid (the absorption bands of *i.hypro.L1a.merge*, above 2467 nm); a valid band outside the table is an error. With **-p**, every band is resampled from what the table holds, as HyPro does.

The output metadata (`<output>.meta`) is that of the raw table with the new `shape` and `WAVE`, followed by the band widths (`FWHM`), their source (`FWHM_SOURCE`), the weighting (`RESAMPLING`) and the raw table's path (`RAW_LUT`). HyPro's `read_binary_metadata` reads it.

## <span id="notes">NOTES</span>

With **-p** and the same wavelengths and band widths, the output equals HyPro `AtmLUT.resample_atm_lut` bit for bit on the Hourtin table (12.8 million values), apart from one value one unit in the last place away (the summation order of HyPro's matrix product); the metadata text is identical up to the added keys.

On Hourtin, the exact weights differ from HyPro's by a median of 0.14 % over the bands, but by more than 5 % in 24 bands (absorption features, where a 2 nm table sampled by a band 2 to 5 nm wide is most sensitive to the weighting).

The HySpex settings file gives the band widths in detector pixels (1.5 on the Mjolnir V-1240 and S-620); *i.hypro.L0.import* records them in nm, 1.5 times the band spacing (about 1.9 nm for the V-1240 and 5.1 to 5.6 nm for the S-620). HyPro uses the band spacing itself.

## <span id="examples">EXAMPLES</span>

<div class="code">

    i.hypro.L2a.lutresample lut=hypro/hourtin_d2f4_02_atmlut \
        input=hourtin_d2f4_02_L1a output=hypro/hourtin_d2f4_02_atmlut_L1a

</div>

## <span id="see-also">SEE ALSO</span>

*[i.hypro](i.hypro.html), [i.hypro.L0.import](i.hypro.L0.import.html), [i.hypro.L1a.atmlut](i.hypro.L1a.atmlut.html), [i.hypro.L1a.merge](i.hypro.L1a.merge.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.hypro.L2a.lutresample source code](https://github.com/OSGeo/grass-addons/tree/dev/i.hypro/i.hypro.L2a.lutresample) ([history](https://github.com/OSGeo/grass-addons/commits/dev/i.hypro/i.hypro.L2a.lutresample))

Latest change: Tuesday Sep 29 12:04:00 2026 in commit: a0e670fa43d695f6a3050d7958b2a8cc15be4c90

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
