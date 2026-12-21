<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hypro.L1a.smile*** - Writes the smile table of a pushbroom camera: from its settings file, or detected from its radiance and the atmospheric lookup table.

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [smile](keywords.html#smile), [calibration](keywords.html#calibration), [L1a](keywords.html#L1a)

## SYNOPSIS

<div id="name">

**i.hypro.L1a.smile**  

</div>

**i.hypro.L1a.smile --help**  

<div id="synopsis">

**i.hypro.L1a.smile** \[-**p**\] **input**=*name* \[**settings**=*name*\] \[**preclass**=*name*\] \[**angles**=*string*\] \[**lut**=*name*\] \[**fwhm**=*string*\] **output**=*name* \[**features**=*name*\] \[**average**=*name*\] \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-p**  
Average only positive radiance, as HyPro (default: all land values, without bias)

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
Radiance cube of one camera, before smile correction (i.hypro.L1a.radiance)

**settings**=*name*  
HySpex settings file (.set) of the camera: the smile is its spectral_calibration_matrix (no detection)

**preclass**=*name*  
Pre-classification (i.hypro.L1a.preclass): the land pixels are averaged

**angles**=*string*  
Base name of the angle rasters (i.hypro.L1a.angles)

**lut**=*name*  
Atmospheric lookup table (i.hypro.L1a.atmlut)

**fwhm**=*string*  
Nominal band widths

Options: *metadata, spacing*

Default: *metadata*

**metadata**: From the cube's metadata (the settings file)

**spacing**: From the band spacing, as HyPro

**output**=*name* **\[required\]**  
Smile table: centre wavelength and width of every band in every column (ENVI, HyPro \_SmileEffect layout)

**features**=*name*  
Shifts found at each absorption feature and column (ENVI, HyPro \_SmileEffectAtAtmFeatures layout)

**average**=*name*  
Column-averaged radiance with its angles (ENVI, HyPro \_AvgRdn layout)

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
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.hypro.L1a.smile* writes the smile table of a pushbroom camera: the centre wavelength and the width of every band in every detector column. *i.hypro.L1a.desmile* applies it.

\### From the settings file (recommended)

With **settings**, the table comes from the camera's own calibration. The HySpex settings file (`.set`) holds a `spectral_calibration_matrix`: the centre wavelength of every band at every detector column (bands x samples of the raw cube, as little-endian doubles in base64). The width of every band and column is the file's `spectral_fwhm` (in detector pixels, 1.5 on the Mjolnir cameras) times that column's local band spacing. The file must be for the cube's camera (serial number) and size (bands, samples). No radiance, class map or lookup table is needed.

The smile of the Mjolnir cameras is large: a parabola across the detector, zero at the centre column (where the matrix equals the nominal `spectral_calib`) and towards shorter wavelengths at both edges, up to 16 nm (13 bands) on the V-1240 and 43 nm (12 bands) on the S-620. On the Hourtin VNIR radiance, the O2-A absorption minimum drifts from 760.8 nm at the centre column to 772 nm at the edges with the nominal wavelengths, and stays at 760.1-761.4 nm in every column with the matrix.

The binary header of the `.hyspex` image stores the same arrays after its dark frames and bad pixels: `spectral_fwhm` (one value per band), then the `spectral_calibration_matrix`. Reading that space as band x sample maps from its start puts them out of step by the band count.

\### Detected from the radiance

Without **settings**, the smile is detected from the radiance, following HyPro, after Gao et al. (2004):

1\. The radiance of the clear land pixels (class 5 of **preclass**, from *i.hypro.L1a.preclass*) is averaged down every detector column of the cube (**input**, radiance before smile correction), with the column's mean view zenith and relative azimuth (**angles**). 2. The water vapour of every column is found by fitting the 940 and 1130 nm water vapour windows with the lookup table (**lut**, from *i.hypro.L1a.atmlut*): LUT path radiance plus a quadratic continuum times the LUT surface term, at every water vapour node, refined between the best nodes. 3. For every solar or atmospheric absorption feature within the bands (Fraunhofer lines at 429 to 586 nm, O2 at 686, 762 and 1268 nm, H2O at 820, 940, 1130 and 1470 nm, CO2 at 1572, 2004 and 2055 nm, CH4 at 2317 and 2420 nm), and every column, the shift of the band centres and widths that best matches the column's continuum-removed radiance to the LUT radiance (albedo 0.5, visibility 40 km) is found by minimisation (BFGS). Shifts above 10 nm are replaced from the neighbouring columns. 4. The shifts are smoothed across the columns (a polynomial of degree 4 for the centres, 5 for the widths) and interpolated across the wavelengths from the features to every band (cubic spline, held constant beyond the first and last feature).

The averaged radiance includes every land value; with **-p**, only the positive ones, as HyPro (which biases dark bands upwards). The nominal band widths come from the cube's metadata (**fwhm**=metadata) or, as in HyPro, from the band spacing. **features** writes the shifts found at every feature (HyPro `_SmileEffectAtAtmFeatures`), **average** the column-averaged radiance and angles (HyPro `_AvgRdn`).

\### Output

The table (**output**) is an ENVI file, float32, band-sequential, with the bands as lines and the detector columns as samples, its first band the centre wavelength of every band in every column, its second the band width, as HyPro's `_SmileEffect`.

## <span id="notes">NOTES</span>

The detection's LUT interpolation, water vapour fit, cost function, smoothing and interpolation are those of HyPro `SmileEffect.detect_smile_effect` and `WVC.spectral_fit_wvc`; the minimisation and least squares are implemented here, so the detected table matches HyPro within a tolerance rather than bit for bit. The detection is capped at 10 nm per feature, below the Mjolnir smile at the detector edges: prefer **settings**.

At least four absorption features must fall within the bands for the detection.

## <span id="examples">EXAMPLES</span>

<div class="code">

    i.hypro.L1a.smile input=hourtin_d2f4_02_vnir_rdn \
        settings=calibration/settings/Mjolnir_V1240_SN5106_Plane_2025-06-02T104907.set \
        output=hypro/vnir_smile_vendor
    i.hypro.L1a.desmile input=hourtin_d2f4_02_vnir_rdn \
        smile=hypro/vnir_smile_vendor output=hourtin_d2f4_02_vnir_rdn_ds

</div>

## <span id="references">REFERENCES</span>

- Gao B-C, Montes MJ & Davis CO (2004). Refinement of wavelength calibrations of hyperspectral imaging data using a spectrum-matching technique. Remote Sensing of Environment 90(4): 424–433.

## <span id="see-also">SEE ALSO</span>

*[i.hypro](i.hypro.html), [i.hypro.L1a.atmlut](i.hypro.L1a.atmlut.html), [i.hypro.L1a.desmile](i.hypro.L1a.desmile.html), [i.hypro.L1a.preclass](i.hypro.L1a.preclass.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.hypro.L1a.smile source code](https://github.com/OSGeo/grass-addons/tree/dev/i.hypro/i.hypro.L1a.smile) ([history](https://github.com/OSGeo/grass-addons/commits/dev/i.hypro/i.hypro.L1a.smile))

Latest change: Tuesday Sep 29 20:32:17 2026 in commit: 2aabe890f0c9c424bc800e9d054a353b6baad74b

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
