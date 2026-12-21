<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.photomet*** - Apply photometric correction to a planetary raster.  
Normalises a planetary raster to standard photometric conditions (i=e=g=0) using per-pixel geometry backplanes produced by p.phocube. Supported models: Lambert, LommelSeeliger, LunarLambert, Minnaert, HapkeHen, HapkeLeg, LunarLambertMcEwen.

## KEYWORDS

[Planetary](Planetary.html), [Photometric Analysis](topic_Photometric_Analysis.html), [photometry](keywords.html#photometry), [Hapke](keywords.html#Hapke), [Minnaert](keywords.html#Minnaert)

## SYNOPSIS

<div id="name">

**p.photomet**  

</div>

**p.photomet --help**  

<div id="synopsis">

**p.photomet** **input**=*name* **output**=*name* **model**=*string* **incidence**=*name* **emission**=*name* **phase**=*name* \[**k**=*float*\] \[**l**=*float*\] \[**wh**=*float*\] \[**hh**=*float*\] \[**b0**=*float*\] \[**hg1**=*float*\] \[**hg2**=*float*\] \[**theta**=*float*\] \[**bh**=*float*\] \[**ch**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**model**=*string* **\[required\]**  
Photometric model

Options: *lambert, lommelseeliger, lunarlambert, minnaert, hapkehen, hapkeleg, lunarlambertmcewen*

Default: *minnaert*

**incidence**=*name* **\[required\]**  
Incidence angle raster \[degrees\] from p.phocube

**emission**=*name* **\[required\]**  
Emission angle raster \[degrees\] from p.phocube

**phase**=*name* **\[required\]**  
Phase angle raster \[degrees\] from p.phocube

**k**=*float*  
Minnaert exponent K \[0.5–1.0\] (Minnaert model)

Default: *1.0*

**l**=*float*  
LunarLambert mixing weight L \[0–1\]

Default: *1.0*

**wh**=*float*  
Hapke single-scatter albedo ω (0,1\]

Default: *0.5*

**hh**=*float*  
Hapke opposition surge width h

Default: *0.0*

**b0**=*float*  
Hapke opposition surge amplitude B₀

Default: *0.0*

**hg1**=*float*  
Hapke HG asymmetry coeff hg1 (-1,1) (HapkeHen)

Default: *0.0*

**hg2**=*float*  
Hapke HG 2nd coeff hg2 \[0,1\] (HapkeHen)

Default: *0.0*

**theta**=*float*  
Hapke macroscopic roughness angle Θ \[0,90°\]

Default: *0.0*

**bh**=*float*  
Hapke Legendre coeff b1 \[-1,1\] (HapkeLeg)

Default: *0.0*

**ch**=*float*  
Hapke Legendre coeff b2 \[-1,1\] (HapkeLeg)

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

*p.photomet* normalises a calibrated planetary raster to standard photometric conditions (incidence i = emission e = phase g = 0°) using per-pixel geometry backplanes produced by *p.phocube*. The correction divides the measured radiance factor I/F by the photometric function evaluated at the actual geometry and multiplies by the function evaluated at the reference geometry.

Supported photometric models:

| Model                  | Formula (simplified)                               |
|------------------------|----------------------------------------------------|
| **Lambert**            | μ₀ / π                                             |
| **LommelSeeliger**     | μ₀ / (μ₀ + μ)                                      |
| **LunarLambert**       | L·μ₀/π + (1−L)·μ₀/(μ₀+μ)                           |
| **Minnaert**           | A₀ · μ₀ᵏ · μᵏ⁻¹                                    |
| **HapkeHen**           | Full Hapke with Henyey-Greenstein phase function   |
| **HapkeLeg**           | Full Hapke with Legendre polynomial phase function |
| **LunarLambertMcEwen** | Empirical lunar model (McEwen 1991)                |

where μ₀ = cos(i), μ = cos(e), g = phase angle.

## <span id="notes">NOTES</span>

Hapke model parameters: **wh** (single-scatter albedo ω, 0–1), **hh** (opposition surge width h), **b0** (opposition surge amplitude B₀), **theta** (macroscopic roughness θ̄, degrees), **hg1**, **hg2** (Henyey-Greenstein asymmetry parameters), **bh**, **ch** (Legendre coefficients).

Pixels where μ₀ ≤ 0 or μ ≤ 0 (limb/terminator) are set to NULL.

## <span id="examples">EXAMPLES</span>

LunarLambert correction with mixing weight L=0.5:

<div class="code">

    p.photomet input=ctx_dn \
        incidence=ctx_incidence emission=ctx_emission phase=ctx_phase \
        model=LunarLambert l=0.5 output=ctx_ll

</div>

Full Hapke (Henyey-Greenstein) correction for a Mars surface:

<div class="code">

    p.photomet input=hrsc_nd3 \
        incidence=hrsc_i emission=hrsc_e phase=hrsc_g \
        model=HapkeHen wh=0.52 hh=0.06 b0=1.5 theta=20.0 \
        hg1=0.213 hg2=0.4 output=hrsc_hapke

</div>

## <span id="references">REFERENCES</span>

- Hapke, B. (1981). Bidirectional reflectance spectroscopy 1. Theory. *J. Geophys. Res.* 86(B4):3039–3054. doi:[10.1029/JB086iB04p03039](https://doi.org/10.1029/JB086iB04p03039)

- Hapke, B. (1984). Bidirectional reflectance spectroscopy 3. Correction for macroscopic roughness. *Icarus* 59(1):41–59. doi:[10.1016/0019-1035(84)90054-X](https://doi.org/10.1016/0019-1035(84)90054-X)

- Hapke, B. (2002). Bidirectional reflectance spectroscopy 5. The coherent backscatter opposition effect. *Icarus* 157(2):523–534. doi:[10.1006/icar.2002.6853](https://doi.org/10.1006/icar.2002.6853)

- Minnaert, M. (1941). The reciprocity principle in lunar photometry. *Astrophysical Journal* 93:403–410. doi:[10.1086/144279](https://doi.org/10.1086/144279)

- Henyey, L.G. & Greenstein, J.L. (1941). Diffuse radiation in the galaxy. *Astrophysical Journal* 93:70–83. doi:[10.1086/144246](https://doi.org/10.1086/144246)

- McEwen, A.S. (1991). Photometric functions for photoclinometry and other applications. *Icarus* 92:298–311. doi:[10.1016/0019-1035(91)90053-V](https://doi.org/10.1016/0019-1035(91)90053-V)

## <span id="see-also">SEE ALSO</span>

*[p.phocube](p.phocube.html), [p.photrim](p.photrim.html), [p.albedo](p.albedo.html), [p.atcorr.hapke](p.atcorr.hapke.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.photomet source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.photomet) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.photomet))

Latest change: Wednesday Jun 10 16:04:42 2026 in commit: b1a0e1bb2af44a90ca4cb419a7e5a8776cd07058

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
