<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.mineral.indices*** - Compute body-specific planetary mineral spectral indices.  
Calculates band-depth, band-ratio, integrated band-depth, or spectral-slope indices for mineral identification from multi-band imagery. body=mars: olivine, pyroxene, TiO2, FeO, mafic. body=moon: M3 IBD1000/IBD2000, R(1580/1250), BD(2800). body=mercury: MDIS maturity/mafic/slope. body=titan: VIMS 5.0/2.8/2.0/1.59/1.27 µm ratios. body=venus: VIRTIS 1.74/1.18 µm emission windows, BD(2.3µm). Input bands: .1, .2, …

## KEYWORDS

[Planetary](Planetary.html), [Spectral & Mineral Mapping](topic_Spectral_&_Mineral_Mapping.html), [spectral indices](keywords.html#spectral%20indices), [mineralogy](keywords.html#mineralogy), [CRISM](keywords.html#CRISM), [M3](keywords.html#M3), [MDIS](keywords.html#MDIS), [VIMS](keywords.html#VIMS), [VIRTIS](keywords.html#VIRTIS)

## SYNOPSIS

<div id="name">

**p.mineral.indices**  

</div>

**p.mineral.indices --help**  

<div id="synopsis">

**p.mineral.indices** \[**body**=*string*\] **input**=*string* **output**=*name* **index**=*string* \[**wavelengths**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**body**=*string*  
Target planetary body (selects the available index set)

Options: *mars, moon, mercury, titan, venus*

Default: *mars*

**mars**: Mars/generic — olivine, pyroxene, TiO2, FeO, mafic

**moon**: Moon/M3 — IBD1000, IBD2000, hydroxyl, BD(2800) + generic

**mercury**: Mercury/MDIS — maturity, mafic, spectral slope + generic

**titan**: Saturn's Titan/VIMS — 5.0/2.8/2.0/1.59/1.27 µm ratios + generic

**venus**: Venus/VIRTIS — 1.74/1.18 µm emission windows, BD(2.3µm) + generic

**input**=*string* **\[required\]**  
Base name of input band rasters (input.1, input.2, …)

**output**=*name* **\[required\]**  
Name for output raster map

**index**=*string* **\[required\]**  
Spectral index to compute (available choices depend on body=)

Options: *olivine, pyroxene, tio2, feo, mafic, ibd1000, ibd2000, r1580_1250, bd2800, r749_433, r996_749, spec_slope, r500_200, r280_200, r159_127, r1740_1300, r1180_1100, bd2300*

**wavelengths**=*string*  
CSV file with wavelength (µm) per band, one per line

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#index-algorithm-types" class="toc">Index algorithm types</a>
  - <a href="#body=mars-(default)" class="toc">body=mars (default)</a>
  - <a href="#body=moon-—-m3-(clark-et-al.-2011,-j.-geophys.-res.)" class="toc">body=moon — M3 (Clark et al. 2011, J. Geophys. Res.)</a>
  - <a href="#body=mercury-—-mdis-(denevi-et-al.-2009,-2016)" class="toc">body=mercury — MDIS (Denevi et al. 2009, 2016)</a>
  - <a href="#body=titan-—-vims-(soderblom-et-al.-2007,-icarus-194)" class="toc">body=titan — VIMS (Soderblom et al. 2007, Icarus 194)</a>
  - <a href="#body=venus-—-virtis-(meadows-&amp;-crisp-1996;-bézard-et-al.-2009)" class="toc">body=venus — VIRTIS (Meadows &amp; Crisp 1996; Bézard et al. 2009)</a>
- <a href="#parameters" class="toc">PARAMETERS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>

</div>

## <span id="description">DESCRIPTION</span>

*p.mineral.indices* computes body-specific planetary mineral spectral indices from multi-band raster imagery. The `body=` option selects the index set; generic indices (olivine, pyroxene, TiO2/FeO Clementine ratios) are available for all bodies.

Input bands must be named `<input>.1`, `<input>.2`, … (the standard GRASS imagery group convention used by p.in.archive, p.in.isis, p.spec.pca, etc.). Supply a `wavelengths=` CSV (one wavelength in µm per line) to correctly map band numbers to physical wavelengths; without it a 10 nm fallback grid starting at 0.4 µm is assumed, which is only valid for band-ratio indices.

### <span id="index-algorithm-types">Index algorithm types</span>

| Type                | Formula                               | Use case                        |
|---------------------|---------------------------------------|---------------------------------|
| Band depth (BD)     | `1 − R(λ_c) / interpolated_continuum` | Absorption feature strength     |
| Band ratio          | `R(λ_1) / R(λ_2)`                     | Compositional colour index      |
| Integrated BD (IBD) | `Σ BD(λ_i)` over a wavelength range   | Broad absorption intensity (M3) |
| Spectral slope      | `(R_hi/R_lo − 1) / (λ_hi − λ_lo)`     | Space-weathering / maturity     |

### <span id="body=mars-(default)">body=mars (default)</span>

| `index=`   | Formula                  | Sensitivity                      |
|------------|--------------------------|----------------------------------|
| `olivine`  | BD at 1.05 µm            | Mg-rich olivine absorption       |
| `pyroxene` | BD at 2.0 µm             | Low- and high-Ca pyroxene        |
| `tio2`     | R(415nm)/R(750nm)        | TiO2 content (Lucey et al. 2000) |
| `feo`      | R(950nm)/R(750nm)        | FeO content (Lucey et al. 2000)  |
| `mafic`    | IBD(1.05µm) + IBD(2.0µm) | Combined mafic mineral content   |

### <span id="body=moon-—-m3-(clark-et-al.-2011,-j.-geophys.-res.)">body=moon — M3 (Clark et al. 2011, J. Geophys. Res.)</span>

| `index=`     | Formula                                     | Sensitivity                         |
|--------------|---------------------------------------------|-------------------------------------|
| `ibd1000`    | IBD 0.82–1.19 µm (continuum 0.749→1.309 µm) | Olivine + LCP/HCP absorption        |
| `ibd2000`    | IBD 1.66–2.50 µm (continuum 1.579→2.499 µm) | HCP pyroxene absorption             |
| `r1580_1250` | R(1.58µm)/R(1.25µm)                         | OH/H2O overtone — hydroxyl minerals |
| `bd2800`     | BD at 2.8 µm                                | OH/H2O — lunar swirls and ice       |

Plus all body=mars indices.

### <span id="body=mercury-—-mdis-(denevi-et-al.-2009,-2016)">body=mercury — MDIS (Denevi et al. 2009, 2016)</span>

| `index=`     | Formula                        | Sensitivity                          |
|--------------|--------------------------------|--------------------------------------|
| `r749_433`   | R(749nm)/R(433nm)              | Maturity / space weathering          |
| `r996_749`   | R(996nm)/R(749nm)              | Mafic absorption (near-IR/visible)   |
| `spec_slope` | (R(996)/R(433)−1) / 0.563 µm⁻¹ | Spectral slope — colour unit mapping |

Plus all body=mars indices.

### <span id="body=titan-—-vims-(soderblom-et-al.-2007,-icarus-194)">body=titan — VIMS (Soderblom et al. 2007, Icarus 194)</span>

| `index=`   | Formula             | Sensitivity                       |
|------------|---------------------|-----------------------------------|
| `r500_200` | R(5.0µm)/R(2.0µm)   | Dark tholin-rich vs water ice     |
| `r280_200` | R(2.8µm)/R(2.0µm)   | Water ice (deep 2.0µm absorption) |
| `r159_127` | R(1.59µm)/R(1.27µm) | Hydrocarbon ice species           |

Plus all body=mars indices.

### <span id="body=venus-—-virtis-(meadows-&-crisp-1996;-bézard-et-al.-2009)">body=venus — VIRTIS (Meadows & Crisp 1996; Bézard et al. 2009)</span>

| `index=`     | Formula             | Sensitivity                    |
|--------------|---------------------|--------------------------------|
| `r1740_1300` | R(1.74µm)/R(1.30µm) | 1.74µm surface emission window |
| `r1180_1100` | R(1.18µm)/R(1.10µm) | 1.18µm surface emission window |
| `bd2300`     | BD at 2.3 µm        | CO2/surface 2.3µm window       |

Plus all body=mars indices.

## <span id="parameters">PARAMETERS</span>

| Parameter      | Default  | Description                                      |
|----------------|----------|--------------------------------------------------|
| `body=`        | mars     | Target body (selects the index set)              |
| `input=`       | required | Base name of input band rasters                  |
| `output=`      | required | Output raster (index values)                     |
| `index=`       | required | Spectral index to compute                        |
| `wavelengths=` |          | CSV of per-band wavelengths in µm (one per line) |

## <span id="examples">EXAMPLES</span>

Mars olivine band depth from a CRISM FRT imagery group:

<div class="code">

    p.mineral.indices body=mars input=crism_frt output=crism_olivine \
        index=olivine wavelengths=crism_vnir_wavelengths.csv

</div>

Moon IBD1000 from M3 Level 2 imagery group:

<div class="code">

    p.mineral.indices body=moon input=m3_L2 output=m3_ibd1000 \
        index=ibd1000 wavelengths=m3_wavelengths.csv

</div>

Mercury colour ratio from MDIS 8-filter cube:

<div class="code">

    p.mineral.indices body=mercury input=mdis_8f output=mdis_maturity \
        index=r749_433 wavelengths=mdis_wavelengths.csv

</div>

Titan dark-material index from VIMS cube:

<div class="code">

    p.mineral.indices body=titan input=vims_cube output=titan_dark \
        index=r500_200 wavelengths=vims_wavelengths.csv

</div>

## <span id="notes">NOTES</span>

- The `wavelengths=` CSV must have **one wavelength in µm per line** (no header, no commas). Band order must match the `<input>.N` band numbering.
- For IBD indices, the continuum is a straight line between the two shoulder wavelengths; individual band depths are summed with equal weights. For accurately spaced M3 data this matches the Clark 2011 formulation.
- The spectral slope (`spec_slope`) is normalised to R at the lower wavelength, expressed per µm. Positive = red slope (space-weathered/mature regolith).

## <span id="references">REFERENCES</span>

- Clark, R.N. et al. (2011). Detection and mapping of hydroxyls and water on the Moon using M3. *J. Geophys. Res.* 116:E00G16.
- Denevi, B.W. et al. (2009). The evolution of Mercury's crust. *Science* 324:613.
- Lucey, P.G. et al. (2000). Imaging of lunar surface maturity. *J. Geophys. Res.* 105(E8):20377–20386.
- Meadows, V.S. & Crisp, D. (1996). Ground-based near-infrared observations of the Venus nightside. *J. Geophys. Res.* 101(E2):4595–4622.
- Soderblom, L.A. et al. (2007). Correlations between Cassini VIMS spectra and RADAR SAR images. *Icarus* 194:265–277.

## <span id="see-also">SEE ALSO</span>

*p.spec.pca*, *p.spec.class*, *p.spec.library*, *p.spectral.planet*, *p.matter.bands*

## SOURCE CODE

Available at: [p.mineral.indices source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.mineral.indices) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.mineral.indices))

Latest change: Monday Jun 29 08:54:59 2026 in commit: 9260f4323c071396011bc03441bdce9429d1ec29

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
