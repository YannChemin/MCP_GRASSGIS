# i.hyper.geology

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/i.hyper.geology`
> **Language**: make, python. Entry point: `i.hyper.geology.py`.
> **Status**: local source; not necessarily published online.

Geological rock family classification, weathering grade and alteration type mapping from hyperspectral imagery

## Interface (from parser directives / C definitions)

Flags:

- `-n` Only include bands marked as valid (valid=1)
- `-m` Output individual mineral indicator maps (output_prefix required)
- `-i` Info mode - print spectral coverage and diagnostic capabilities without processing
- `-v` Verbose reporting of mineral indicator scores per class

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input |  | yes |  |  | Input hyperspectral 3D raster map (from i.hyper.import) |
| output_family |  | yes |  |  | Output rock family classification raster map (integer classes 0-9) |
| output_weathering |  | no |  |  | Output weathering grade raster map (W0-W5, integer 0-5) |
| output_alteration |  | no |  |  | Output alteration type raster map (integer 1-10) |
| output_prefix | string | no |  |  | Prefix for individual mineral indicator output maps (requires -m flag) |
| min_wavelength | double | no |  |  | Minimum wavelength to consider (nm); overrides sensor range |
| max_wavelength | double | no |  |  | Maximum wavelength to consider (nm); overrides sensor range |

## Source map

- `i.hyper.geology.py`: `get_raster3d_info@164`, `parse_wavelength_from_metadata@173`, `parse_wavelengths_from_3d_comments@197`, `convert_wavelength_to_nm@222`, `_load_hyper_json_bands@236`, `get_all_band_wavelengths@274`, `_load_g3d_lib@395`, `extract_band_slices@415`, `find_band@463`, `band_map_name@475`, `assess_coverage@484`, `print_info@517`, `make_tmp_name@585`, `remove_tmp_maps@589`, `compute_band_depth@606`, `compute_ratio@630`, `compute_constant@644`, `compute_all_indicators@657`, `build_class_scores@894`, `build_family_classification@1004`, `build_weathering_map@1085`, `build_alteration_map@1130`, `set_family_colors@1185`, `set_weathering_colors@1203`, `set_alteration_colors@1217`, `set_family_categories@1235`, `set_weathering_categories@1244`, `set_alteration_categories@1253`, `set_map_metadata@1262`, `output_mineral_maps@1277`, `main@1318`
- `testsuite/generate_test_data.py`: `_fresh_mafic@64`, `_goethite@88`, `_kaolinite@110`, `_white_mica@142`, `_carbonate@164`, `_gypsum_amd@188`, `_serpentinite@228`, `_noise_expr@313`, `inject_band_metadata@323`, `create_scene_bands@354`, `create_scene_3d@372`, `create_scene@388`, `cleanup_scene@420`, `setup_test_region@436`, `main@457`
- `testsuite/test_i_hyper_geology.py`: `_univar@65`, `_raster_values_in_set@72`
- `testsuite/test_ras3d_common.py`: `_check_ras3d@45`, `open_cube_checked@71`, `assert_band_valid@81`, `install_ras3d_shim@90`, `load_addon@97`, `remove_wl_sidecar@141`, `make_wl_sidecar@159`
- `testsuite/test_ras3d_geology.py`: `test_shim_installs@16`, `test_open_wyvern_geotiff@26`, `test_open_tanager_hdf5@38`, `test_read_all_bands_wyvern@50`, `test_read_all_bands_tanager@62`, `test_wavelength_sidecar@75`, `test_get_region_from_shim@96`

## Documentation found in the project

<!-- source: i.hyper.geology.html -->

## DESCRIPTION

*i.hyper.geology* performs geological rock family classification, mineralogical range assessment, and weathering grade mapping from hyperspectral imagery imported as 3D raster maps (`raster_3d`) by [i.hyper.import](i.hyper.import.html).

The module reads wavelength metadata from hyperspectral 3D raster bands and computes up to 15 spectral indicators from VNIR (400-1000 nm) and SWIR (1000-2500 nm) diagnostic absorption features. These indicators drive three expert-system classifications: rock family (8 classes), weathering grade (W0-W5), and hydrothermal/supergene alteration type (10 categories).

*i.hyper.geology* is part of the **i.hyper** module family designed for hyperspectral data import, processing, and analysis in GRASS. It provides a geologically interpretable output suite for mineral exploration, mine-site mapping, lithological survey, and environmental monitoring of acid mine drainage (AMD).

### Rock family classification

Eight rock families plus an uncertain class are mapped:

| Class | Label                     | Key diagnostic features                                              |
|-------|---------------------------|----------------------------------------------------------------------|
| 0     | Masked                    | NDVI \> 0.3 (vegetation/water)                                       |
| 1     | Mafic                     | Fe<sup>2+</sup> ~1000 nm, Mg-OH 2320 nm (chlorite), Fe-oxide VNIR    |
| 2     | Ultramafic                | Strong Mg-OH 2315-2325 nm, Fe<sup>2+</sup> 900/1050 nm, absent Al-OH |
| 3     | Felsic                    | Al-OH dominant 2195-2220 nm, alunite/kaolinite possible              |
| 4     | Intermediate              | Mixed Fe<sup>2+</sup> + Al-OH + Mg-OH (hornblende)                   |
| 5     | Carbonate sedimentary     | CO<sub>3</sub> absorption 2340 nm (calcite) / 2320 nm (dolomite)     |
| 6     | Siliciclastic sedimentary | Clay Al-OH 2200-2220 nm, Fe-oxide staining                           |
| 7     | Metamorphic               | Mica + chlorite + amphibole, low Fe-oxide                            |
| 8     | Evaporite/Sulphate        | Gypsum 1750 nm, alunite 2270 nm, jarosite VNIR                       |
| 9     | Uncertain/Mixed           | No dominant class above minimum score threshold                      |

### Weathering grade

Six ISRM-inspired weathering grades are assessed spectroscopically:

| Grade | Label                | Spectral signature                                                        |
|-------|----------------------|---------------------------------------------------------------------------|
| W0    | Fresh                | Primary minerals dominant, Fe<sup>2+</sup> intact, no clay/oxide coatings |
| W1    | Slightly weathered   | Minor Fe-oxide staining, primary minerals still dominant                  |
| W2    | Moderately weathered | Strengthening Fe-oxide, incipient kaolinite/chlorite                      |
| W3    | Highly weathered     | Strong Fe-oxide, clay minerals dominant                                   |
| W4    | Completely weathered | Very strong Fe-oxide (laterite), clay-dominant spectrum                   |
| W5    | Residual soil        | Deep laterite/bauxite profile, goethite/hematite at maximum               |

### Alteration type

Ten hydrothermal and supergene alteration categories support mining and exploration applications:

| Code | Type                 | Key minerals                                                                          |
|------|----------------------|---------------------------------------------------------------------------------------|
| 1    | Unaltered            | Primary mineralogy, all indicators low                                                |
| 2    | Propylitic           | Chlorite + calcite + epidote                                                          |
| 3    | Phyllic              | White mica (sericite/muscovite) 2195-2210 nm                                          |
| 4    | Argillic             | Kaolinite 2165/2205 nm                                                                |
| 5    | Advanced argillic    | Alunite + dickite/pyrophyllite                                                        |
| 6    | Supergene            | Secondary goethite/hematite, low jarosite                                             |
| 7    | AMD active           | Jarosite + efflorescent sulphates                                                     |
| 8    | AMD mature           | Hydrated goethite/schwertmannite                                                      |
| 9    | Carbonate alteration | Carbonatization, skarn, calcite veining; CO<sub>3</sub> \> 0.06, low Al-OH, low Mg-OH |
| 10   | Serpentinization     | Serpentine + talc + chlorite (ultramafic); Mg-OH \> 0.08, no Al-OH                    |

## NOTES

### Input requirements

The module expects input data to be a 3D raster map created by *i.hyper.import* or any 3D raster with wavelength metadata stored in band-level metadata following the *i.hyper* standard format: **wavelength**, **FWHM**, **valid**, and **unit**.

Spectra must be in surface reflectance units (0-1 range). Top-of-atmosphere radiance or raw digital numbers will produce invalid results. Apply atmospheric correction (e.g., *i.hyper.atcorr*) before using this module.

### Output map types

Classification maps (`output_family`, `output_weathering`, `output_alteration`) are **integer CELL** rasters with category labels assigned automatically. Indicator maps (`{output_prefix}_{name}`, produced with **-m**) are **floating-point FCELL** rasters.

| Output                                   | Type         | Value range | Meaning                                    |
|------------------------------------------|--------------|-------------|--------------------------------------------|
| output_family                            | integer CELL | 0 – 9       | Rock family class                          |
| output_weathering                        | integer CELL | 0 – 5       | Weathering grade W0–W5                     |
| output_alteration                        | integer CELL | 1 – 10      | Alteration type code                       |
| {prefix}\_band_depth                     | float FCELL  | 0.0 – ~0.8  | Normalised absorption depth (0 = none)     |
| {prefix}\_hematite_vnir / fe_oxide_broad | float FCELL  | 0.5 – 3.0   | Reflectance ratio (\>1 = Fe-oxide present) |
| {prefix}\_aloh_position                  | float FCELL  | 0.2 – 5.0   | Al-OH position ratio                       |
| {prefix}\_reactivity_index               | float FCELL  | 0.66 – 2.11 | AMD reactivity (Tolentino et al. 2025)     |
| {prefix}\_clay_mixture_index             | float FCELL  | 1.15 – 4.34 | Clay mixture richness                      |

### Spectral indicators

The module computes 15 spectral indicators via **r.mapcalc**. Each indicator targets a specific mineral absorption feature.

**Band depth indicators** use the normalized band depth formula:

<div class="code">

    band_depth = max(0, 1 - rho_center / mean(rho_left, rho_right))

</div>

The value is 0.0 when there is no absorption at the target wavelength. It increases with absorption strength:

| Value     | Interpretation                                                                                                                                                              |
|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 0.00      | No absorption (flat or peaked spectrum)                                                                                                                                     |
| 0.01–0.03 | Trace / below detection                                                                                                                                                     |
| 0.03–0.06 | Detectable absorption                                                                                                                                                       |
| 0.06–0.15 | Moderate to strong — classifier thresholds fall in this range (e.g. Al-OH \> 0.06 → phyllic/argillic; Mg-OH \> 0.08 → serpentinization; CO₃ \> 0.06 → carbonate alteration) |
| \> 0.15   | Strong absorption; nearly pure or concentrated mineral surface                                                                                                              |

| Indicator      | Target (nm) | Bands used (nm)    | Mineral target                      |
|----------------|-------------|--------------------|-------------------------------------|
| jarosite_vnir  | 430         | 400 / 430 / 470    | Jarosite, AMD sulphates             |
| goethite_900   | 900         | 750 / 900 / 1050   | Goethite, Fe-oxide                  |
| ferrous_1000   | 1000        | 850 / 1000 / 1200  | Pyroxene, olivine (Fe<sup>2+</sup>) |
| hydroxyl_1400  | 1400        | 1350 / 1400 / 1500 | Hydroxyl overtone                   |
| water_1900     | 1900        | 1800 / 1900 / 2000 | H<sub>2</sub>O, hydrated minerals   |
| gypsum_1750    | 1750        | 1700 / 1750 / 1800 | Gypsum SO<sub>4</sub>               |
| aloh_2200      | 2200        | 2100 / 2200 / 2280 | Al-OH (kaolinite, mica, alunite)    |
| alunite_2270   | 2270        | 2220 / 2270 / 2310 | Alunite SO<sub>4</sub>              |
| mgoh_2300      | 2320        | 2250 / 2320 / 2400 | Mg-OH (chlorite, serpentine, talc)  |
| carbonate_2340 | 2340        | 2290 / 2340 / 2400 | CO<sub>3</sub> (calcite, dolomite)  |

**Ratio indicators:**

| Indicator      | Formula           | Interpretation                                                                |
|----------------|-------------------|-------------------------------------------------------------------------------|
| hematite_vnir  | rho630 / rho490   | Fe<sup>3+</sup> hematite doublet; \>1.2 indicates hematite                    |
| fe_oxide_broad | rho750 / rho550   | Broad Fe<sup>3+</sup> charge-transfer; \>1.5 indicates strong Fe-oxide        |
| aloh_position  | rho2165 / rho2220 | \>1.0 = muscovite direction (phyllic); \<1.0 = kaolinite direction (argillic) |

**Composite indices** from Tolentino et al. (2025):

| Index              | Formula                                   | Range                                         |
|--------------------|-------------------------------------------|-----------------------------------------------|
| reactivity_index   | (rho2210 + rho2395) / (rho2285 + rho2330) | 0.66 – 2.11; \> 1.5 = AMD-reactive            |
| clay_mixture_index | (rho2168 × rho2224) / rho2198             | 1.15 – 4.34; \> 2.0 = clay-rich mixed surface |

### Classification method

Rock family classification uses a weighted scoring approach. For each of the 8 rock families a score is computed as a weighted linear combination of relevant spectral indicators. The class with the maximum score (minimum threshold 0.15) is assigned. When indicator bands are absent (no band within 25 nm tolerance of the target wavelength), the indicator is set to a neutral constant and does not penalize any class.

Vegetation pixels (NDVI \> 0.3, using bands near 678 and 800 nm) are masked to class 0.

The priority order for tie-breaking when scores are equal is: Evaporite/Sulphate \> Carbonate \> Ultramafic \> Mafic \> Metamorphic \> Felsic \> Intermediate \> Siliciclastic.

### Flags

The **-n** flag restricts processing to only bands marked as valid (`valid=1`) in the metadata. This is useful for excluding atmospheric water vapour absorption bands (around 1400 and 1900 nm) if they were flagged during import. Note that flagging the 1400 and 1900 nm water vapour bands will disable the *hydroxyl_1400* and *water_1900* indicators.

The **-i** flag prints spectral coverage diagnostics and capability assessment without processing any raster data. Use this first to understand what geological information is accessible from a given sensor dataset.

The **-m** flag outputs all 15 individual spectral indicator maps using the provided `output_prefix`. These floating-point maps are useful for threshold tuning, visual inspection, or input to custom classification workflows.

The **-v** flag prints diagnostic messages listing the exact wavelength of each band used for each indicator computation. Useful for validating sensor-to-wavelength matching.

### Band slice extraction

When 2D band-slice rasters are not pre-created by *i.hyper.import* (e.g. direct 3D raster imports via `r3.in.bin`), the module extracts slices on-the-fly using `Rast3d_extract_z_slice()` from the GRASS raster3d library (`libgrass_g3d`). The function opens the 3D map with `RASTER3D_NO_CACHE` and calls `Rast3d_get_block()` in tile-bulk mode: only tiles covering the target Z level are loaded exactly once from disk, versus one function call per voxel with the default cache-based API. Only the bands required for indicator computation are extracted, not the entire depth dimension of the cube.

### Limitations

- Classification accuracy depends strongly on SWIR coverage (1000-2500 nm). VNIR-only sensors will miss critical carbonate, clay, and hydroxyl features.
- Spectra must be in surface reflectance units (0-1 range).
- Dense vegetation cover (NDVI \> 0.3) is masked; sparse vegetation or mixed pixels may still influence results.
- Lithological units with complex mineral mixtures may fall into the Uncertain/Mixed class (9).
- The 25 nm band tolerance may cause incorrect band selection for sensors with large spectral gaps.

## EXAMPLES

<div class="code">

    # Basic rock family mapping from EnMAP data
    i.hyper.geology input=enmap \
                    output_family=enmap_rock_family

</div>

<div class="code">

    # Full geological assessment suite
    i.hyper.geology input=prisma \
                    output_family=prisma_lithology \
                    output_weathering=prisma_weathering \
                    output_alteration=prisma_alteration

</div>

<div class="code">

    # Check spectral capabilities before processing
    i.hyper.geology input=tanager \
                    output_family=dummy \
                    -i

    # Console output (example):
    # ============================================================
    # i.hyper.geology - Geological Assessment Capabilities
    # ============================================================
    # Sensor spectral coverage: 400.0 - 2500.0 nm (400 bands)
    #
    # Spectral Region Coverage:
    #   VNIR Fe-oxide (400-1000 nm):   AVAILABLE - 200 bands
    #   NIR Fe2+ (900-1100 nm):         AVAILABLE - 20 bands
    #   SWIR OH/H2O (1350-1450 nm):     AVAILABLE - 8 bands
    #   SWIR H2O (1800-2000 nm):        AVAILABLE - 18 bands
    #   SWIR Al-OH (2100-2300 nm):      AVAILABLE - 36 bands
    #   SWIR Mg-OH (2250-2400 nm):      AVAILABLE - 28 bands
    #   SWIR CO3 (2290-2400 nm):        AVAILABLE - 20 bands

</div>

<div class="code">

    # Map only valid bands, export mineral indicator maps
    i.hyper.geology input=enmap \
                    output_family=enmap_lithology \
                    output_weathering=enmap_weathering \
                    output_alteration=enmap_alteration \
                    output_prefix=enmap_minerals \
                    -n -m

    # This produces maps such as:
    #   enmap_minerals_aloh_2200
    #   enmap_minerals_mgoh_2300
    #   enmap_minerals_carbonate_2340
    #   enmap_minerals_goethite_900
    #   enmap_minerals_gypsum_1750
    #   ... (15 total indicator maps)

</div>

<div class="code">

    # AMD monitoring workflow for mine site
    # Step 1: Import drone VNIR-SWIR hyperspectral data
    i.hyper.import input=/data/drone_hsi.hdr \
                   product=envi \
                   output=drone_hsi

    # Step 2: Full geological assessment with verbose reporting
    i.hyper.geology input=drone_hsi \
                    output_family=drone_lithology \
                    output_weathering=drone_weathering \
                    output_alteration=drone_alteration \
                    output_prefix=drone_minerals \
                    -n -m -v

    # Step 3: Extract AMD-affected areas (alteration class 7 = AMD active)
    r.mapcalc expression="amd_mask = if(drone_alteration == 7, 1, null())"

    # Step 4: Statistics on AMD extent
    r.univar map=amd_mask

    # Step 5: Visualize
    d.rast map=drone_alteration
    d.legend raster=drone_alteration

</div>

<div class="code">

    # Bauxite prospectivity mapping
    # High weathering grades (W4-W5) in felsic/intermediate rocks
    # indicate bauxite formation potential (Kouzeli et al. 2025)
    i.hyper.geology input=satellite_hsi \
                    output_family=lithology \
                    output_weathering=weathering

    r.mapcalc expression="bauxite_prospective = \
        if((weathering == 4 || weathering == 5) && \
           (lithology == 3 || lithology == 4), 1, null())"

    r.colors map=bauxite_prospective color=bgyr

</div>

<div class="code">

    # Limit processing to SWIR range for alteration mapping only
    i.hyper.geology input=enmap \
                    output_family=enmap_family \
                    output_alteration=enmap_alteration \
                    min_wavelength=1000 \
                    max_wavelength=2500

</div>

## SEE ALSO

[i.hyper.import](i.hyper.import.html), [i.hyper.continuum](i.hyper.continuum.html), [i.hyper.indices](i.hyper.indices.html), [i.hyper.albedo](i.hyper.albedo.html), [i.hyper.rgb](i.hyper.rgb.html), [r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html), [r.colors](https://grass.osgeo.org/grass-stable/manuals/r.colors.html), [r.category](https://grass.osgeo.org/grass-stable/manuals/r.category.html), [r.univar](https://grass.osgeo.org/grass-stable/manuals/r.univar.html), [r3.info](https://grass.osgeo.org/grass-stable/manuals/r3.info.html)

## REFERENCES

- Koerting, F., et al. (2024). VNIR-SWIR Imaging Spectroscopy for Mining: A Review of Methods and Applications. *Mining*, 4, 1013-1057. [doi:10.3390/mining4040056](https://doi.org/10.3390/mining4040056)
- Tolentino, P.L.M., et al. (2025). Drone-Based VNIR-SWIR Hyperspectral Imaging for Acid Mine Drainage Characterisation. *Drones*, 9, 313. [doi:10.3390/drones9050313](https://doi.org/10.3390/drones9050313)
- Kouzeli, K., et al. (2025). Exploitation of Satellite Imagery for Bauxite Mine Waste Characterisation. *ISPRS Archives*, Vol. XLVIII-2/W4. [doi:10.5194/isprs-archives-XLVIII-2-W4-2025](https://doi.org/10.5194/isprs-archives-XLVIII-2-W4-2025)
- Clark, R.N., et al. (1990). High spectral resolution reflectance spectroscopy of minerals. *Journal of Geophysical Research: Solid Earth*, 95(B8), 12653-12680.
- Hunt, G.R. (1977). Spectral signatures of particulate minerals in the visible and near infrared. *Geophysics*, 42(3), 501-513.
- Kokaly, R.F., et al. (2017). USGS Spectral Library Version 7. U.S. Geological Survey Data Series 1035. [doi:10.3133/ds1035](https://doi.org/10.3133/ds1035)

## AUTHORS

Created for the i.hyper module family

Based on spectral geology methods from Koerting et al. (2024), Tolentino et al. (2025), and Kouzeli et al. (2025).

<!-- source: i.hyper.geology.md -->

## DESCRIPTION

*i.hyper.geology* performs geological rock family classification,
mineralogical range assessment, and weathering grade mapping from
hyperspectral imagery imported as 3D raster maps (`raster_3d`) by
[i.hyper.import](i.hyper.import.html).

The module reads wavelength metadata from hyperspectral 3D raster bands
and computes up to 15 spectral indicators from VNIR (400-1000 nm) and
SWIR (1000-2500 nm) diagnostic absorption features. These indicators
drive three expert-system classifications: rock family (8 classes),
weathering grade (W0-W5), and hydrothermal/supergene alteration type
(10 categories).

*i.hyper.geology* is part of the **i.hyper** module family designed for
hyperspectral data import, processing, and analysis in GRASS. It
provides a geologically interpretable output suite for mineral exploration,
mine-site mapping, lithological survey, and environmental monitoring of
acid mine drainage (AMD).

### Rock family classification

Eight rock families plus an uncertain class are mapped:

| Class | Label | Key diagnostic features |
|-------|-------|------------------------|
| 0 | Masked | NDVI > 0.3 (vegetation) |
| 1 | Mafic | Fe2+ ~1000 nm, Mg-OH 2320 nm (chlorite), Fe-oxide VNIR |
| 2 | Ultramafic | Strong Mg-OH 2315-2325 nm, Fe2+ 900/1050 nm, absent Al-OH |
| 3 | Felsic | Al-OH dominant 2195-2220 nm, alunite/kaolinite possible |
| 4 | Intermediate | Mixed Fe2+ + Al-OH + Mg-OH (hornblende) |
| 5 | Carbonate sedimentary | CO3 absorption 2340 nm (calcite) / 2320 nm (dolomite) |
| 6 | Siliciclastic sedimentary | Clay Al-OH 2200-2220 nm, Fe-oxide staining |
| 7 | Metamorphic | Mica + chlorite + amphibole, low Fe-oxide |
| 8 | Evaporite/Sulphate | Gypsum 1750 nm, alunite 2270 nm, jarosite VNIR |
| 9 | Uncertain/Mixed | No dominant class above minimum score threshold |

### Weathering grade

Six ISRM-inspired weathering grades are assessed spectroscopically:

| Grade | Label | Spectral signature |
|-------|-------|--------------------|
| W0 | Fresh | Primary minerals dominant, Fe2+ intact, no clay/oxide coatings |
| W1 | Slightly weathered | Minor Fe-oxide staining, primary minerals still dominant |
| W2 | Moderately weathered | Strengthening Fe-oxide, incipient kaolinite/chlorite |
| W3 | Highly weathered | Strong Fe-oxide, clay minerals dominant |
| W4 | Completely weathered | Very strong Fe-oxide (laterite), clay-dominant spectrum |
| W5 | Residual soil | Deep laterite/bauxite profile, goethite/hematite at maximum |

### Alteration type

Ten hydrothermal and supergene alteration categories support mining and
exploration applications:

| Code | Type | Key minerals |
|------|------|-------------|
| 1 | Unaltered | Primary mineralogy, all indicators low |
| 2 | Propylitic | Chlorite + calcite + epidote |
| 3 | Phyllic | White mica (sericite/muscovite) 2195-2210 nm |
| 4 | Argillic | Kaolinite 2165/2205 nm |
| 5 | Advanced argillic | Alunite + dickite/pyrophyllite |
| 6 | Supergene | Secondary goethite/hematite, low jarosite |
| 7 | AMD active | Jarosite + efflorescent sulphates |
| 8 | AMD mature | Hydrated goethite/schwertmannite |
| 9 | Carbonate alteration | Carbonatization, skarn, calcite veining; CO₃ > 0.06, low Al-OH, low Mg-OH |
| 10 | Serpentinization | Serpentine + talc + chlorite (ultramafic); Mg-OH > 0.08, no Al-OH |

## NOTES

### Input requirements

The module expects input data to be a 3D raster map created by
*i.hyper.import* or any 3D raster with wavelength metadata stored in
band-level metadata following the *i.hyper* standard format:
**wavelength**, **FWHM**, **valid**, and **unit**.

### Output map types

Classification output maps (`output_family`, `output_weathering`,
`output_alteration`) are **integer CELL** rasters with category labels
assigned automatically.  Indicator maps (`{output_prefix}_{name}`, produced
with `-m`) are **floating-point FCELL** rasters.

### Spectral indicators

The module computes 15 spectral indicators via **r.mapcalc**.

**Band depth indicators** — formula: `max(0, 1 - rho_c / mean(rho_l, rho_r))`

The value is 0.0 when the center band is brighter than or equal to the
local continuum (no absorption), and increases with absorption strength.
Typical interpretation:

- 0.00 : no absorption
- 0.01–0.03 : trace / below detection
- 0.03–0.06 : detectable (used as lower classifier thresholds)
- 0.06–0.15 : moderate to strong (e.g. Al-OH > 0.06 → phyllic/argillic; Mg-OH > 0.08 → serpentinization)
- > 0.15 : strong; nearly pure mineral surface

Indicators and their band triplets:

- `jarosite_vnir` : depth at 430 nm (400/430/470 nm bands)
- `goethite_900` : depth at 900 nm (750/900/1050 nm)
- `ferrous_1000` : depth at 1000 nm; pyroxene/olivine Fe2+ (850/1000/1200 nm)
- `hydroxyl_1400` : depth at 1400 nm; OH overtone (1350/1400/1500 nm)
- `water_1900` : depth at 1900 nm; H2O combination (1800/1900/2000 nm)
- `gypsum_1750` : depth at 1750 nm; gypsum SO4 feature (1700/1750/1800 nm)
- `aloh_2200` : depth at 2200 nm; Al-OH minerals (2100/2200/2280 nm)
- `alunite_2270` : depth at 2270 nm; alunite SO4 (2220/2270/2310 nm)
- `mgoh_2300` : depth at 2320 nm; Mg-OH minerals (2250/2320/2400 nm)
- `carbonate_2340` : depth at 2340 nm; CO3 (2290/2340/2400 nm)

**Ratio indicators** — value is dimensionless (reflectance ratio):

- `hematite_vnir` : rho630/rho490; hematite doublet Fe3+; **> 1.2** indicates hematite
- `fe_oxide_broad` : rho750/rho550; broad Fe3+ charge-transfer; **> 1.5** indicates strong Fe-oxide
- `aloh_position` : rho2165/rho2220; **> 1.0** = muscovite direction (phyllic); **< 1.0** = kaolinite direction (argillic)

**Composite indices** from Tolentino et al. (2025):

- `reactivity_index` : (rho2210 + rho2395) / (rho2285 + rho2330); range 0.66–2.11; **> 1.5** = AMD-reactive
- `clay_mixture_index` : (rho2168 × rho2224) / rho2198; range 1.15–4.34; **> 2.0** = clay-rich mixed surface

### Classification method

Rock family classification uses a weighted scoring approach. For each
of the 8 rock families, a score is computed as a weighted linear
combination of relevant spectral indicators. The class with the maximum
score (minimum threshold 0.15) is assigned. When indicator bands are
absent (no band within 25 nm tolerance), the indicator is set to a
neutral constant and does not penalize any class. Vegetation pixels
(NDVI > 0.3) are masked to class 0.

The priority order for tie-breaking when scores are equal is:
Evaporite/Sulphate > Carbonate > Ultramafic > Mafic > Metamorphic >
Felsic > Intermediate > Siliciclastic.

### Band slice extraction

When 2D band-slice rasters are not pre-created by *i.hyper.import* (e.g.
direct 3D raster imports via `r3.in.bin`), the module extracts slices
on-the-fly using `Rast3d_extract_z_slice()` from the GRASS raster3d
library (`libgrass_g3d`).  The function opens the 3D map with
`RASTER3D_NO_CACHE` and calls `Rast3d_get_block()` in tile-bulk mode:
only tiles covering the target Z level are loaded exactly once from disk,
versus one function call per voxel with the default cache-based API.
Only the bands required for indicator computation are extracted, not the
entire depth dimension of the cube.

### Band tolerance

The **find_band()** function uses a default tolerance of 25 nm when
searching for the closest band to each diagnostic wavelength. If no band
falls within this window, the indicator is disabled and a warning is
issued. The tolerance ensures robustness to slight wavelength shifts
between sensors (EnMAP ~6.5 nm sampling, PRISMA ~10 nm, DESIS/Tanager
~2-3 nm).

### Flags

The **-n** flag restricts processing to only bands marked as valid
(`valid=1`) in the metadata. This excludes atmospheric water vapour
absorption bands (around 1400 and 1900 nm) if they were flagged during
import.

The **-i** flag prints spectral coverage diagnostics and capability
assessment without processing any raster data. Use this first to
understand what geological information is accessible from a given sensor
dataset.

The **-m** flag outputs all 15 individual spectral indicator maps using
the provided `output_prefix`. These floating-point maps are useful for
threshold tuning, visual inspection, or input to custom classification
workflows.

The **-v** flag prints diagnostic messages listing the exact wavelength
of each band used for each indicator computation. Useful for validating
sensor-to-wavelength matching.

### Output metadata

All output maps receive category labels (via **r.category**) and
descriptive metadata (via **r.support**). Color tables are automatically
assigned: a geological color scheme for the family map, a cold-to-warm
gradient for weathering, and a categorical scheme for alteration.

### Limitations

- Classification accuracy depends strongly on SWIR coverage (1000-2500 nm).
  VNIR-only sensors (e.g., Sentinel-2) will miss critical carbonate,
  clay, and hydroxyl features.
- Spectra must be in surface reflectance units (0-1 range). Top-of-
  atmosphere radiance or DN values will produce invalid results.
- Dense vegetation cover (NDVI > 0.3) is masked; sparse vegetation or
  mixed pixels may still influence results.
- Lithological units with complex mineral mixtures (e.g., migmatites,
  mixed volcanics) may fall into the Uncertain/Mixed class.
- The 25 nm band tolerance may cause incorrect band selection for
  sensors with large spectral gaps (e.g., missing SWIR2 region).

## EXAMPLES

::: code

    # Basic rock family mapping from EnMAP data
    i.hyper.geology input=enmap \
                    output_family=enmap_rock_family

:::

::: code

    # Full geological assessment suite
    i.hyper.geology input=prisma \
                    output_family=prisma_lithology \
                    output_weathering=prisma_weathering \
                    output_alteration=prisma_alteration

:::

::: code

    # Check spectral capabilities before processing
    i.hyper.geology input=tanager \
                    output_family=dummy \
                    -i

    # Console output (example):
    # ============================================================
    # i.hyper.geology - Geological Assessment Capabilities
    # ============================================================
    # Sensor spectral coverage: 400.0 - 2500.0 nm (400 bands)
    #
    # Spectral Region Coverage:
    #   VNIR Fe-oxide (400-1000 nm):   AVAILABLE - 200 bands
    #   NIR Fe2+ (900-1100 nm):         AVAILABLE - 20 bands
    #   SWIR OH/H2O (1350-1450 nm):     AVAILABLE - 8 bands
    #   SWIR H2O (1800-2000 nm):        AVAILABLE - 18 bands
    #   SWIR Al-OH (2100-2300 nm):      AVAILABLE - 36 bands
    #   SWIR Mg-OH (2250-2400 nm):      AVAILABLE - 28 bands
    #   SWIR CO3 (2290-2400 nm):        AVAILABLE - 20 bands

:::

::: code

    # Map only valid bands, export mineral indicator maps
    i.hyper.geology input=enmap \
                    output_family=enmap_lithology \
                    output_weathering=enmap_weathering \
                    output_alteration=enmap_alteration \
                    output_prefix=enmap_minerals \
                    -n -m

    # This produces maps such as:
    #   enmap_minerals_aloh_2200
    #   enmap_minerals_mgoh_2300
    #   enmap_minerals_carbonate_2340
    #   enmap_minerals_goethite_900
    #   enmap_minerals_gypsum_1750
    #   ... (15 total indicator maps)

:::

::: code

    # AMD monitoring workflow for mine site
    # Step 1: Import drone VNIR-SWIR hyperspectral data
    i.hyper.import input=/data/drone_hsi.hdr \
                   product=envi \
                   output=drone_hsi

    # Step 2: Atmospheric correction (if not already corrected)
    # i.hyper.atcorr ...

    # Step 3: Full geological assessment
    i.hyper.geology input=drone_hsi \
                    output_family=drone_lithology \
                    output_weathering=drone_weathering \
                    output_alteration=drone_alteration \
                    output_prefix=drone_minerals \
                    -n -m -v

    # Step 4: Extract AMD-affected areas (alteration class 7 = AMD active)
    r.mapcalc expression="amd_mask = if(drone_alteration == 7, 1, null())"

    # Step 5: Statistics on AMD extent
    r.univar map=amd_mask

    # Step 6: Visualize
    d.rast map=drone_alteration
    d.legend raster=drone_alteration

:::

::: code

    # Bauxite prospectivity mapping using weathering output
    # High weathering grades (W4-W5) in felsic/intermediate rocks
    # are indicative of bauxite formation potential
    i.hyper.geology input=satellite_hsi \
                    output_family=lithology \
                    output_weathering=weathering

    r.mapcalc expression="bauxite_prospective = \
        if((weathering == 4 || weathering == 5) && \
           (lithology == 3 || lithology == 4), 1, null())"

    r.colors map=bauxite_prospective color=bgyr

:::

::: code

    # Limit processing to SWIR range for alteration mapping only
    i.hyper.geology input=enmap \
                    output_family=enmap_family \
                    output_alteration=enmap_alteration \
                    min_wavelength=1000 \
                    max_wavelength=2500

:::

## SEE ALSO

[i.hyper.import](i.hyper.import.html),
[i.hyper.continuum](i.hyper.continuum.html),
[i.hyper.indices](i.hyper.indices.html),
[i.hyper.albedo](i.hyper.albedo.html),
[i.hyper.rgb](i.hyper.rgb.html),
[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html),
[r.colors](https://grass.osgeo.org/grass-stable/manuals/r.colors.html),
[r.category](https://grass.osgeo.org/grass-stable/manuals/r.category.html),
[r.univar](https://grass.osgeo.org/grass-stable/manuals/r.univar.html),
[r3.info](https://grass.osgeo.org/grass-stable/manuals/r3.info.html)

## REFERENCES

- Koerting, F., et al. (2024). VNIR-SWIR Imaging Spectroscopy for
  Mining: A Review of Methods and Applications. *Mining*, 4, 1013-1057.
  https://doi.org/10.3390/mining4040056
- Tolentino, P.L.M., et al. (2025). Drone-Based VNIR-SWIR Hyperspectral
  Imaging for Acid Mine Drainage Characterisation. *Drones*, 9, 313.
  https://doi.org/10.3390/drones9050313
- Kouzeli, K., et al. (2025). Exploitation of Satellite Imagery for
  Bauxite Mine Waste Characterisation. *ISPRS Archives*, Vol. XLVIII-2/W4.
  https://doi.org/10.5194/isprs-archives-XLVIII-2-W4-2025
- Clark, R.N., et al. (1990). High spectral resolution reflectance
  spectroscopy of minerals. *Journal of Geophysical Research: Solid
  Earth*, 95(B8), 12653-12680.
- Hunt, G.R. (1977). Spectral signatures of particulate minerals in the
  visible and near infrared. *Geophysics*, 42(3), 501-513.
- Kokaly, R.F., et al. (2017). USGS Spectral Library Version 7. U.S.
  Geological Survey Data Series 1035.
  https://doi.org/10.3133/ds1035

## AUTHORS

Created for the i.hyper module family

Based on spectral geology methods from Koerting et al. (2024),
Tolentino et al. (2025), and Kouzeli et al. (2025).

