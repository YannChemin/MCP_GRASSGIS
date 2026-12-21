# i.hyper.poppy

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/i.hyper.poppy`
> **Language**: make, python. Entry point: `i.hyper.poppy.py`.
> **Status**: local source; not necessarily published online.

Opium poppy (Papaver somniferum) detection — max-abundance map from built-in multi-stage spectral reference match in a hyperspectral 3D raster

## Interface (from parser directives / C definitions)

Flags:

- `-n` Only use bands marked valid (valid=1) in band metadata
- `-i` Info mode: print band coverage and built-in spectrum summary, then exit
- `-v` Verbose: print processing details and per-band information
- `-c` Apply convex-hull continuum removal to both reference and pixel spectra before matching
- `-p` Point mode: analyse a single pixel at coordinates= and print full per-method score table
- `-z` Normalize both reference and pixel spectra to unit sum (probability simplex) before matching; recommended with sid, jsd, bhatt

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input |  | yes |  |  | Input hyperspectral 3D raster (from i.hyper.import or i.hyper.atcorr) |
| output |  | yes |  |  | Output max-abundance raster map (0=no match, 1=perfect match to best poppy spectrum) |
| growth_stage | string | no |  | all | Poppy growth stage(s) to match against — before_flowering: vegetative canopy (Jia et al. 2011, optimal 438/528/736/754/1207 nm) / flowering: white-petal canopy (Jia et al. 2011, optimal 405/424/524/760/1974 nm) / harvesting: capsule+senescence canopy (Jia et al. 2011, optimal 468/726/746/982/1220/1689 nm) / leaf_healthy: asymptomatic leaf level (Calderón et al. 2014, 350–800 nm) / all: all four built-in spectra (default) |
| poppy_db |  | no |  |  | Optional supplementary poppy spectrum CSV (wavelength,reflectance per line) or JSON; appended to built-in spectra |
| method | string | no | yes | sam | Spectral similarity method(s) — sam: Spectral Angle Mapper / sid: Spectral Information Divergence / sid_sam: SID×tan(SAM) hybrid / ed: Euclidean Distance (L2) / sad: Spectral Absolute Difference (L1) / sca: Spectral Correlation Angle (Pearson r) / cr_sam: Continuum-Removed SAM / cr_ed: Continuum-Removed Euclidean Distance / gd1: 1st-Derivative Shape Matching / gd2: 2nd-Derivative Shape Matching / xcorr: Normalized Cross-Correlation (shift-tolerant) / dtw: Dynamic Time Warping / ssim: Spectral Structural Similarity Index / jsd: Jensen-Shannon Divergence / bhatt: Bhattacharyya Coefficient / mtf: Matched/Tuned Filter / cem: Constrained Energy Minimization / ensemble: Rank-based ensemble fusion / consensus: Full multi-method consensus with calibrated probability fusion (runs all base methods, see fusion_mode=) |
| fusion_mode | string | no |  | rank_product | Fusion strategy for consensus= method — rank_product: weighted geometric mean of rank fractions (default, robust) / fisher: Fisher chi-squared combined probability test (statistically rigorous) / stouffer: Stouffer weighted Z-score combination (handles diversity weights naturally) / group_product: geometric-mean AND within method-type groups then arithmetic-mean OR across groups / harmonic: harmonic mean (strictest, requires all methods to agree) / min: minimum across methods (absolute strictest) |
| agreement_threshold | double | no |  | 0.80 | Calibrated-probability threshold for per-pixel agreement count (consensus= only); fraction of methods that must exceed this to count as "agreeing" |
| output_prefix | string | no |  |  | Output map prefix for individual per-stage and per-method similarity maps (written alongside the main output) |
| resample | string | no |  | linear | Interpolation method for resampling reference spectrum to sensor wavelengths |
| normalize | string | no |  | none | Spectrum normalization before matching: none=raw reflectance; area=divide by band sum; max=divide by maximum; minmax=0-1 range; vector=unit L2 norm |
| shift_window | integer | no |  | 3 | Maximum band-shift window for shift-tolerant methods (xcorr, dtw); 0 disables shift tolerance |
| min_wavelength | double | no |  |  | Minimum wavelength to consider (nm); defaults to sensor range |
| max_wavelength | double | no |  |  | Maximum wavelength to consider (nm); defaults to sensor range |
| coordinates | string | no |  |  | East,North coordinates for single-pixel point analysis (requires -p flag) |

## Source map

- `i.hyper.poppy.py`: `_cleanup@429`, `_tmp@438`, `_load_g3d_lib@450`, `extract_band@478`, `_parse_wl_from_r3info@509`, `_convert_wl_nm@526`, `_load_hyper_json_bands@539`, `get_band_info@578`, `get_builtin_spectra@682`, `load_poppy_db@711`, `resample_reference@887`, `load_cube@928`, `_spectrum_via_r3what@964`, `read_pixel_spectrum@1020`, `write_raster@1050`, `normalize_spectrum@1061`, `normalize_cube@1088`, `to_prob_simplex@1112`, `to_prob_simplex_cube@1117`, `_upper_hull@1127`, `continuum_remove@1144`, `continuum_remove_cube@1151`, `_safe_cube@1171`, `match_sam@1181`, `match_sid@1191`, `match_sid_sam@1202`, `match_ed@1217`, `match_sad@1225`, `match_sca@1232`, `match_cr_sam@1245`, `match_cr_ed@1252`, `match_gd1@1259`, `match_gd2@1267`, `match_xcorr@1278`, `match_dtw@1306`, `match_ssim@1346`, `match_jsd@1368`, `match_bhatt@1379`, `match_mtf@1387`, `match_cem@1415`
- `test_suite.py`: `wls@69`, `ref@75`, `cube@84`
- `testsuite/test_ras3d_common.py`: `_check_ras3d@45`, `open_cube_checked@71`, `assert_band_valid@81`, `install_ras3d_shim@90`, `load_addon@97`, `remove_wl_sidecar@141`, `make_wl_sidecar@159`
- `testsuite/test_ras3d_poppy.py`: `test_shim_installs@16`, `test_open_wyvern_geotiff@26`, `test_open_tanager_hdf5@38`, `test_read_all_bands_wyvern@50`, `test_read_all_bands_tanager@62`, `test_extract_band_ras3d@75`, `test_wavelength_sidecar@88`, `test_get_region_from_shim@103`

## Documentation found in the project

<!-- source: i.hyper.poppy.html -->

## DESCRIPTION

*i.hyper.poppy* finds the pixels in a hyperspectral 3D raster that most closely match *Papaver somniferum* (opium poppy), using built-in canopy-level and leaf-level reference spectra compiled from peer-reviewed literature. For each pixel the similarity of every selected reference spectrum is computed and the **maximum** is written to **output**, so the result is a max-abundance map in **\[0, 1\]** (0 = no match, 1 = perfect match to the best-matching spectrum).

Reference spectra are resampled onto the sensor's own wavelength grid before matching, and any preprocessing (continuum removal, normalization, simplex projection) is applied identically to the reference and to every pixel.

### Built-in reference spectra

| **growth_stage**     | Measurement                                                                                          | Optimal discrimination bands                  |
|----------------------|------------------------------------------------------------------------------------------------------|-----------------------------------------------|
| **before_flowering** | Vegetative rosette canopy, June, NW China, 65 cm; ASD FieldSpec Pro 350-2500 nm                      | 438, 528, 736, 754, 1207 nm (JM ~ 1.20)       |
| **flowering**        | White-petal canopy, July, NW China, 125 cm; elevated visible reflectance from the large white petals | 405, 424, 524, 760, 1974 nm (JM ~ 1.22)       |
| **harvesting**       | Mature capsules and senescing leaves, mid-July, NW China, 130 cm                                     | 468, 726, 746, 982, 1220, 1689 nm (JM ~ 1.21) |
| **leaf_healthy**     | Asymptomatic leaf-level spectrum, 350-800 nm; Li-Cor 1800-12 integrating sphere                      | —                                             |

**growth_stage=all** (the default) matches against all four. JM is the Jeffries-Matusita separability of poppy against the surrounding crops in the source study, not a property of the scene being analysed.

**poppy_db=** appends a supplementary spectrum to the built-in set, as a CSV of `wavelength,reflectance` lines or as JSON.

### Similarity methods

**method=** selects one or more of 19 measures: **sam** (Spectral Angle Mapper, the default), **sid**, **sid_sam**, **ed**, **sad**, **sca**, **cr_sam**, **cr_ed**, **gd1**, **gd2**, **xcorr**, **dtw**, **ssim**, **jsd**, **bhatt**, **mtf**, **cem**, **ensemble** and **consensus**. The scale-invariant ones (**sam**, **sca**) are insensitive to illumination magnitude; the divergence measures (**sid**, **jsd**, **bhatt**) expect spectra on the probability simplex and should be combined with the **-z** flag.

**method=consensus** runs all base methods, calibrates each score map to a per-pixel probability through an empirical CDF rank transform, and fuses the result according to **fusion_mode=**: **rank_product** (the default, weighted geometric mean of rank fractions), **fisher** (chi-squared combined probability), **stouffer** (weighted Z-score), **group_product** (geometric mean within method groups, arithmetic mean across them), **harmonic** (strict: every method must agree) or **min** (strictest). **agreement_threshold=** sets the calibrated probability above which a method counts as agreeing for the per-pixel agreement count.

### Parameters

**input**  
hyperspectral 3D raster, from *i.hyper.import* or *i.hyper.atcorr*

**output**  
max-abundance raster

**output_prefix**  
also write the individual per-stage and per-method similarity maps

**resample**  
**linear** (default), **cubic** or **pchip** interpolation of the reference onto the sensor bands

**normalize**  
**none** (default), **area**, **max**, **minmax** or **vector**

**shift_window**  
maximum band shift for the shift-tolerant methods (**xcorr**, **dtw**); 0 disables shift tolerance, default 3

**min_wavelength**, **max_wavelength**  
restrict matching to a wavelength range; both default to the sensor's own range

**coordinates**  
east,north for point mode

### Flags

**-n**  
use only bands marked `valid=1` in the band metadata

**-i**  
print band coverage and a summary of the built-in spectra, then exit

**-v**  
print processing details and per-band information

**-c**  
convex-hull continuum removal of reference and pixel spectra before matching

**-p**  
point mode: analyse the single pixel at **coordinates=** and print the full per-method score table

**-z**  
normalize reference and pixel spectra to unit sum (probability simplex); recommended with **sid**, **jsd** and **bhatt**

## NOTES

### Input requirements

Spectra must be surface reflectance. Apply atmospheric correction with *i.hyper.atcorr* or *i.hyper.smac* first; matching radiance against reflectance references is meaningless.

The module reads wavelength metadata written by *i.hyper.import*, either from the `r3.info` history or from per-band `r.support` fields.

### Point mode

Point mode reads the pixel's whole depth column with a single *r3.what* call rather than extracting one 2D raster per band, which on a large cube is the difference between under a second and tens of minutes. It falls back to per-band extraction if *r3.what* cannot be used.

### Interpretation

A high score means the pixel's spectral shape resembles one of the reference spectra; it is not by itself an identification. The reference spectra come from one growing region and one set of instruments, so the absolute score level is not transferable between scenes. Calibrate a threshold against known ground for the scene at hand, and prefer **method=consensus** where no such ground is available, since the agreement count makes disagreement between methods visible instead of hiding it.

## EXAMPLES

Match all four built-in spectra with the default SAM:

<div class="code">

    i.hyper.poppy input=cube output=poppy_max

</div>

Full consensus run, keeping the per-method maps:

<div class="code">

    i.hyper.poppy input=cube output=poppy_consensus method=consensus \
        fusion_mode=stouffer output_prefix=poppy_m

</div>

Flowering stage only, continuum-removed, over the VNIR alone:

<div class="code">

    i.hyper.poppy input=cube output=poppy_flower growth_stage=flowering \
        method=cr_sam -c max_wavelength=1000

</div>

Inspect one pixel's scores:

<div class="code">

    i.hyper.poppy -p input=cube output=dummy coordinates=722821.9,4824854.6

</div>

## REFERENCES

- Bennington A.L. (2008). *Application of multi-spectral remote sensing for crop discrimination in Afghanistan.* PhD thesis, Cranfield University.
- Calderón R., Montes-Borrego M., Landa B.B., Navas-Cortés J.A. & Zarco-Tejada P.J. (2014). Detection of downy mildew of opium poppy using high-resolution multi-spectral and thermal imagery acquired with an unmanned aerial vehicle. *Precision Agriculture*.
- Jia K., Wu B., Tian Y., Li Q. & Du X. (2011). Spectral discrimination of opium poppy using field spectrometry. *IEEE Transactions on Geoscience and Remote Sensing* 49(9):3414-3422.
- Kruse F.A. et al. (1993). The Spectral Image Processing System (SIPS): interactive visualization and analysis of imaging spectrometer data. *Remote Sensing of Environment* 44(2-3):145-163.
- Wang J. (2013). *Unsupervised detection of opium poppy fields in Afghanistan from EO-1 Hyperion data.* UNB Technical Report No. 286.

## SEE ALSO

*[i.hyper.atcorr](i.hyper.atcorr.html)*, *[i.hyper.cannabis](i.hyper.cannabis.html)*, *[i.hyper.import](i.hyper.import.html)*, *[i.hyper.sleuth](i.hyper.sleuth.html)*, *[i.hyper.spectroscopy](i.hyper.spectroscopy.html)*, *[r3.info](https://grass.osgeo.org/grass-stable/manuals/r3.info.html)*, *[r3.what](https://grass.osgeo.org/grass-stable/manuals/r3.what.html)*

## AUTHORS

Yann Chemin, GRASS Development Team.

Part of the *i.hyper* module family for VNIR-SWIR hyperspectral data processing in GRASS GIS.

<!-- source: i.hyper.poppy.md -->

## DESCRIPTION

*i.hyper.poppy* finds the pixels in a hyperspectral 3D raster that most
closely match *Papaver somniferum* (opium poppy), using built-in canopy-level
and leaf-level reference spectra compiled from peer-reviewed literature. For
each pixel the similarity of every selected reference spectrum is computed and
the **maximum** is written to **output**, so the result is a max-abundance map
in **[0, 1]** (0 = no match, 1 = perfect match to the best-matching spectrum).

Reference spectra are resampled onto the sensor's own wavelength grid before
matching, and any preprocessing (continuum removal, normalization, simplex
projection) is applied identically to the reference and to every pixel.

### Built-in reference spectra

| **growth_stage** | Measurement | Optimal discrimination bands |
|---|---|---|
| **before_flowering** | Vegetative rosette canopy, June, NW China, 65 cm; ASD FieldSpec Pro 350-2500 nm | 438, 528, 736, 754, 1207 nm (JM ~ 1.20) |
| **flowering** | White-petal canopy, July, NW China, 125 cm; elevated visible reflectance from the large white petals | 405, 424, 524, 760, 1974 nm (JM ~ 1.22) |
| **harvesting** | Mature capsules and senescing leaves, mid-July, NW China, 130 cm | 468, 726, 746, 982, 1220, 1689 nm (JM ~ 1.21) |
| **leaf_healthy** | Asymptomatic leaf-level spectrum, 350-800 nm; Li-Cor 1800-12 integrating sphere | — |

**growth_stage=all** (the default) matches against all four. JM is the
Jeffries-Matusita separability of poppy against the surrounding crops in the
source study, not a property of the scene being analysed.

**poppy_db=** appends a supplementary spectrum to the built-in set, as a CSV
of `wavelength,reflectance` lines or as JSON.

### Similarity methods

**method=** selects one or more of 19 measures: **sam** (Spectral Angle
Mapper, the default), **sid**, **sid_sam**, **ed**, **sad**, **sca**,
**cr_sam**, **cr_ed**, **gd1**, **gd2**, **xcorr**, **dtw**, **ssim**,
**jsd**, **bhatt**, **mtf**, **cem**, **ensemble** and **consensus**. The
scale-invariant ones (**sam**, **sca**) are insensitive to illumination
magnitude; the divergence measures (**sid**, **jsd**, **bhatt**) expect
spectra on the probability simplex and should be combined with the **-z**
flag.

**method=consensus** runs all base methods, calibrates each score map to a
per-pixel probability through an empirical CDF rank transform, and fuses the
result according to **fusion_mode=**: **rank_product** (the default,
weighted geometric mean of rank fractions), **fisher** (chi-squared combined
probability), **stouffer** (weighted Z-score), **group_product**
(geometric mean within method groups, arithmetic mean across them),
**harmonic** (strict: every method must agree) or **min** (strictest).
**agreement_threshold=** sets the calibrated probability above which a method
counts as agreeing for the per-pixel agreement count.

### Parameters

- **input** — hyperspectral 3D raster, from *i.hyper.import* or
  *i.hyper.atcorr*
- **output** — max-abundance raster
- **output_prefix** — also write the individual per-stage and per-method
  similarity maps
- **resample** — **linear** (default), **cubic** or **pchip** interpolation of
  the reference onto the sensor bands
- **normalize** — **none** (default), **area**, **max**, **minmax** or
  **vector**
- **shift_window** — maximum band shift for the shift-tolerant methods
  (**xcorr**, **dtw**); 0 disables shift tolerance, default 3
- **min_wavelength**, **max_wavelength** — restrict matching to a wavelength
  range; both default to the sensor's own range
- **coordinates** — east,north for point mode

### Flags

- **-n** — use only bands marked `valid=1` in the band metadata
- **-i** — print band coverage and a summary of the built-in spectra, then
  exit
- **-v** — print processing details and per-band information
- **-c** — convex-hull continuum removal of reference and pixel spectra before
  matching
- **-p** — point mode: analyse the single pixel at **coordinates=** and print
  the full per-method score table
- **-z** — normalize reference and pixel spectra to unit sum (probability
  simplex); recommended with **sid**, **jsd** and **bhatt**

## NOTES

### Input requirements

Spectra must be surface reflectance. Apply atmospheric correction with
*i.hyper.atcorr* or *i.hyper.smac* first; matching radiance against
reflectance references is meaningless.

The module reads wavelength metadata written by *i.hyper.import*, either from
the `r3.info` history or from per-band `r.support` fields.

### Point mode

Point mode reads the pixel's whole depth column with a single *r3.what* call
rather than extracting one 2D raster per band, which on a large cube is the
difference between under a second and tens of minutes. It falls back to
per-band extraction if *r3.what* cannot be used.

### Interpretation

A high score means the pixel's spectral shape resembles one of the reference
spectra; it is not by itself an identification. The reference spectra come
from one growing region and one set of instruments, so the absolute score
level is not transferable between scenes. Calibrate a threshold against known
ground for the scene at hand, and prefer **method=consensus** where no such
ground is available, since the agreement count makes disagreement between
methods visible instead of hiding it.

## EXAMPLES

Match all four built-in spectra with the default SAM:

```sh
i.hyper.poppy input=cube output=poppy_max
```

Full consensus run, keeping the per-method maps:

```sh
i.hyper.poppy input=cube output=poppy_consensus method=consensus \
    fusion_mode=stouffer output_prefix=poppy_m
