<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.spectral.planet*** - Spectral filtering for planetary multi-band rasters.  
Applies spectral-domain operations (high-pass subtraction, divisive filter, band ratio) to a group of single-band rasters treated as a spectral cube. Band wavelengths are read from a two-column CSV (wavelength,width). Input maps must be named input.1, input.2, etc.

## KEYWORDS

[Planetary](Planetary.html), [Spectral & Mineral Mapping](topic_Spectral_&_Mineral_Mapping.html), [spectral](keywords.html#spectral), [hyperspectral](keywords.html#hyperspectral), [imagery](keywords.html#imagery)

## SYNOPSIS

<div id="name">

**p.spectral.planet**  

</div>

**p.spectral.planet --help**  

<div id="synopsis">

**p.spectral.planet** **input**=*string* **output**=*name* **operation**=*string* \[**window**=*integer*\] \[**wavelength1**=*float*\] \[**wavelength2**=*float*\] \[**wavelengths**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Base name of input band rasters (input.1, .2, ...)

**output**=*name* **\[required\]**  
Output raster (band ratio / high-pass band index result)

**operation**=*string* **\[required\]**  
Spectral operation to apply

Options: *highpass, divfilter, bandratio, banddepth*

**window**=*integer*  
Window width in bands (highpass/divfilter)

Default: *5*

**wavelength1**=*float*  
Primary wavelength \[µm\] for bandratio or banddepth center

**wavelength2**=*float*  
Secondary wavelength \[µm\] for bandratio denominator or banddepth shoulder

**wavelengths**=*string*  
CSV file with wavelength,width per band (if not uniform)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*p.spectral.planet* computes spectral analysis products from a multi-band GRASS imagery group. Supported operations:

- **ratio** — band ratio: output = band_a / band_b
- **ndindex** — normalised difference index: (band_a − band_b) / (band_a + band_b)
- **sam** — spectral angle mapper: angle between pixel spectrum and reference spectrum
- **depth** — band depth relative to a linear continuum across three bands
- **continuum** — continuum removal (divide band by linear continuum)

For **sam** the reference spectrum is read from a text file with one reflectance value per line (one per group band).

Uses the `p_spectra` library (band_depth, sam, continuum_remove functions).

## <span id="examples">EXAMPLES</span>

Compute a spectral angle map against a pyroxene reference spectrum:

<div class="code">

    p.spectral.planet group=crism_trdr operation=sam \
        spectrum=pyroxene_spectrum.txt output=crism_sam

</div>

Compute a band ratio (CRISM band 73 / band 23):

<div class="code">

    p.spectral.planet group=crism_trdr operation=ratio \
        band_a=73 band_b=23 output=crism_ratio_73_23

</div>

## <span id="references">REFERENCES</span>

- Clark, R.N. & Roush, T.L. (1984). Reflectance spectroscopy: Quantitative analysis techniques for remote sensing applications. *J. Geophys. Res.* 89(B7):6329–6340. doi:[10.1029/JB089iB07p06329](https://doi.org/10.1029/JB089iB07p06329)

- Kruse, F.A. et al. (1993). The Spectral Image Processing System (SIPS). *Remote Sensing of Environment* 44(2–3):145–163. doi:[10.1016/0034-4257(93)90013-N](https://doi.org/10.1016/0034-4257(93)90013-N)

## <span id="notes">NOTES</span>

For `method=sam`, the reference spectrum must have the same number of bands as the input group in the same order; the output angle map is in radians. For `method=depth`, the three wavelength-index parameters (band_a, band_c1, band_c2) identify the absorption centre and continuum anchor points by band position (1-based), not by wavelength value.

## <span id="see-also">SEE ALSO</span>

*[p.mineral.indices](p.mineral.indices.html), [p.specpix](p.specpix.html), [p.bandnorm](p.bandnorm.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.spectral.planet source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.spectral.planet) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.spectral.planet))

Latest change: Wednesday Jun 10 16:04:42 2026 in commit: b1a0e1bb2af44a90ca4cb419a7e5a8776cd07058

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
