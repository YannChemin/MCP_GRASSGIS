<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.atcorr.hapke*** - Apply Hapke-model atmospheric correction to a planetary raster.  
Removes the effect of a thin planetary atmosphere (Mars, Titan) using one of four ISIS3-derived atmospheric scattering models (Isotropic1, Isotropic2, Anisotropic1, Anisotropic2). Requires per-pixel geometry backplanes from p.phocube.

## KEYWORDS

[Planetary](Planetary.html), [Photometric Analysis](topic_Photometric_Analysis.html), [atmospheric correction](keywords.html#atmospheric%20correction), [Hapke](keywords.html#Hapke), [Mars](keywords.html#Mars)

## SYNOPSIS

<div id="name">

**p.atcorr.hapke**  

</div>

**p.atcorr.hapke --help**  

<div id="synopsis">

**p.atcorr.hapke** **input**=*name* **output**=*name* **incidence**=*name* **emission**=*name* **phase**=*name* \[**model**=*string*\] \[**tau**=*float*\] \[**wha**=*float*\] \[**hnorm**=*float*\] \[**bha**=*float*\] \[**rho**=*float*\] \[**ah**=*float*\] \[**ab**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of input raster map

**output**=*name* **\[required\]**  
Name for output raster map

**incidence**=*name* **\[required\]**  
Incidence angle backplane \[deg\]

**emission**=*name* **\[required\]**  
Emission angle backplane \[deg\]

**phase**=*name* **\[required\]**  
Phase angle backplane \[deg\]

**model**=*string*  
Atmospheric scattering model

Options: *isotropic1, isotropic2, anisotropic1, anisotropic2*

Default: *isotropic1*

**tau**=*float*  
Atmospheric optical depth (tau) — Mars dust: 0.28–1.5

Default: *0.28*

**wha**=*float*  
Atmospheric dust single-scatter albedo (wha)

Default: *0.95*

**hnorm**=*float*  
Atmospheric shell thickness / planet radius

Default: *0.05*

**bha**=*float*  
Anisotropy parameter bha (Anisotropic models only)

Default: *0.85*

**rho**=*float*  
Surface albedo / reference albedo ratio rho

Default: *1.0*

**ah**=*float*  
Directional hemispheric albedo Ah (from photometric model)

Default: *0.5*

**ab**=*float*  
Bi-hemispheric albedo Ab

Default: *0.3*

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

*p.atcorr.hapke* applies atmospheric correction to a planetary raster using one of four Hapke radiative-transfer models from the `p_atmosmodel` library. The correction removes the contribution of atmospheric scattering and absorption, yielding a surface-leaving radiance factor I/F.

Atmospheric models:

| Model            | Description                                                   |
|------------------|---------------------------------------------------------------|
| **Isotropic1**   | Isotropic scattering, first-order approximation               |
| **Isotropic2**   | Isotropic scattering, Chandrasekhar H-function (second order) |
| **Anisotropic1** | Anisotropic (Henyey-Greenstein) scattering, first order       |
| **Anisotropic2** | Anisotropic scattering, H-function (second order)             |

Parameters:

- **tau** — Normal optical depth of atmosphere (τ)
- **wha** — Single-scatter albedo of atmospheric haze particles (ωₐ)
- **hga** — Henyey-Greenstein asymmetry factor for haze (gₐ, Anisotropic models)
- **bha** — Backscatter fraction (bₐ, Anisotropic models)
- **hnorm** — Normalisation atmospheric depth (h_norm)

## <span id="notes">NOTES</span>

The En and Ei integral tables are computed once per (tau, wha) pair and cached; changing only geometry parameters does not trigger recomputation.

For Mars, typical values are τ ≈ 0.3–1.5 (dust storm), ωₐ ≈ 0.9.

## <span id="examples">EXAMPLES</span>

Apply Isotropic2 atmospheric correction to a MOC-NA image:

<div class="code">

    p.atcorr.hapke input=moc_na_dn \
        incidence=moc_incidence emission=moc_emission \
        model=Isotropic2 tau=0.5 wha=0.92 output=moc_atcorr

</div>

## <span id="references">REFERENCES</span>

- Chandrasekhar, S. (1960). *Radiative Transfer*. Dover Publications. ISBN 0-486-60590-6.

- Hapke, B. (1993). *Theory of Reflectance and Emittance Spectroscopy*. Cambridge University Press. ISBN 0-521-30789-9.

- Ahmad, S.P. & Franz, G.W. (1984). Atmospheric effects on remote sensing. In: *Remote Sensing Yearbook*, pp. 31–61. Butterworths.

## <span id="see-also">SEE ALSO</span>

*[p.photomet](p.photomet.html), [p.albedo](p.albedo.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.atcorr.hapke source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.atcorr.hapke) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.atcorr.hapke))

Latest change: Wednesday Jun 10 16:04:42 2026 in commit: b1a0e1bb2af44a90ca4cb419a7e5a8776cd07058

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
