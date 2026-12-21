<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.iirs.correct*** - Thermal emission correction for Chandrayaan-2 IIRS Level-2 radiance (Verma et al. 2022).

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [thermal correction](keywords.html#thermal%20correction), [Chandrayaan-2](keywords.html#Chandrayaan-2), [IIRS](keywords.html#IIRS), [Moon](keywords.html#Moon), [planetary](keywords.html#planetary)

## SYNOPSIS

<div id="name">

**p.iirs.correct**  

</div>

**p.iirs.correct --help**  

<div id="synopsis">

**p.iirs.correct** \[-**g**\] **input**=*name* **output**=*name* \[**solar_flux**=*string*\] \[**emissivity**=*float*\] \[**wave_lo**=*float*\] \[**wave_hi**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-g**  
Create output imagery group (adds all reflectance bands to the named output group via i.group)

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
IIRS L2 radiance imagery group (256 bands from ISSDC ENVI file)

All 256 IIRS bands must be present in group order (band 1 = 712 nm). Import via r.in.gdal from ISSDC ENVI cube and add bands to imagery group with i.group.

**output**=*name* **\[required\]**  
Output raster base name

Produces \<output\>.b001..\<output\>.bNNN thermally-corrected reflectance maps (800-5000 nm subset) plus \<output\>.temp temperature raster.

**solar_flux**=*string*  
Solar irradiance spectrum file (optional)

Two-column ASCII file: wavelength_nm, solar_irradiance. Must cover all 256 IIRS bands (712-5010 nm). If omitted, the bundled IIRS solar reference spectrum is used.

**emissivity**=*float*  
Surface emissivity (0-1)

Assumed constant emissivity for the Planck thermal component. Default 0.95 follows Verma et al. (2022) for the lunar regolith.

Default: *0.95*

**wave_lo**=*float*  
Lower wavelength bound (nm) for temperature retrieval window

Temperature is estimated by Planck-function inversion across \[wave_lo, wave_hi\]. Default 4500-4874 nm is the thermal region used in Verma et al. (2022).

Default: *4500*

**wave_hi**=*float*  
Upper wavelength bound (nm) for temperature retrieval window

Default: *4874*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#input-data" class="toc">INPUT DATA</a>
- <a href="#output-files" class="toc">OUTPUT FILES</a>
- <a href="#parameters" class="toc">PARAMETERS</a>
- <a href="#flags" class="toc">FLAGS</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*p.iirs.correct* applies the thermal emission correction algorithm of Verma, Chauhan & Chauhan (2022) to a Chandrayaan-2 Imaging Infrared Spectrometer (IIRS) Level-2 radiance imagery group, producing thermally corrected reflectance and a per-pixel surface temperature map.

The algorithm:

1.  Estimates surface temperature per pixel by inverting the Planck function in the 4500–4874 nm thermal window (configurable via `wave_lo=`/`wave_hi=`).
2.  Computes the blackbody thermal emission spectrum at that temperature.
3.  Subtracts the thermal component from the measured radiance and divides by the solar irradiance to obtain reflectance: `R = π(L − ε·B_T) / F_solar`.
4.  Applies empirical per-band correction coefficients (Verma et al. 2022, Table S1, 240 values for the 800–5000 nm output window).
5.  Smooths each spatial pixel's spectrum with a 3-point moving average.

The first 7 and last 2 of the 256 IIRS bands are discarded (known detector-edge artefacts). Only the 800–5000 nm output window is written.

## <span id="input-data">INPUT DATA</span>

IIRS Level-2 data is distributed by the Indian Space Research Organisation (ISRO) through the ISSDC portal (issdc.gov.in) and requires user registration. Files are in ENVI format. Import one cube with *r.in.gdal*, then collect all 256 bands into an imagery group with *i.group*:

<div class="code">

    # Split all 256 bands on import
    r.in.gdal -r input=ch2_iirs_nbl_20191012T0722_v01.img output=iirs_rad

    # Collect into group (bands are named iirs_rad.1 .. iirs_rad.256)
    i.group group=iirs_rad \
        input=$(g.list type=raster pattern="iirs_rad.*" separator=,)

</div>

## <span id="output-files">OUTPUT FILES</span>

| Map                               | Content                                                         |
|-----------------------------------|-----------------------------------------------------------------|
| `<output>.b001` … `<output>.bNNN` | Thermally-corrected reflectance, one map per band (800–5000 nm) |
| `<output>.temp`                   | Per-pixel surface temperature (K), coloured `bcyr`              |

When `-g` is set, all reflectance maps are also collected into an imagery group named `<output>`.

## <span id="parameters">PARAMETERS</span>

| Parameter     | Default  | Description                                                  |
|---------------|----------|--------------------------------------------------------------|
| `input=`      | required | Imagery group with 256 IIRS L2 radiance bands                |
| `output=`     | required | Output raster base name                                      |
| `solar_flux=` | bundled  | Two-column ASCII file: wavelength_nm, irradiance (256 rows)  |
| `emissivity=` | 0.95     | Surface emissivity assumed constant (lunar regolith default) |
| `wave_lo=`    | 4500     | Lower bound (nm) of the temperature retrieval window         |
| `wave_hi=`    | 4874     | Upper bound (nm) of the temperature retrieval window         |

## <span id="flags">FLAGS</span>

| Flag | Effect                                                       |
|------|--------------------------------------------------------------|
| `-g` | Create output imagery group containing all reflectance bands |

## <span id="notes">NOTES</span>

- The default solar irradiance spectrum bundled in the module is the two-column ASCII file distributed with the CH2IIRS QGIS plugin (Verma et al. 2022), covering all 256 IIRS bands from 712 to 5010 nm.
- Computation is fully vectorised with NumPy; processing time scales linearly with spatial extent, not with the per-pixel Python loop of the reference implementation.
- The emissivity is treated as spatially constant. For heterogeneous surfaces, run the module on sub-regions with different `emissivity=` values.
- The temperature map (`<output>.temp`) is the mean Planck-inversion temperature across the `wave_lo`–`wave_hi` window, not a kinetic temperature.

## <span id="example">EXAMPLE</span>

<div class="code">

    # Import and group a full IIRS scene
    r.in.gdal -r input=ch2_iirs_nbl_20191012T0722_orbit_00399_v01.img \
        output=iirs_rad
    i.group group=iirs_rad \
        input=$(g.list type=raster pattern="iirs_rad.*" separator=,)

    # Thermal correction with defaults (emissivity=0.95, bundled solar flux)
    p.iirs.correct input=iirs_rad output=iirs_corr -g

    # Inspect temperature
    r.univar map=iirs_corr.temp
    d.rast iirs_corr.temp

    # Use 3 µm hydration feature: band depth around 2800 nm in the output group
    p.mineral.indices input=iirs_corr body=moon indices=bd2800

</div>

## <span id="references">REFERENCES</span>

Verma, P.A., Chauhan, M., & Chauhan, P. (2022). Lunar surface temperature estimation and thermal emission correction using Chandrayaan-2 imaging infrared spectrometer data for H₂O & OH detection using 3 µm hydration feature. *Icarus*, 383, 115075. <https://doi.org/10.1016/j.icarus.2022.115075>

## <span id="see-also">SEE ALSO</span>

*p.in.archive*, *p.mineral.indices*, *p.spec.pca*, *i.group*, *r.in.gdal*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.iirs.correct source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.iirs.correct) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.iirs.correct))

Latest change: Tuesday Jun 30 08:21:40 2026 in commit: 9258049543a19b6d83ff1fba1c8bc7c0112307d9

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
