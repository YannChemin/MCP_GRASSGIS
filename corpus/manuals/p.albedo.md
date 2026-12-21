<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.albedo*** - Compute planetary surface albedo.  
Scales a photometrically corrected planetary raster to albedo units using the specified photometric model. The output is the ratio of the corrected reflectance to the model's standard-condition value (geometric albedo). Use -b for an approximation to Bond (spherical) albedo.

## KEYWORDS

[Planetary](Planetary.html), [Photometric Analysis](topic_Photometric_Analysis.html), [albedo](keywords.html#albedo), [photometry](keywords.html#photometry)

## SYNOPSIS

<div id="name">

**p.albedo**  

</div>

**p.albedo --help**  

<div id="synopsis">

**p.albedo** \[-**b**\] **input**=*name* **output**=*name* \[**model**=*string*\] \[**k**=*float*\] \[**l**=*float*\] \[**wh**=*float*\] \[**hh**=*float*\] \[**b0**=*float*\] \[**hg1**=*float*\] \[**hg2**=*float*\] \[**theta**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-b**  
Approximate Bond (spherical) albedo via Lambert phase integral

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
Name of input raster map

**output**=*name* **\[required\]**  
Name for output raster map

**model**=*string*  
Photometric model (same as used in p.photomet)

Options: *lambert, lommelseeliger, lunarlambert, minnaert, hapkehen, hapkeleg, lunarlambertmcewen*

Default: *minnaert*

**k**=*float*  
Minnaert K exponent

Default: *1.0*

**l**=*float*  
LunarLambert L weight

Default: *1.0*

**wh**=*float*  
Hapke single-scatter albedo ω

Default: *0.5*

**hh**=*float*  
Hapke hh

Default: *0.0*

**b0**=*float*  
Hapke B0

Default: *0.0*

**hg1**=*float*  
Hapke hg1

Default: *0.0*

**hg2**=*float*  
Hapke hg2

Default: *0.0*

**theta**=*float*  
Hapke Θ

Default: *0.0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*p.albedo* converts a calibrated I/F (radiance factor) raster to geometric albedo or normal albedo using a photometric model from the `p_photomodel` library. The geometric albedo is defined as the ratio of the disk-integrated brightness at zero phase angle to that of a Lambertian disk of the same cross-section:

<div class="code">

    A_geom = π · (I/F at i=e=g=0)

</div>

The photometric model must match the one used for calibration. Model parameters (Hapke ω, h, B₀, θ̄; Minnaert k; LunarLambert L) are specified as module options.

Supported models: Lambert, LommelSeeliger, LunarLambert, Minnaert, HapkeHen, HapkeLeg, LunarLambertMcEwen.

## <span id="notes">NOTES</span>

For multi-band imagery (e.g. CRISM, OMEGA, VIMS), run *p.albedo* separately for each band using the corresponding I/F band and the same geometry backplanes.

## <span id="examples">EXAMPLES</span>

Compute normal albedo for a Lunar Reconnaissance Orbiter LROC NAC image:

<div class="code">

    p.albedo input=lroc_nac_if \
        incidence=lroc_incidence emission=lroc_emission phase=lroc_phase \
        model=LunarLambert l=0.5 output=lroc_albedo

</div>

## <span id="references">REFERENCES</span>

- Hapke, B. (1993). *Theory of Reflectance and Emittance Spectroscopy*. Cambridge University Press. ISBN 0-521-30789-9.

- Shkuratov, Y. et al. (2011). Optical measurements of the Moon as a tool to study its surface. *Planet. Space Sci.* 59(13):1326–1371. doi:[10.1016/j.pss.2011.06.011](https://doi.org/10.1016/j.pss.2011.06.011)

## <span id="see-also">SEE ALSO</span>

*[p.photomet](p.photomet.html), [p.phocube](p.phocube.html), [p.atcorr.hapke](p.atcorr.hapke.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.albedo source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.albedo) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.albedo))

Latest change: Wednesday Jun 10 16:04:42 2026 in commit: b1a0e1bb2af44a90ca4cb419a7e5a8776cd07058

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
