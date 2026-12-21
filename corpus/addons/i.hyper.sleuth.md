# i.hyper.sleuth

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/i.hyper.sleuth`
> **Language**: make, python. Entry point: `i.hyper.sleuth.py`.
> **Status**: local source; not necessarily published online.

Spectral target detection — find pixels matching a reference spectrum in a hyperspectral 3D raster

## Interface (from parser directives / C definitions)

Flags:

- `-n` Only use bands marked valid (valid=1) in band metadata
- `-i` Info mode: print band coverage and reference spectrum summary, then exit
- `-v` Verbose: print processing details and per-band information
- `-c` Apply convex-hull continuum removal to both reference and pixel spectra before matching
- `-p` Point mode: analyse a single pixel at coordinates= and print full per-method score table
- `-z` Normalize both reference and pixel spectra to unit sum (probability simplex) before matching; recommended with sid, jsd, bhatt

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input |  | yes |  |  | Input hyperspectral 3D raster (from i.hyper.import or i.hyper.atcorr) |
| output |  | yes |  |  | Output similarity raster map (0=no match, 1=perfect match) |
| reference | string | no |  |  | Reference spectrum as wavelength:reflectance pairs, comma-separated (e.g. 450:0.05,550:0.12,670:0.04,800:0.45) |
| reference_file |  | no |  |  | Reference spectrum file: CSV (wavelength,reflectance per line) or JSON ([[wl,r],...] or {"wavelengths":[...],"reflectances":[...]}) |
| method | string | no | yes | sam | Spectral similarity method(s) — sam: Spectral Angle Mapper / sid: Spectral Information Divergence / sid_sam: SID×tan(SAM) hybrid / ed: Euclidean Distance (L2) / sad: Spectral Absolute Difference (L1) / sca: Spectral Correlation Angle (Pearson r) / cr_sam: Continuum-Removed SAM / cr_ed: Continuum-Removed Euclidean Distance / gd1: 1st-Derivative Shape Matching / gd2: 2nd-Derivative Shape Matching / xcorr: Normalized Cross-Correlation (shift-tolerant) / dtw: Dynamic Time Warping / ssim: Spectral Structural Similarity Index / jsd: Jensen-Shannon Divergence / bhatt: Bhattacharyya Coefficient / mtf: Matched/Tuned Filter / cem: Constrained Energy Minimization / ensemble: Rank-based ensemble fusion / consensus: Full multi-method consensus with calibrated probability fusion (runs all base methods, see fusion_mode=) |
| fusion_mode | string | no |  | rank_product | Fusion strategy for consensus= method — rank_product: weighted geometric mean of rank fractions (default, robust) / fisher: Fisher chi-squared combined probability test (statistically rigorous) / stouffer: Stouffer weighted Z-score combination (handles diversity weights naturally) / group_product: geometric-mean AND within method-type groups then arithmetic-mean OR across groups / harmonic: harmonic mean (strictest, requires all methods to agree) / min: minimum across methods (absolute strictest) |
| agreement_threshold | double | no |  | 0.80 | Calibrated-probability threshold for per-pixel agreement count (consensus= only); fraction of methods that must exceed this to count as "agreeing" |
| output_prefix | string | no |  |  | Output map prefix for individual per-method similarity maps (written alongside the main output) |
| resample | string | no |  | linear | Interpolation method for resampling reference spectrum to sensor wavelengths |
| normalize | string | no |  | none | Spectrum normalization before matching: none=raw reflectance; area=divide by band sum; max=divide by maximum; minmax=0-1 range; vector=unit L2 norm |
| shift_window | integer | no |  | 3 | Maximum band-shift window for shift-tolerant methods (xcorr, dtw); 0 disables shift tolerance |
| min_wavelength | double | no |  |  | Minimum wavelength to consider (nm); defaults to sensor range |
| max_wavelength | double | no |  |  | Maximum wavelength to consider (nm); defaults to sensor range |
| coordinates | string | no |  |  | East,North coordinates for single-pixel point analysis (requires -p flag) |

## Source map

- `i.hyper.sleuth.py`: `_cleanup@283`, `_tmp@297`, `_load_g3d_lib@315`, `extract_band@355`, `_parse_wl_from_r3info@401`, `_convert_wl_nm@427`, `_load_hyper_json_bands@453`, `_read_wl_sidecar@490`, `get_band_info@531`, `parse_reference_inline@654`, `parse_reference_file@689`, `resample_reference@991`, `_load_cube_via_r3what@1090`, `_load_cube_via_slices@1228`, `load_cube@1275`, `_spectrum_via_r3what@1301`, `read_pixel_spectrum@1357`, `write_raster@1401`, `normalize_spectrum@1429`, `normalize_cube@1474`, `to_prob_simplex@1510`, `to_prob_simplex_cube@1526`, `_upper_hull@1545`, `continuum_remove@1579`, `continuum_remove_cube@1599`, `_safe_cube@1634`, `match_sam@1659`, `match_sid@1689`, `match_sid_sam@1720`, `match_ed@1756`, `match_sad@1783`, `match_sca@1807`, `match_cr_sam@1841`, `match_cr_ed@1868`, `_spectral_derivative@1896`, `match_gd1@1923`, `match_gd2@1947`, `match_xcorr@1976`, `match_dtw@2029`, `match_ssim@2093`
- `testsuite/generate_test_data.py`: `_kaolinite_bg@68`, `_kaolinite_target@73`, `_chlorophyll_bg@85`, `_chlorophyll_target@90`, `setup_test_region@156`, `inject_band_metadata@164`, `create_scene@185`, `cleanup_scene@245`, `main@265`
- `testsuite/test_i_hyper_sleuth.py`: `_cube@125`, `_rand_cube@130`, `_rand_ref@135`
- `testsuite/test_ras3d_common.py`: `_check_ras3d@45`, `open_cube_checked@71`, `assert_band_valid@81`, `install_ras3d_shim@90`, `load_addon@97`, `remove_wl_sidecar@141`, `make_wl_sidecar@159`
- `testsuite/test_ras3d_sleuth.py`: `test_shim_installs@16`, `test_open_wyvern_geotiff@26`, `test_open_tanager_hdf5@38`, `test_read_all_bands_wyvern@50`, `test_read_all_bands_tanager@62`, `test_wavelength_sidecar@75`, `test_get_region_from_shim@96`

## Documentation found in the project

<!-- source: i.hyper.sleuth.html -->

## DESCRIPTION

*i.hyper.sleuth* finds the pixels in a hyperspectral 3D raster that most closely match a user-supplied reference spectrum. For each pixel the module computes a similarity score in \[0, 1\] (0 = no match, 1 = perfect match) using one or more of **19 spectral-similarity methods** drawn from remote sensing, signal analysis, information theory, morphological mathematics, and subpixel-detection theory.

The reference spectrum is automatically resampled onto the sensor wavelength grid via a precomputed **WavelengthLUT** (linear interpolation; O(*n*) per pixel, no repeated binary search). Optional preprocessing — continuum removal, normalization, probability-simplex projection — is applied identically to the reference and to every pixel before matching.

The module also exposes a full **multi-method consensus pipeline** (`method=consensus`) that runs all 17 base methods simultaneously, calibrates each score map to a true per-pixel probability via an empirical CDF rank transform, down-weights correlated methods using an inter-method diversity analysis, and fuses the result into a single hotspot probability map plus four diagnostic maps (agreement, entropy, conflict, spread).

*i.hyper.sleuth* is part of the **i.hyper** module family for hyperspectral data import, atmospheric correction, and analysis in GRASS GIS. Input 3D rasters are produced by [i.hyper.import](i.hyper.import.html) or [i.hyper.atcorr](i.hyper.atcorr.html).

### Reference spectrum formats

#### Inline (`reference=`)

Comma-separated `wavelength:reflectance` pairs passed directly as a command option. Colons and semicolons are both accepted as pair separators; pairs may also be whitespace-delimited. Scientific notation is supported. The list is sorted by wavelength before use. At least 2 pairs are required.

<div class="code">

    # Colon separator, comma list (most common)
    reference="450:0.04,550:0.11,670:0.05,750:0.40,900:0.45,1650:0.22,2200:0.18"

    # Semicolon separator
    reference="450;0.04,550;0.11,670;0.05"

    # Whitespace-separated list
    reference="450:0.04 550:0.11 670:0.05"

    # Scientific notation
    reference="4.5e2:4.0e-2,5.5e2:1.1e-1,8.0e2:4.0e-1"

</div>

Reflectance values should be in \[0, 1\] (surface reflectance). Values above 2 trigger a warning that the data may be in percent reflectance.

#### CSV file (`reference_file=`)

Two columns: `wavelength` and `reflectance`. Any row whose first field is non-numeric (header line, comment, blank line) is silently skipped. Pairs are sorted by wavelength before use. At least 2 data rows are required.

**With header:**

<div class="code">

    wavelength,reflectance
    450,0.04
    550,0.11
    670,0.05
    800,0.42
    2200,0.18

</div>

**Header-less:**

<div class="code">

    450,0.04
    550,0.11
    670,0.05

</div>

**With comment lines** (non-numeric rows are skipped automatically):

<div class="code">

    # kaolinite -- USGS Spectral Library 7
    # wavelength (nm), reflectance [0-1]
    wavelength,reflectance
    2165,0.22
    2195,0.18
    2205,0.09
    2240,0.21
    2320,0.31

</div>

#### JSON file (`reference_file=`)

Four distinct JSON layouts are accepted:

**1. Array of pairs** (compact):

<div class="code">

    [[450, 0.04], [550, 0.11], [670, 0.05], [800, 0.42], [2200, 0.18]]

</div>

**2. Parallel arrays** (ENVI / spectral library style):

<div class="code">

    {
        "wavelengths":  [450, 550, 670, 800, 2200],
        "reflectances": [0.04, 0.11, 0.05, 0.42, 0.18]
    }

</div>

Key aliases accepted: `"wavelength"` or `"wl"` for the wavelength array; `"reflectance"` or `"r"` for the reflectance array.

**3. Named list** (`"data"`, `"spectrum"`, or `"pairs"` key):

<div class="code">

    {"data":     [[450, 0.04], [550, 0.11], [670, 0.05]]}
    {"spectrum": [[450, 0.04], [550, 0.11], [670, 0.05]]}
    {"pairs":    [[450, 0.04], [550, 0.11], [670, 0.05]]}

</div>

**4. Short-key parallel arrays:**

<div class="code">

    {"wl": [450, 550, 670, 800], "r": [0.04, 0.11, 0.05, 0.42]}

</div>

All JSON variants are sorted by wavelength before use.

#### Wavelength units

Reference wavelengths must be in the same units as the sensor band metadata (usually **nanometres**). The following unit strings in band metadata are converted automatically to nm: `um` / `µm` / `micrometer`, `m` / `meter`. If your reference file uses µm (e.g., USGS `.asc` exports), convert before use:

<div class="code">

    python3 -c "
    import csv
    for row in csv.reader(open('kaolinite.csv')):
        try: print(f'{float(row[0])*1000:.2f},{row[1]}')
        except: print(','.join(row))
    " > kaolinite_nm.csv

</div>

### Similarity methods

| Key           | Name                                     | Category                       | Description                                                                                                                                                                                                                                                                                                  |
|---------------|------------------------------------------|--------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **sam**       | Spectral Angle Mapper                    | Geometric                      | Angle θ between reference vector and pixel vector in *n*-dimensional reflectance space. Scale-invariant (insensitive to illumination magnitude). sim = 1 − 2θ/π.                                                                                                                                             |
| **sid**       | Spectral Information Divergence          | Information theory             | Symmetric KL divergence between spectra treated as probability distributions. SID = D(r‖p) + D(p‖r); sim = exp(−SID). Sensitive to subtle energy redistribution between bands.                                                                                                                               |
| **sid_sam**   | SID × tan(SAM)                           | Information theory / Geometric | Hybrid measure (Chang 2000): sim = exp(−SID·tan θ<sub>SAM</sub>). Combines probabilistic and angular perspectives; effective when both shape and energy differ between target and background.                                                                                                                |
| **ed**        | Euclidean Distance (L2)                  | Distance                       | Root-mean-square per-band difference. sim = 1/(1 + ‖r−p‖₂/√n). Use with `normalize=vector` to remove illumination effects.                                                                                                                                                                                   |
| **sad**       | Spectral Absolute Difference (L1)        | Distance                       | Mean absolute per-band difference; more robust to outlier bands than L2. sim = 1/(1 + mean\|r<sub>i</sub>−p<sub>i</sub>\|).                                                                                                                                                                                  |
| **sca**       | Spectral Correlation Angle (Pearson *r*) | Statistical                    | Pearson correlation between reference and pixel spectra mapped to \[0, 1\]. Captures spectral shape independently of mean level; equivalent to SAM applied to mean-centered spectra.                                                                                                                         |
| **cr_sam**    | Continuum-Removed SAM                    | Morphological / Geometric      | Upper-convex-hull continuum removal (Clark et al. 1987) applied to both spectra before SAM. Isolates absorption-feature shape, removing broadband albedo and slope. Best for mineral identification.                                                                                                         |
| **cr_ed**     | Continuum-Removed Euclidean Distance     | Morphological / Distance       | Same continuum removal as **cr_sam**, followed by L2 distance. Useful when absolute band-depth differences are meaningful in addition to angular deviation.                                                                                                                                                  |
| **gd1**       | 1st-Derivative Shape Matching            | Signal analysis                | Finite-difference first derivative of both spectra, then SAM. Highly sensitive to slope transitions and absorption-edge positions; insensitive to overall level and broadband curvature — analogous to high-pass filtering.                                                                                  |
| **gd2**       | 2nd-Derivative Shape Matching            | Signal analysis                | Second finite difference, then SAM. Responds only to local curvature — absorption-band centres and inflection points. Requires well-calibrated data with low noise.                                                                                                                                          |
| **xcorr**     | Normalized Cross-Correlation             | Signal analysis                | NCC computed at lags \[−W, +W\] (controlled by `shift_window=`); maximum over all lags returned. Tolerates small wavelength-calibration offsets. sim = (max<sub>k</sub>NCC + 1)/2.                                                                                                                           |
| **dtw**       | Dynamic Time Warping                     | Signal analysis                | Sakoe-Chiba band DTW in a rolling two-row window (memory-efficient). Finds minimum-cost alignment under a bandwidth constraint of `shift_window=` bands. Captures non-linear feature stretching. sim = exp(−DTW<sub>norm</sub>).                                                                             |
| **ssim**      | Spectral Structural Similarity Index     | Signal analysis                | Wang et al. (2004) adapted to 1-D spectra. Decomposes similarity into luminance (mean), contrast (std dev), and structure (covariance) components. sim = (SSIM + 1)/2.                                                                                                                                       |
| **jsd**       | Jensen-Shannon Divergence                | Information theory             | JSD = (KLD(r‖m) + KLD(p‖m))/2 where m = (r+p)/2. Always well-defined; bounded in \[0, ln 2\]. sim = exp(−JSD). Recommended with `-z`.                                                                                                                                                                        |
| **bhatt**     | Bhattacharyya Coefficient                | Statistical                    | BC = Σ√(p<sub>i</sub>q<sub>i</sub>) ∈ \[0, 1\]. Directly a similarity; no further transform needed. Robust to band noise. Recommended with `-z`.                                                                                                                                                             |
| **mtf**       | Matched Tuned Filter                     | Subpixel detection             | Reed-Yu (1990) linear detector: w = Σ<sup>−1</sup>(d−μ)/(d−μ)<sup>T</sup>Σ<sup>−1</sup>(d−μ). Maximises signal-to-background ratio for target **d**. Requires full cube to compute image covariance Σ. Score percentile-normalised to \[0, 1\].                                                              |
| **cem**       | Constrained Energy Minimization          | Subpixel detection             | Chang & Heinz (2000): w = Σ<sup>−1</sup>d/(d<sup>T</sup>Σ<sup>−1</sup>d). Minimises mean output energy subject to unit target response. No explicit background model; effective for small-fraction targets. Score percentile-normalised to \[0, 1\].                                                         |
| **ensemble**  | Rank-based Ensemble Fusion               | Meta-method                    | Borda-count rank aggregation: pixel ranks within each method are summed and normalised to \[0, 1\]. Robust to scale differences between methods; reduces sensitivity to any single method's failure mode.                                                                                                    |
| **consensus** | Calibrated Probability Fusion            | Meta-method                    | Four-step pipeline: (1) run all 17 base methods; (2) CDF rank-calibrate each map to a true probability; (3) compute inter-method diversity weights; (4) fuse via the selected `fusion_mode`. Produces a hotspot probability map plus four diagnostic maps. See the [Consensus analysis](#consensus) section. |

### Consensus analysis (`method=consensus`)

When `consensus` is requested the module executes a four-step pipeline:

1.  **Compute all base methods.** All 17 methods (excluding `ensemble`/`consensus`) are run against the cube. Already-computed maps identified via `output_prefix=` are reused.

2.  **Empirical CDF calibration.** Each score map is rank-transformed to a uniform probability in (0, 1\]:

        p_m(i) = rank(score_m(i)) / N_pixels

    This removes scale bias that would otherwise allow high-range methods (SAM ∈ \[0.8, 1.0\]) to dominate over low-range methods (ED ∈ \[0.0, 0.2\]). Calibrated maps are written as `{prefix}_cal_{method}`.

3.  **Diversity weighting.** The full *k* × *k* Pearson correlation matrix is built across calibrated maps. Each method receives weight:

        w_i ∝ 1 / (mean_{j≠i} |r_{ij}| + 0.15)

    so that correlated clusters (e.g., SAM + SCA) do not over-count their shared evidence. Weights are rescaled so that mean(w) = 1. Print with `-v`.

4.  **Fusion.** Six modes via `fusion_mode=`:
    | Mode            | Formula                                              | Characteristics                                                         |
    |-----------------|------------------------------------------------------|-------------------------------------------------------------------------|
    | `rank_product`  | exp(Σᵢ wᵢ ln pᵢ)                                     | Weighted geometric mean; AND-like; robust *(default)*                   |
    | `fisher`        | 1 − χ²_sf(−2 Σᵢ wᵢ ln(1−pᵢ), df_eff)                 | Proper p-value from combined probability test (Fisher 1932)             |
    | `stouffer`      | Φ(Σᵢ wᵢ Φ⁻¹(pᵢ) / √Σᵢ wᵢ²)                           | Diversity weights enter exactly via Z-score combination (Stouffer 1949) |
    | `group_product` | geometric mean within groups; arithmetic mean across | AND within geometric/distance/info groups; OR across groups             |
    | `harmonic`      | 1 / Σᵢ wᵢ/pᵢ                                         | Strictest: all methods must simultaneously agree                        |
    | `min`           | min<sub>i</sub> pᵢ                                   | Absolute strictest; dominated by the single worst method                |

#### Consensus output maps

When `output_prefix=` is set, the following maps are written in addition to the primary `output=` hotspot probability map:

| Map                            | Content                                                                              |
|--------------------------------|--------------------------------------------------------------------------------------|
| `{prefix}_consensus_agreement` | Fraction of methods voting above `agreement_threshold` \[0, 1\]                      |
| `{prefix}_consensus_entropy`   | Normalised Shannon entropy of calibrated scores: 0 = unanimous, 1 = maximal conflict |
| `{prefix}_consensus_conflict`  | Pixels that are simultaneously high-probability AND high-entropy — review these      |
| `{prefix}_consensus_spread`    | Standard deviation of calibrated scores per pixel                                    |
| `{prefix}_cal_{method}`        | Rank-calibrated probability for each of the 17 base methods                          |
| `{prefix}_{method}`            | Raw similarity score for each base method                                            |

### WavelengthLUT

The reference spectrum and the sensor wavelength grid will almost always differ in sampling and range. A `WavelengthLUT` is built once before any pixel processing:

- `np.searchsorted` indices *left_idx*, *right_idx* and linear blend weights *alpha* are precomputed for every destination band.
- `apply(src_vals)` is O(*n*<sub>bands</sub>) with no binary search: a single gather-and-blend over the two precomputed index arrays.
- Sensor bands outside the reference range are edge-filled and flagged; reference features outside the sensor range trigger a warning about unobservable spectral regions.

Use `-i` (info mode) to inspect the coverage report before processing.

### Parameters

| Parameter              | Default        | Description                                                                                                   |
|------------------------|----------------|---------------------------------------------------------------------------------------------------------------|
| `input=`               | —              | Input hyperspectral 3D raster (produced by *i.hyper.import* or *i.hyper.atcorr*)                              |
| `output=`              | —              | Output similarity map (FCELL, \[0, 1\])                                                                       |
| `reference=`           | —              | Inline `wl:r,…` spectrum string; mutually exclusive with `reference_file=`                                    |
| `reference_file=`      | —              | Path to CSV or JSON spectrum file; mutually exclusive with `reference=`                                       |
| `method=`              | `sam`          | Comma-separated list of similarity methods (see table above)                                                  |
| `fusion_mode=`         | `rank_product` | Fusion strategy for `method=consensus`                                                                        |
| `agreement_threshold=` | `0.80`         | Calibrated-probability threshold for the per-pixel agreement count (consensus only)                           |
| `output_prefix=`       | —              | Prefix for per-method output maps; enables map caching in consensus                                           |
| `resample=`            | `linear`       | Interpolation for resampling the reference spectrum to the sensor wavelength grid: `linear`, `cubic`, `pchip` |
| `normalize=`           | `none`         | Spectrum normalisation before matching: `none`, `area`, `max`, `minmax`, `vector` (see Normalization options) |
| `shift_window=`        | `3`            | Maximum band-shift for shift-tolerant methods (`xcorr`, `dtw`); 0 disables shifting                           |
| `min_wavelength=`      | —              | Lower wavelength limit (nm); restricts matching to the sensor/reference overlap                               |
| `max_wavelength=`      | —              | Upper wavelength limit (nm); restricts matching to the sensor/reference overlap                               |
| `coordinates=`         | —              | `east,north` for single-pixel point-mode analysis (requires `-p`)                                             |

### Flags

| Flag   | Effect                                                                                               |
|--------|------------------------------------------------------------------------------------------------------|
| **-n** | Only use bands marked `valid=1` in band metadata                                                     |
| **-i** | Info mode: print band coverage and LUT summary, then exit                                            |
| **-v** | Verbose: per-method scores in point mode; correlation matrix and diversity weights in consensus mode |
| **-c** | Apply upper-convex-hull continuum removal to both reference and pixel spectra before matching        |
| **-p** | Point mode: extract spectrum at `coordinates=` and print a ranked per-method score table             |
| **-z** | Normalise both reference and pixel spectra to the probability simplex (sum-to-one) before matching   |

### Preprocessing flags

| Flag   | Effect                                                                                                                                                                    | Recommended with                                                 |
|--------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------|
| **-c** | Apply upper-convex-hull continuum removal to every pixel and to the reference before matching. Removes broadband albedo variation, leaving only absorption feature shape. | sam, ed, sca — removes illumination / slope bias                 |
| **-z** | Normalise both reference and pixel spectra to the probability simplex (sum-to-one, all values ≥ 0) before matching.                                                       | sid, jsd, bhatt — these methods assume probability distributions |

### Normalization options (`normalize=`)

| Option   | Transform                                                                        |
|----------|----------------------------------------------------------------------------------|
| `none`   | Raw reflectance (default)                                                        |
| `area`   | Divide by spectral sum; total power = 1                                          |
| `max`    | Divide by maximum band value                                                     |
| `minmax` | Map range to \[0, 1\]                                                            |
| `vector` | Divide by L2 norm; unit vector in spectral space (equivalent to SAM denominator) |

### Point mode (`-p`)

When `-p` is set together with `coordinates=east,north`, *i.hyper.sleuth* extracts the spectrum at the given geographic location and prints a ranked similarity table for every requested method. No raster output is produced. Useful for validation, threshold selection, and understanding method behaviour before running a full-image analysis.

## NOTES

### Input requirements

The module expects a 3D raster map with wavelength metadata stored in band-level metadata following the *i.hyper* standard: **wavelength**, **FWHM**, **valid**, and **unit**. Such maps are produced by *i.hyper.import* or *i.hyper.atcorr*.

All wavelengths must be in the same unit as the sensor metadata (typically nanometres for optical sensors). The module automatically converts µm and m to nm when reading band metadata.

Spectra must be in surface reflectance units (0–1 range). Top-of-atmosphere radiance or raw DN values will produce invalid results.

### Computational region

The module works on the current computational region, not on the whole cube: set the region first and only that window is read and written. Memory is rows x cols x bands x 4 bytes, so a 0.03 m window of 900 x 930 cells over 408 bands needs about 1.4 GB, and a large scene has to be processed in tiles and patched afterwards with *r.patch*.

The cube is read with *r3.what*, one call per strip of rows, which reads only the voxels of the region. A 3D raster is stored as compressed 3D tiles, so a strip asking for every band of a contiguous block of rows is one pass over the tiles that cover it; reading band by band instead touches every tile of a whole tile layer and discards all but one of its depths.

### Output map types

All output maps are floating-point FCELL rasters in \[0, 1\]. All maps share a blue → yellow → red colour ramp applied automatically via *r.colors* (0 = blue, 0.5 = yellow, 1 = red).

### Performance

Methods **sam**, **sid**, **ed**, **sad**, **sca**, **jsd**, **bhatt**, **ssim**, **xcorr**, **gd1**, **gd2** are fully vectorised over the pixel dimension and are fast even for large images.

Methods **mtf** and **cem** compute a full n<sub>bands</sub> × n<sub>bands</sub> covariance matrix; fast once built (Tikhonov regularisation prevents singularity).

Method **dtw** uses a chunked Sakoe-Chiba rolling-window implementation (O(n·W) per pixel) with `shift_window=` controlling the maximum alignment warp. For large images use a small `shift_window` (default 3).

Methods **cr_sam** and **cr_ed** perform a per-pixel convex-hull computation (Graham scan) and are approximately 10× slower than purely linear methods. For a 1000 × 1000 image with 200 bands, expect several minutes.

Reading the cube dominates. Measured on one 623 × 897 window over 408 bands (228 M voxels) of a 0.03 m drone mosaic, with the runs interleaved so that a page-cache advantage would show up within a route rather than between them: *r3.what* in blocks on the tile grid took 133 s and 135 s at 0.94 GB peak RSS, one 2D band map per band took 193 s and 189 s at 1.94 GB. Both return the same values. *r3.what* is the default: 1.4× faster, one copy of the cube, and a null voxel comes back as NaN rather than through a temporary raster. One 623 × 897 tile with `method=sam,cr_sam` takes 3 min 39 s in all, so the methods themselves are a minor part of the cost.

Method **consensus** runs all 17 base methods internally. On the first run this is slow; subsequent runs can reuse cached maps when `output_prefix=` names already-computed rasters.

### Multi-method and ensemble output

When multiple methods are listed in `method=` and `output_prefix=` is set, each method's similarity map is written as `prefix_method`. The primary `output=` map contains the **consensus** or **ensemble** result if either is in the method list, otherwise the first listed method.

### Threshold selection

Method-specific similarity thresholds vary. As a rough guide for **sam**: 0.97 (≈5°) is a tight target match, 0.90 (≈26°) is loose. For probabilistic methods (**sid**, **jsd**, **bhatt**), values above 0.8 generally indicate strong similarity. For **consensus** probability, \> 0.7 is a conservative hotspot threshold; \> 0.5 is a candidate. Use `-p` point mode on known target and background pixels to calibrate thresholds for your data.

## EXAMPLES

### Find pixels matching a kaolinite spectrum (SAM)

<div class="code">

    i.hyper.sleuth input=scene_atcorr output=kaolinite_sam \
      reference_file=kaolinite_usgs.csv method=sam

</div>

### Full consensus analysis with all methods and diagnostic maps

<div class="code">

    i.hyper.sleuth input=scene_atcorr output=hotspot \
      reference_file=target.csv \
      method=consensus fusion_mode=group_product \
      output_prefix=tgt

    # Produces:
    #   tgt_consensus                   — hotspot probability
    #   tgt_consensus_agreement/entropy/conflict/spread  — diagnostics
    #   tgt_cal_sam, tgt_cal_sid, ...   — 16 calibrated probability maps
    #   tgt_sam, tgt_sid, ...           — 17 raw similarity maps

</div>

### Point inspection: all methods at one location

<div class="code">

    i.hyper.sleuth input=scene_atcorr output=_ \
      reference="450:0.04,670:0.05,800:0.42,2200:0.18" \
      method=sam,sid,bhatt,dtw,mtf,consensus \
      coordinates="452300,4325100" -p -v

</div>

### Six methods + ensemble, per-method maps, PCHIP resampling

<div class="code">

    i.hyper.sleuth input=scene_atcorr output=best \
      reference_file=chlorophyll_a.json \
      method=sam,cr_sam,gd1,jsd,bhatt,ensemble \
      output_prefix=chl normalize=minmax resample=pchip -c

</div>

### Subpixel mineral detection with CEM and MTF

<div class="code">

    i.hyper.sleuth input=scene_atcorr output=kaolinite_sub \
      reference_file=kaolinite_usgs.csv \
      method=cem,mtf,ensemble output_prefix=kaolinite

</div>

### Consensus with Stouffer fusion and strict agreement threshold

<div class="code">

    i.hyper.sleuth input=scene_atcorr output=hotspot_strict \
      reference_file=chlorophyll_a.csv \
      method=consensus fusion_mode=stouffer \
      agreement_threshold=0.90 \
      output_prefix=chl_strict

</div>

### Check band coverage and LUT diagnostics before processing

<div class="code">

    i.hyper.sleuth input=scene_atcorr output=_ \
      reference_file=target.csv method=sam -i

    # Console output (example):
    #   src [400-2500 nm, n=200] -> dst [350-2500 nm, n=242]
    #   overlap [400-2500 nm]
    #   edge-fill risk: 42 dst bands below src range (350-399 nm)
    #   unobservable: 0 src features outside dst range

</div>

### Restrict matching to SWIR for mineral identification

<div class="code">

    i.hyper.sleuth input=scene_atcorr output=min_match \
      reference_file=kaolinite_usgs.csv method=sam,cr_sam,gd2 \
      min_wavelength=1000 max_wavelength=2500 output_prefix=min

</div>

## REFERENCES

- Kruse F.A., Lefkoff A.B., Boardman J.W., Heidebrecht K.B., Shapiro A.T., Barloon P.J., Goetz A.F.H. (1993): The spectral image processing system (SIPS) — Interactive visualization and analysis of imaging spectrometer data. *Remote Sensing of Environment*, 44, 145–163.
- Chang C.I. (2000): An information-theoretic approach to spectral variability, similarity, and discrimination for hyperspectral image analysis. *IEEE Trans. Inf. Theory*, 46(5), 1927–1932.
- Clark R.N., King T.V.V., Klejwa M., Swayze G.A. (1987): High spectral resolution reflectance spectroscopy of minerals. *J. Geophys. Res.*, 92(B12), 12653–12680.
- Reed I.S., Yu X. (1990): Adaptive multiple-band CFAR detection of an optical pattern with unknown spectral distribution. *IEEE Trans. Acoust. Speech Signal Process.*, 38(10), 1760–1770.
- Chang C.I., Heinz D.C. (2000): Constrained subpixel target detection for remotely sensed imagery. *IEEE Trans. Geosci. Remote Sens.*, 38(3), 1144–1159.
- Wang Z., Bovik A.C., Sheikh H.R., Simoncelli E.P. (2004): Image quality assessment: from error visibility to structural similarity. *IEEE Trans. Image Process.*, 13(4), 600–612.
- Sakoe H., Chiba S. (1978): Dynamic programming algorithm optimization for spoken word recognition. *IEEE Trans. Acoust. Speech Signal Process.*, 26(1), 43–49.
- Fisher R.A. (1932): *Statistical Methods for Research Workers*, 4th ed. Oliver and Boyd, Edinburgh.
- Stouffer S.A., Suchman E.A., DeVinney L.C., Star S.A., Williams R.M. (1949): *The American Soldier: Adjustment During Army Life*, vol. 1. Princeton University Press.

## SEE ALSO

*[i.hyper.import](i.hyper.import.html), [i.hyper.atcorr](i.hyper.atcorr.html), [i.hyper.continuum](i.hyper.continuum.html), [i.hyper.spectroscopy](i.hyper.spectroscopy.html), [i.hyper.geology](i.hyper.geology.html), [r.mapcalc](r.mapcalc.html), [r.colors](r.colors.html), [r.univar](r.univar.html), [r3.info](r3.info.html), [r3.what](r3.what.html)*

## AUTHORS

Yann Chemin, GRASS Development Team.  
Part of the *i.hyper* module family for VNIR-SWIR hyperspectral data processing in GRASS GIS.

<!-- source: i.hyper.sleuth.md -->

## DESCRIPTION

*i.hyper.sleuth* finds the pixels in a hyperspectral 3D raster that most
closely match a user-supplied reference spectrum.  For each pixel the
module computes a similarity score in **[0, 1]** (0 = no match, 1 = perfect
match) using one or more of **19 spectral-similarity methods** drawn from
remote sensing, signal analysis, information theory, morphological
mathematics, and subpixel-detection theory.

The reference spectrum is automatically resampled onto the sensor wavelength
grid via a precomputed **WavelengthLUT** (linear interpolation; O(n) per
pixel, no repeated binary search).  Optional preprocessing — continuum
removal, normalization, probability-simplex projection — is applied
identically to the reference and to every pixel before matching.

The module also exposes a full **multi-method consensus pipeline**
(`method=consensus`) that runs all 17 base methods simultaneously,
calibrates each score map to a true per-pixel probability via an empirical
CDF rank transform, down-weights correlated methods using an inter-method
diversity analysis, and fuses the result into a single hotspot probability
map plus four diagnostic maps (agreement, entropy, conflict, spread).

*i.hyper.sleuth* is part of the **i.hyper** module family for VNIR-SWIR
hyperspectral data import, processing, and analysis in GRASS GIS.

### Reference spectrum formats

#### Inline (`reference=`)

Comma-separated `wavelength:reflectance` pairs passed directly as a command
option.  Colons and semicolons are both accepted as pair separators; pairs
may also be whitespace-delimited.  Scientific notation is supported.

::: code

    # Colon separator, comma list (most common)
    reference="450:0.04,550:0.11,670:0.05,750:0.40,900:0.45,1650:0.22,2200:0.18"

    # Semicolon separator
    reference="450;0.04,550;0.11,670;0.05"

    # Whitespace list
    reference="450:0.04 550:0.11 670:0.05"

    # Scientific notation
    reference="4.5e2:4.0e-2,5.5e2:1.1e-1,8.0e2:4.0e-1"

:::

At least 2 pairs are required.  Wavelength units must match the sensor
metadata (typically nanometres).  Reflectance should be in [0, 1]; values
above 2 trigger a warning that the data may be in percent reflectance.

#### CSV file (`reference_file=`)

Two columns `wavelength,reflectance`, one pair per row.  Any row whose first
field is non-numeric (header line, comment, blank line) is silently skipped.
Pairs are sorted by wavelength before use.

**With header:**

::: code

    wavelength,reflectance
    450,0.04
    550,0.11
    670,0.05
    800,0.42
    2200,0.18

:::

**Header-less:**

::: code

    450,0.04
    550,0.11
    670,0.05

:::

**With comments (non-numeric lines skipped):**

::: code

    # kaolinite — USGS Spectral Library 7
    # wavelength (nm), reflectance [0-1]
    wavelength,reflectance
    2165,0.22
    2195,0.18
    2205,0.09
    2240,0.21
    2320,0.31

:::

#### JSON file (`reference_file=`)

Four distinct JSON layouts are accepted:

**1. Array of pairs** (compact):

::: code

    [[450, 0.04], [550, 0.11], [670, 0.05], [800, 0.42], [2200, 0.18]]

:::

**2. Parallel arrays** (ENVI / spectral library style):

::: code

    {
        "wavelengths":  [450, 550, 670, 800, 2200],
        "reflectances": [0.04, 0.11, 0.05, 0.42, 0.18]
    }

:::

Key aliases accepted: ``"wavelength"`` or ``"wl"`` for the wavelength array;
``"reflectance"`` or ``"r"`` for the reflectance array.

**3. Named list** (``"data"``, ``"spectrum"``, or ``"pairs"`` key):

::: code

    {"data": [[450, 0.04], [550, 0.11], [670, 0.05]]}

:::

::: code

    {"spectrum": [[450, 0.04], [550, 0.11], [670, 0.05]]}

:::

**4. Short-key parallel arrays:**

::: code

    {"wl": [450, 550, 670, 800], "r": [0.04, 0.11, 0.05, 0.42]}

:::

All JSON variants are sorted by wavelength before use.

#### Wavelength units

Reference wavelengths must be in the same units as the sensor band metadata
(usually nanometres).  The following unit strings in band metadata are
converted automatically to nm: ``um`` / ``µm`` / ``micrometer``,
``m`` / ``meter``.  If your reference file uses µm (e.g., USGS ``.asc``
exports), convert before use:

::: code

    python3 -c "
    import csv
    for row in csv.reader(open('kaolinite.csv')):
        try: print(f'{float(row[0])*1000:.2f},{row[1]}')
        except: print(','.join(row))
    " > kaolinite_nm.csv

:::

### Similarity methods

| Key | Name | Category | Core formula |
|-----|------|----------|-------------|
| `sam` | Spectral Angle Mapper | Geometric | θ = arccos(r·p / \|r\|\|p\|); sim = 1 − 2θ/π |
| `sid` | Spectral Information Divergence | Information theory | SID = D(r‖p) + D(p‖r); sim = exp(−SID) |
| `sid_sam` | SID × tan(SAM) | Combined | sim = exp(−SID·tan θ) |
| `ed` | Euclidean Distance | Distance | sim = 1 / (1 + \|r−p\|₂ / √n) |
| `sad` | Spectral Absolute Difference | Distance | sim = 1 / (1 + mean\|rᵢ−pᵢ\|) |
| `sca` | Spectral Correlation Angle | Statistical | Pearson r mapped to [0, 1] |
| `cr_sam` | Continuum-Removed SAM | Morphological | upper-hull CR then SAM |
| `cr_ed` | Continuum-Removed ED | Morphological | upper-hull CR then L2 distance |
| `gd1` | 1st-Derivative Shape Matching | Signal analysis | finite-diff derivative, then SAM |
| `gd2` | 2nd-Derivative Shape Matching | Signal analysis | 2nd finite-diff, then SAM |
| `xcorr` | Normalized Cross-Correlation | Signal analysis | max NCC over lags ±W; sim = (max+1)/2 |
| `dtw` | Dynamic Time Warping | Signal analysis | Sakoe-Chiba DTW; sim = exp(−DTW/n) |
| `ssim` | Spectral SSIM | Signal analysis | luminance × contrast × structure |
| `jsd` | Jensen-Shannon Divergence | Information theory | JSD = (KLD(r‖m)+KLD(p‖m))/2; sim = exp(−JSD) |
| `bhatt` | Bhattacharyya Coefficient | Statistical | BC = Σ√(rᵢpᵢ) ∈ [0, 1] directly |
| `mtf` | Matched Tuned Filter | Subpixel | w = Σ⁻¹(d−μ); score percentile-normalised |
| `cem` | Constrained Energy Minimization | Subpixel | w = Σ⁻¹d/(dᵀΣ⁻¹d); score percentile-normalised |
| `ensemble` | Borda-count rank fusion | Meta | sum of per-method pixel ranks |
| `consensus` | Calibrated probability fusion | Meta | CDF calibration + diversity weights + fusion |

Multiple methods can be specified as a comma-separated list
(`method=sam,sid,bhatt,dtw`).  When `output_prefix=` is set, each method
produces its own similarity map `{prefix}_{method}`.

### Method details

#### SAM — Spectral Angle Mapper

The angle between the reference vector **r** and the pixel vector **p** in
*n*-dimensional reflectance space:

    θ = arccos( r · p / (|r| · |p|) )     θ ∈ [0, π/2]
    similarity = 1 − 2θ/π

Scale-invariant: insensitive to illumination magnitude.  Recommended as a
first-pass method; threshold 0.97 (≈5°) for tight match, 0.90 (≈26°)
for loose.

#### SID — Spectral Information Divergence

Each spectrum is treated as a discrete probability distribution (values are
normalised to sum to one before computing).  The symmetric KL divergence is:

    SID = D(p‖q) + D(q‖p) = Σᵢ pᵢ ln(pᵢ/qᵢ) + qᵢ ln(qᵢ/pᵢ)
    similarity = exp(−SID)

Sensitive to subtle redistribution of spectral energy between bands.
Recommended with the `-z` flag.

#### SID-SAM hybrid

    similarity = exp(−SID · tan θ_SAM)

Combines probabilistic and angular discrimination.  Particularly effective
when both spectral shape and energy distribution differ between target and
background.

#### ED / SAD — Distance methods

    ED  similarity = 1 / (1 + ‖r−p‖₂ / √n)
    SAD similarity = 1 / (1 + mean|rᵢ−pᵢ|)

Simple and fast.  Sensitive to overall magnitude offset; use
`normalize=vector` or `normalize=minmax` to remove illumination effects.
SAD (L1) is more robust to individual outlier bands than ED (L2).

#### SCA — Spectral Correlation Angle

Pearson correlation coefficient between the two spectra:

    SCA = (Σ (r̄ᵢ·p̄ᵢ)) / (‖r̄‖ · ‖p̄‖)    where ̄ denotes mean-centring

Mapped to [0, 1] as `(SCA + 1) / 2`.  Equivalent to SAM applied to
mean-centered spectra.  Captures spectral shape independently of mean level.

#### CR-SAM / CR-ED — Continuum-Removed methods

The upper convex hull of the spectrum (wavelength as x-axis, reflectance as
y-axis) is computed using a Graham-scan variant.  The continuum-removed
spectrum at each band is `CR(λ) = ρ(λ) / hull(λ)`.  SAM or L2 distance is
then applied to the CR spectra.

Isolates absorption-feature shape, removing broadband albedo and slope
contributions.  Best for mineral identification where absorption position and
depth matter more than overall brightness.

**Note:** this computation cannot be vectorized over pixels and involves a
per-pixel loop.  Expect roughly 10× slower throughput than pure-linear
methods.

#### GD1 / GD2 — Derivative Shape Matching

First and second finite differences of the resampled spectra:

    gd1ᵢ = ρᵢ₊₁ − ρᵢ
    gd2ᵢ = ρᵢ₊₁ − 2ρᵢ + ρᵢ₋₁

SAM is then applied to the derivative vector.  GD1 is highly sensitive to
slope transitions and absorption-edge positions; insensitive to overall level
and broadband curvature — analogous to high-pass filtering before matching.
GD2 responds only to local curvature (absorption-band centres and inflection
points).  GD2 requires well-calibrated data with low noise.

#### XCORR — Normalized Cross-Correlation

NCC is computed at integer lags k ∈ [−W, +W] (W = `shift_window=`):

    NCC(k) = (r̄ · p̄_shift(k)) / (‖r̄‖ · ‖p̄_shift(k)‖)
    similarity = (max_k NCC(k) + 1) / 2

Tolerates small wavelength-calibration offsets between sensor and reference.

#### DTW — Dynamic Time Warping

Sakoe-Chiba band DTW with a constraint of W = `shift_window=` bands,
implemented as a rolling two-row window (constant memory):

    DTW_norm = min-cost alignment / n_bands
    similarity = exp(−DTW_norm)

Captures non-linear stretching of absorption features across sensors.
Chunked over CHUNK=512 pixels to bound peak memory usage.

#### SSIM — Spectral Structural Similarity Index

Wang et al. (2004) adapted to 1-D spectra:

    L = (2μ_r μ_p + C₁) / (μ_r² + μ_p² + C₁)     [luminance]
    C = (2σ_r σ_p + C₂) / (σ_r² + σ_p² + C₂)     [contrast]
    S = (σ_rp + C₃)    / (σ_r σ_p + C₃)           [structure]
    SSIM = L · C · S ∈ [−1, 1];   similarity = (SSIM + 1) / 2

Captures perceptually meaningful deviations across all three components
(mean, variance, covariance) simultaneously.

#### JSD — Jensen-Shannon Divergence

    m = (p + q) / 2
    JSD = (KLD(p‖m) + KLD(q‖m)) / 2 ∈ [0, ln 2]
    similarity = exp(−JSD)

Always well-defined (avoids log(0) even for exact zeros via the mixture m).
Recommended with the `-z` flag.

#### Bhattacharyya Coefficient

    BC = Σᵢ √(pᵢ qᵢ) ∈ [0, 1]

Measures overlap between two non-negative spectra treated as probability
distributions.  Already a similarity: no further transform needed.
Robust to noise in individual bands.  Recommended with the `-z` flag.

#### MTF — Matched Tuned Filter

Reed & Yu (1990) adaptive matched filter.  Builds a full image covariance
and constructs a linear detector:

    w = Σ⁻¹(d − μ) / (d − μ)ᵀ Σ⁻¹(d − μ)

where **μ** is the image mean spectrum, **Σ** is the image covariance, and
**d** is the target signature.  Maximises the signal-to-background ratio for
the target.  Scores are percentile-normalised to [0, 1].  Requires loading
the full cube to compute **Σ** (Tikhonov regularisation
`Σ ← Σ + ε·tr(Σ)/n·I` prevents singularity).

#### CEM — Constrained Energy Minimization

Chang & Heinz (2000).  Minimises mean output energy subject to the
constraint that the target response equals 1:

    w = Σ⁻¹d / (dᵀ Σ⁻¹d)

Uses only the correlation matrix (no explicit background model).  Effective
for detecting targets occupying a small fraction of pixels.  Same
normalisation and regularisation as MTF.

#### Ensemble — Borda-count rank fusion

Each pixel is ranked 1–N within each requested base method.  Ranks are
summed across methods and normalised to [0, 1].  Robust to scale differences
between methods; reduces sensitivity to any single method's failure mode.
Requires at least one other method in the method list.

### Consensus analysis (`method=consensus`)

When `consensus` is requested the module executes a four-step pipeline:

**Step 1 — Compute all base methods.**  All 17 methods except
`ensemble` / `consensus` are run against the cube.  Already-computed maps
(identified by `output_prefix=`) are reused to avoid redundant computation.

**Step 2 — Empirical CDF calibration.**  Each score map is rank-transformed
to a uniform probability in (0, 1]:

    p_m(i) = rank(score_m(i)) / N_pixels

This removes scale bias that would otherwise allow high-range methods (SAM ∈
[0.8, 1.0]) to dominate over low-range methods (ED ∈ [0.0, 0.2]).  The
calibrated maps are written as `{prefix}_cal_{method}` when
`output_prefix=` is set.

**Step 3 — Diversity weighting.**  The full *k × k* Pearson correlation
matrix is built across calibrated maps.  Each method receives weight:

    w_i ∝ 1 / (mean_{j≠i} |r_{ij}| + 0.15)

so that correlated clusters (e.g., SAM + SCA which both measure spectral
angle) do not over-count shared evidence.  Weights are rescaled so that
`mean(w) = 1`.  The weights and correlation matrix are printed when
`-v` is set.

**Step 4 — Fusion.**  Six modes are available via `fusion_mode=`:

| Mode | Formula | Characteristics |
|------|---------|-----------------|
| `rank_product` | exp(Σᵢ wᵢ ln pᵢ) | Weighted geometric mean; AND-like; robust (default) |
| `fisher` | 1 − χ²_sf(−2 Σᵢ wᵢ ln(1−pᵢ), df_eff) | Proper p-value from combined probability test (Fisher 1932) |
| `stouffer` | Φ(Σᵢ wᵢ Φ⁻¹(pᵢ) / √Σᵢ wᵢ²) | Diversity weights enter exactly via Z-score combination |
| `group_product` | geometric mean within groups; arithmetic mean across | AND within SAM/distance/info groups; OR across groups |
| `harmonic` | 1 / Σᵢ wᵢ/pᵢ | Strictest: all methods must simultaneously agree |
| `min` | min_i pᵢ | Absolute strictest; dominated by the single worst method |

For the Fisher mode, the effective degrees of freedom are
`df_eff = 2 · (Σᵢ wᵢ)² / Σᵢ wᵢ²`.

### Consensus output maps

When `output_prefix=` is set, the following maps are written in addition to
the primary `output=` hotspot probability:

| Map | Content |
|-----|---------|
| `{prefix}_consensus_agreement` | Fraction of methods voting above `agreement_threshold` [0, 1] |
| `{prefix}_consensus_entropy` | Normalised Shannon entropy of calibrated scores: 0 = unanimous, 1 = maximal conflict |
| `{prefix}_consensus_conflict` | Pixels that are simultaneously high-probability AND high-entropy (review these) |
| `{prefix}_consensus_spread` | Standard deviation of calibrated scores per pixel |
| `{prefix}_cal_{method}` | Rank-calibrated probability for each of the 17 base methods |
| `{prefix}_{method}` | Raw similarity score for each base method |

### Parameters

| Parameter | Default | Description |
|-----------|---------|-------------|
| `input=` | — | Input hyperspectral 3D raster (from `i.hyper.import` / `i.hyper.atcorr`) |
| `output=` | — | Output similarity map (FCELL, [0, 1]) |
| `reference=` | — | Inline `wl:r,...` spectrum string; mutually exclusive with `reference_file=` |
| `reference_file=` | — | Path to CSV or JSON spectrum file; mutually exclusive with `reference=` |
| `method=` | `sam` | Comma-separated list of similarity methods |
| `fusion_mode=` | `rank_product` | Fusion strategy for `method=consensus` |
| `agreement_threshold=` | `0.80` | Calibrated-probability threshold for the per-pixel agreement count (consensus only) |
| `output_prefix=` | — | Prefix for per-method output maps; enables map caching in consensus |
| `resample=` | `linear` | Interpolation used to resample the reference to the sensor wavelength grid: `linear`, `cubic`, `pchip` |
| `normalize=` | `none` | Spectrum normalisation before matching (see Normalization options) |
| `shift_window=` | `3` | Maximum band-shift for shift-tolerant methods (`xcorr`, `dtw`); 0 disables shifting |
| `min_wavelength=` | — | Lower wavelength limit (nm); restricts matching to the sensor/reference overlap |
| `max_wavelength=` | — | Upper wavelength limit (nm); restricts matching to the sensor/reference overlap |
| `coordinates=` | — | `east,north` for single-pixel point-mode analysis (requires `-p`) |

### Flags

| Flag | Effect |
|------|--------|
| `-n` | Only use bands marked `valid=1` in band metadata |
| `-i` | Info mode: print band coverage and LUT summary, then exit |
| `-v` | Verbose: per-method scores in point mode; correlation matrix and diversity weights in consensus mode |
| `-c` | Apply upper-convex-hull continuum removal to both reference and pixel spectra before matching |
| `-p` | Point mode: extract spectrum at `coordinates=` and print a ranked per-method score table |
| `-z` | Normalise both reference and pixel spectra to the probability simplex (sum-to-one) |

### Preprocessing flags

| Flag | Effect | Recommended with |
|------|--------|-----------------|
| `-c` | Apply upper-convex-hull continuum removal to every pixel and to the reference before matching. | `sam`, `ed`, `sca` — removes illumination / slope bias |
| `-z` | Normalise spectra to the probability simplex (sum-to-one, all values ≥ 0) before matching. | `sid`, `jsd`, `bhatt` — these methods assume probability distributions |

### Normalization options (`normalize=`)

| Option | Transform |
|--------|-----------|
| `none` | Raw reflectance (default) |
| `area` | Divide by spectral sum; total power = 1 |
| `max` | Divide by maximum band value |
| `minmax` | Map range [min, max] → [0, 1] |
| `vector` | Divide by L2 norm; unit vector in spectral space |

### Point mode (`-p`)

When `-p` is set together with `coordinates=east,north`,
*i.hyper.sleuth* extracts the spectrum at the given geographic location and
prints a ranked similarity table for every requested method.  No raster
output is produced.  Useful for validation, threshold selection, and
method-behaviour inspection before running full-image analysis.

## NOTES

### WavelengthLUT

The reference spectrum and the sensor wavelength grid will almost always
differ in sampling and range.  A `WavelengthLUT` is built once before any
pixel processing:

- `np.searchsorted` indices `left_idx`, `right_idx` and linear blend
  weights `alpha` are precomputed for every destination band.
- `apply(src_vals)` is O(n_bands) with no binary search: a single
  gather-and-blend over the two precomputed index arrays.
- `apply_cube(cube)` extends the same operation vectorized over all pixels
  via NumPy broadcasting.

The LUT also tracks:

- `valid_dst` — which sensor bands fall inside the reference wavelength range
  (bands outside are edge-filled and flagged as at risk of bias).
- `valid_src` — which reference points fall inside the sensor range
  (features outside are unobservable and trigger a warning).
- `overlap_lo / overlap_hi` — the exact wavelength interval common to both
  grids, used by `min_wavelength=` / `max_wavelength=`.

Use `-i` (info mode) to inspect the coverage report before processing.

### Input requirements

The module expects a 3D raster map with wavelength metadata stored in
band-level metadata following the *i.hyper* standard:
**wavelength**, **FWHM**, **valid**, and **unit**.  Such maps are produced
by *i.hyper.import* or *i.hyper.atcorr*.

All wavelengths must be in the same unit as the sensor metadata (typically
nanometres).  The module automatically converts µm and m to nm when reading
band metadata.

Spectra must be in surface reflectance units (0–1 range).  Top-of-atmosphere
radiance or raw DN values will produce invalid results.

### Computational region

The module works on the current computational region, not on the whole cube:
set the region first and only that window is read and written.  Memory is
rows x cols x bands x 4 bytes, so a 0.03 m window of 900 x 930 cells over 408
bands needs about 1.4 GB, and a large scene has to be processed in tiles and
patched afterwards with *r.patch*.

The cube is read with *r3.what*, one call per strip of rows, which reads only
the voxels of the region.  A 3D raster is stored as compressed 3D tiles, so a
strip asking for every band of a contiguous block of rows is one pass over the
tiles that cover it; reading band by band instead touches every tile of a
whole tile layer and discards all but one of its depths.

### Output map types

All output maps are **floating-point FCELL** rasters in [0, 1].  The primary
`output=` map contains the similarity / hotspot probability.  All maps share
a blue → yellow → red colour ramp applied automatically via **r.colors**
(`0 = blue, 0.5 = yellow, 1 = red`).

### Performance

| Method class | Speed | Note |
|---|---|---|
| `sam`, `sid`, `ed`, `sad`, `sca`, `jsd`, `bhatt`, `ssim`, `xcorr`, `gd1`, `gd2` | Fast | Fully vectorized over all pixels |
| `mtf`, `cem` | Fast | One k×k covariance inversion, then linear |
| `dtw` | Moderate | Chunked Sakoe-Chiba rolling-window O(n·W); controlled by `shift_window=` |
| `cr_sam`, `cr_ed` | Slow | Per-pixel Graham-scan upper convex hull; ~10× slower than linear methods |
| `consensus` | Slow (first run) | Runs all 17 base methods; subsequent runs with `output_prefix=` reuse cached maps |

For a 1000 × 1000 image with 200 bands, fast methods complete in seconds;
`cr_sam`/`cr_ed` may take several minutes; `dtw` with default
`shift_window=3` is intermediate.

Reading the cube dominates. Measured on one 623 x 897 window over 408 bands
(228 M voxels) of a 0.03 m drone mosaic, with the runs interleaved so that a
page-cache advantage would show up within a route rather than between them:

| Cube read | Time | Peak RSS |
|---|---|---|
| *r3.what*, blocks on the tile grid | 133 s, 135 s | 0.94 GB |
| one 2D band map per band | 193 s, 189 s | 1.94 GB |

Both return the same values. *r3.what* is the default: it is 1.4x faster,
holds one copy of the cube, and reports a null voxel as NaN instead of
writing it into a temporary raster first. One 623 x 897 tile with
`method=sam,cr_sam` takes 3 min 39 s in all, so the methods themselves are a
minor part of the cost.

### Band tolerance

When the sensor and reference wavelength grids overlap only partially:

- Sensor bands outside the reference range are edge-filled (nearest
  boundary value) and printed as warnings.
- Reference features outside the sensor range are unobservable; the module
  warns which spectral region is missing.
- Use `min_wavelength=` / `max_wavelength=` to restrict matching to the
  overlap interval reported by `-i` mode.

### Threshold selection

Method-specific similarity thresholds vary significantly.  As a rough guide:

- **sam**: 0.97 (≈5°) tight target match, 0.90 (≈26°) loose
- **sid / jsd / bhatt**: > 0.8 indicates strong similarity
- **consensus probability**: > 0.7 conservative hotspot, > 0.5 candidate

Use `-p` point mode on known target and background pixels to calibrate
thresholds for your specific sensor and target.

### Flags

The **-n** flag restricts processing to only bands marked as valid
(`valid=1`) in metadata.  This excludes atmospheric water vapour absorption
bands (around 1400 nm and 1900 nm) flagged during import.

The **-i** flag prints band coverage and WavelengthLUT diagnostics (including
the LUT coverage report, edge-fill warnings, and unobservable reference
features) without processing any raster data.  Run this first.

The **-v** flag prints per-method similarity scores in point mode, and the
inter-method correlation matrix and diversity weights in consensus mode.

The **-c** flag applies upper-convex-hull continuum removal before matching.
Note: `cr_sam` and `cr_ed` always apply continuum removal internally; `-c`
additionally applies it to all other requested methods.

The **-p** flag activates point mode: extracts the spectrum at
`coordinates=east,north` and prints a ranked similarity table.  No raster
output is written.

The **-z** flag normalises both reference and pixel spectra to the
probability simplex (sum-to-one, all values ≥ 0) before matching.
Recommended for `sid`, `jsd`, and `bhatt`.

## EXAMPLES

::: code

    # SAM match against a kaolinite USGS library entry
    i.hyper.sleuth input=scene_atcorr output=kaolinite_sam \
      reference_file=kaolinite_usgs.csv method=sam

:::

::: code

    # Full consensus analysis with all methods + all diagnostic maps
    i.hyper.sleuth input=scene_atcorr output=hotspot \
      reference_file=target.csv \
      method=consensus fusion_mode=group_product \
      output_prefix=tgt

    # Produces:
    #   tgt_consensus          — hotspot probability map
    #   tgt_consensus_agreement, _entropy, _conflict, _spread  — diagnostics
    #   tgt_cal_sam, tgt_cal_sid, ... (16 calibrated probability maps)
    #   tgt_sam, tgt_sid, ...         (17 raw similarity maps)

:::

::: code

    # Point inspection: all methods at one pixel, verbose output
    i.hyper.sleuth input=scene_atcorr output=_ \
      reference="450:0.04,670:0.05,800:0.42,2200:0.18" \
      method=sam,sid,bhatt,dtw,mtf,consensus \
      coordinates="452300,4325100" -p -v

:::

::: code

    # Six methods + ensemble, per-method maps, PCHIP resampling
    i.hyper.sleuth input=scene_atcorr output=best \
      reference_file=chlorophyll_a.json \
      method=sam,cr_sam,gd1,jsd,bhatt,ensemble \
      output_prefix=chl normalize=minmax resample=pchip -c

:::

::: code

    # Subpixel mineral detection with CEM and MTF
    i.hyper.sleuth input=scene_atcorr output=kaolinite_sub \
      reference_file=kaolinite_usgs.csv \
      method=cem,mtf,ensemble output_prefix=kaolinite

:::

::: code

    # Check band coverage and WavelengthLUT diagnostics before processing
    i.hyper.sleuth input=scene_atcorr output=_ \
      reference_file=target.csv method=sam -i

    # Console output (example):
    #   src [400–2500 nm, n=200] → dst [350–2500 nm, n=242]
    #   overlap [400–2500 nm]
    #   edge-fill risk: 42 dst bands below src range (350–399 nm)
    #   unobservable: 0 src features outside dst range

:::

::: code

    # Consensus with Stouffer fusion, strict agreement threshold
    i.hyper.sleuth input=scene_atcorr output=hotspot_strict \
      reference_file=chlorophyll_a.csv \
      method=consensus fusion_mode=stouffer \
      agreement_threshold=0.90 \
      output_prefix=chl_strict

:::

::: code

    # Restrict matching to SWIR for mineral identification
    i.hyper.sleuth input=scene_atcorr output=min_match \
      reference_file=kaolinite_usgs.csv method=sam,cr_sam,gd2 \
      min_wavelength=1000 max_wavelength=2500 output_prefix=min

:::

## SEE ALSO

[i.hyper.import](i.hyper.import.html),
[i.hyper.atcorr](i.hyper.atcorr.html),
[i.hyper.continuum](i.hyper.continuum.html),
[i.hyper.spectroscopy](i.hyper.spectroscopy.html),
[i.hyper.geology](i.hyper.geology.html),
[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html),
[r.colors](https://grass.osgeo.org/grass-stable/manuals/r.colors.html),
[r.univar](https://grass.osgeo.org/grass-stable/manuals/r.univar.html),
[r3.info](https://grass.osgeo.org/grass-stable/manuals/r3.info.html),
[r3.what](https://grass.osgeo.org/grass-stable/manuals/r3.what.html)

## REFERENCES

- Kruse F.A., Lefkoff A.B., Boardman J.W., Heidebrecht K.B., Shapiro A.T.,
  Barloon P.J., Goetz A.F.H. (1993): The spectral image processing system
  (SIPS) — Interactive visualization and analysis of imaging spectrometer
  data. *Remote Sensing of Environment*, 44, 145–163.
- Chang C.I. (2000): An information-theoretic approach to spectral
  variability, similarity, and discrimination for hyperspectral image
  analysis. *IEEE Trans. Inf. Theory*, 46(5), 1927–1932.
- Clark R.N., King T.V.V., Klejwa M., Swayze G.A. (1987): High spectral
  resolution reflectance spectroscopy of minerals. *J. Geophys. Res.*,
  92(B12), 12653–12680.
- Reed I.S., Yu X. (1990): Adaptive multiple-band CFAR detection of an
  optical pattern with unknown spectral distribution. *IEEE Trans. Acoust.
  Speech Signal Process.*, 38(10), 1760–1770.
- Chang C.I., Heinz D.C. (2000): Constrained subpixel target detection for
  remotely sensed imagery. *IEEE Trans. Geosci. Remote Sens.*, 38(3),
  1144–1159.
- Wang Z., Bovik A.C., Sheikh H.R., Simoncelli E.P. (2004): Image quality
  assessment: from error visibility to structural similarity. *IEEE Trans.
  Image Process.*, 13(4), 600–612.
- Sakoe H., Chiba S. (1978): Dynamic programming algorithm optimization for
  spoken word recognition. *IEEE Trans. Acoust. Speech Signal Process.*,
  26(1), 43–49.
- Fisher R.A. (1932): *Statistical Methods for Research Workers*, 4th ed.
  Oliver and Boyd, Edinburgh.
- Stouffer S.A., Suchman E.A., DeVinney L.C., Star S.A., Williams R.M.
  (1949): *The American Soldier: Adjustment During Army Life*, vol. 1.
  Princeton University Press.

## AUTHORS

Yann Chemin, GRASS Development Team.

Part of the *i.hyper* module family for VNIR-SWIR hyperspectral data
processing in GRASS GIS.

