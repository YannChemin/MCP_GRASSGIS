<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hypro.L1a.merge*** - Merges the radiance of a VNIR and a SWIR camera into one cube in the VNIR sensor geometry.

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [merge](keywords.html#merge), [L1a](keywords.html#L1a)

## SYNOPSIS

<div id="name">

**i.hypro.L1a.merge**  

</div>

**i.hypro.L1a.merge --help**  

<div id="synopsis">

**i.hypro.L1a.merge** **vnir**=*name* **swir**=*name* **registration**=*string* \[**splice**=*string*\] **output**=*name* \[**memory**=*memory in MB*\] \[**precision**=*bits*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**vnir**=*name* **\[required\]**  
Radiance cube of the camera whose geometry the output keeps (VNIR)

**swir**=*name* **\[required\]**  
Radiance cube of the other camera (SWIR)

**registration**=*string* **\[required\]**  
Base name of the registration of vnir on swir (i.hypro.L1a.registration)

**splice**=*string*  
Wavelength (nm) where the spectrum passes from vnir to swir (default: the middle of their overlap), or none to keep every band of both, as HyPro

**output**=*name* **\[required\]**  
Merged cube (L1a); \<output\>\_mask marks the pixels with both spectra

**memory**=*memory in MB*  
Maximum memory to be used (in MB)

Cache size for raster rows

Default: *300*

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

*i.hypro.L1a.merge* merges the radiance of the two cameras of a flight, VNIR (**vnir**) and SWIR (**swir**), into one cube, the L1a product, in the sensor geometry of the VNIR camera. Every VNIR pixel takes the spectrum of the SWIR pixel that sees the same ground, given by the registration of the VNIR camera on the SWIR camera (**registration**, from *i.hypro.L1a.registration*).

The two spectra are joined at the **splice** wavelength: the VNIR bands below it, then the SWIR bands from it. By default the splice is the middle of the wavelength range the two cameras share; `splice=none` keeps every band of both cameras, interleaved by wavelength in the overlap, as HyPro does.

SWIR bands are null where a VNIR pixel has no SWIR partner (edges of the swaths, occlusions). `<output>_mask` marks the pixels that have both spectra.

The bands in the strong water vapour absorptions (1339–1438, 1808–1978 and from 2467 nm), where the at-sensor radiance is close to zero, are kept; the metadata marks them invalid (`bands.validity`). The output's metadata is the VNIR cube's, with the merged wavelengths and widths, product level L1a and the splice.

The output cube keeps **precision** mantissa bits of each value (14 by default; **precision**=max for lossless): the other bits are zeroed, a change of less than 2\<sup\>-14\</sup\> (6.1e-5) of the value, far below the sensor noise, and the lossless tile compression then stores the cube in about two thirds of the space (Hourtin SWIR radiance: 1.9 instead of 2.8 GB). Fewer bits save a little more (12 bits: 2.4e-4, 1.8 GB). Nulls are unchanged.

## <span id="notes">NOTES</span>

HyPro merges the two cameras in map geometry, after orthorectifying each one and averaging the SWIR onto the merged grid (`ImageMerging.merge_rdn`), and sets the absorption bands to zero. Here the merge happens in sensor geometry, so the L1a product is still in the geometry of the VNIR camera, as the ORUS product levels require; *i.hypro.L1b.ortho* orthorectifies it.

The smile correction (*i.hypro.L1a.desmile*) would come before the merge, while each camera's detector columns are still the image columns.

## <span id="examples">EXAMPLES</span>

<div class="code">

    i.hypro.L1a.merge vnir=hourtin_d2f4_02_vnir_rdn swir=hourtin_d2f4_02_swir_rdn \
        registration=hourtin_d2f4_02_vnir_to_swir output=hourtin_d2f4_02_L1a

</div>

## <span id="see-also">SEE ALSO</span>

*[i.hypro](i.hypro.html), [i.hypro.L1a.radiance](i.hypro.L1a.radiance.html), [i.hypro.L1a.registration](i.hypro.L1a.registration.html), [i.hypro.L1b.ortho](i.hypro.L1b.ortho.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.hypro.L1a.merge source code](https://github.com/OSGeo/grass-addons/tree/dev/i.hypro/i.hypro.L1a.merge) ([history](https://github.com/OSGeo/grass-addons/commits/dev/i.hypro/i.hypro.L1a.merge))

Latest change: Tuesday Sep 29 20:06:23 2026 in commit: d65d1ec098649a443c0dddf9bc6c5c5461e30fe5

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