```

Flowering stage only, continuum-removed, over the VNIR alone:

```sh
i.hyper.poppy input=cube output=poppy_flower growth_stage=flowering \
    method=cr_sam -c max_wavelength=1000
```

Inspect one pixel's scores:

```sh
i.hyper.poppy -p input=cube output=dummy coordinates=722821.9,4824854.6
```

## REFERENCES

- Bennington A.L. (2008). *Application of multi-spectral remote sensing for
  crop discrimination in Afghanistan.* PhD thesis, Cranfield University.
- Calderón R., Montes-Borrego M., Landa B.B., Navas-Cortés J.A. &
  Zarco-Tejada P.J. (2014). Detection of downy mildew of opium poppy using
  high-resolution multi-spectral and thermal imagery acquired with an
  unmanned aerial vehicle. *Precision Agriculture*.
- Jia K., Wu B., Tian Y., Li Q. & Du X. (2011). Spectral discrimination of
  opium poppy using field spectrometry. *IEEE Transactions on Geoscience and
  Remote Sensing* 49(9):3414-3422.
- Kruse F.A. et al. (1993). The Spectral Image Processing System (SIPS):
  interactive visualization and analysis of imaging spectrometer data.
  *Remote Sensing of Environment* 44(2-3):145-163.
- Wang J. (2013). *Unsupervised detection of opium poppy fields in Afghanistan
  from EO-1 Hyperion data.* UNB Technical Report No. 286.

## SEE ALSO

*[i.hyper.atcorr](i.hyper.atcorr.html)*,
*[i.hyper.cannabis](i.hyper.cannabis.html)*,
*[i.hyper.import](i.hyper.import.html)*,
*[i.hyper.sleuth](i.hyper.sleuth.html)*,
*[i.hyper.spectroscopy](i.hyper.spectroscopy.html)*,
*[r3.info](https://grass.osgeo.org/grass-stable/manuals/r3.info.html)*,
*[r3.what](https://grass.osgeo.org/grass-stable/manuals/r3.what.html)*

## AUTHORS

Yann Chemin, GRASS Development Team.

Part of the *i.hyper* module family for VNIR-SWIR hyperspectral data
processing in GRASS GIS.

