# i.hyper.atcorr

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/i.hyper.atcorr`
> **Language**: c, javascript, make, python. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

TOA radiance per µm or per nm; wavelengths and units are read from 

**Label**: Output surface reflectance 3D raster map

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| lut |  |  |  |  | Binary LUT (*.lut) with R_atm, T_down, T_up, s_alb  |
| sza |  |  |  |  | Solar zenith angle (0–89°, required if no metadata,  |
| vza |  |  |  |  | View zenith angle (0–60°, default: 0, overrides metadata) |
| raa |  |  |  |  | Relative azimuth angle (default: 0°, overrides metadata) |
| altitude |  |  |  |  | Observer altitude in km (<=0 ground, 0–100 aircraft, >=100  |
| atmosphere |  |  |  |  | Standard atmosphere model (default: us62) |
| aerosol |  |  |  |  | Aerosol model (default: continental; use 'custom' with  |
| mie_r |  |  |  | 0.10 | Custom Mie: log-normal mode radius [µm]  |
| mie_sigma |  |  |  | 1.50 | Custom Mie: geometric standard deviation σ_g (typical 1.4-1.8) |
| mie_mr |  |  |  | 1.45 | Custom Mie: real refractive index at 550 nm  |
| mie_mi |  |  |  | 0.005 | Custom Mie: imaginary refractive index at 550  |
| ozone |  |  |  |  | Total ozone column in DU (default: 300, overrides metadata) |
| brdf |  |  |  | lambertian | Surface BRDF model (default: lambertian) |
| brdf_params |  |  |  |  | Up to 5 comma-separated floats for the chosen BRDF model:\n |
| aod |  |  |  | 0.0,0.05,0.1,0.2,0.4,0.8 | AOD at 550 nm grid (comma-separated) |
| h2o |  |  |  | 0.5,1.0,1.5,2.0,3.5,5.0 | Column water vapour grid in g/cm² (comma-separated) |
| wl_min |  |  |  | 400 | Minimum wavelength (nm, default: 400) |
| wl_max |  |  |  | 2500 | Maximum wavelength (nm, default: 2500) |
| wl_step |  |  |  | 10 | Wavelength step (nm, default: 10) |
| doy |  |  |  |  | Day of year (1–366, default: 180, overrides metadata) |
| aod_val |  |  |  |  | Scene AOD at 550 nm (default: 0.1, overrides metadata) |
| h2o_map |  |  |  |  | 2-D raster of column water vapour in g/cm² |
| smooth |  |  |  | 0 | Spatially smooths aod_map= and h2o_map= before correction.  |
| adj_psf |  |  |  | 0 | Environmental PSF radius for Vermote 1997 adjacency correction.  |
| uncertainty |  |  |  | 0 | Output uncertainty 3D raster map (requires -u flag) |
| oe_sigma_aod |  |  |  | 0.5 | Controls how strongly the OE solution is pulled toward aod_val=.  |
| oe_sigma_h2o |  |  |  | 1.0 | Controls H₂O prior strength. 1.0 = broad (±1 g/cm²); 0.5 = tight. |
| dem |  |  |  | 0 | 2-D elevation raster [m above sea level].  |
| view_azimuth |  |  |  |  | 2-D raster of per-pixel view azimuth angles.  |
| mcd43_fiso |  |  |  |  | Seven comma-separated f_iso kernel weights from MCD43A1  |
| mcd43_fvol |  |  |  |  | Seven comma-separated f_vol (RossThick volumetric) kernel weights. |
| mcd43_fgeo |  |  |  |  | Seven comma-separated f_geo (LiSparse geometric) kernel weights. |
| dasf |  |  |  | 0.10 | Controls spectral smoothness of the disaggregated kernel weights.  |

## Source map

- `libsixsv/developer_tests/_support.py`: `_find_lib@33`, `omp_get_max_threads@69`, `omp_set_num_threads@77`, `omp_get_num_devices@85`, `_fptr@143`, `compute_lut@260`, `srf_compute_is_disabled@274`, `lut_slice@295`, `invert@326`, `solar_E0@339`, `earth_sun_dist2@355`, `chand@366`, `pressure_profile@416`, `fixed_us62_reference_after_init@431`, `gas_transmittance@449`, `gas_quantities@465`, `odrayl@513`, `csalbr@526`, `gauss@545`, `spatial_box_filter@565`, `spatial_gaussian_filter@592`
- `libsixsv/developer_tests/generate_6sv21_extended_reference.py`: `snap_to_sixs_grid@17`, `values@34`, `verify_checkout@38`, `satellite_input@70`, `aircraft_input@95`, `enmap_rgb_input@118`, `run@151`, `main@190`
- `libsixsv/developer_tests/generate_6sv21_reference.py`: `verify_checkout@22`, `sixs_input@54`, `values@75`, `run_case@79`, `main@116`
- `libsixsv/developer_tests/test_6sv21_extended_parity.py`: `compute_case@17`, `test_polarized_aerosol_and_bdm_parity@58`, `test_aircraft_partial_column_parity@86`, `test_positive_surface_pressure_parity@111`, `test_water_continuum_parity@161`, `test_ground_observer_parity@180`
- `libsixsv/developer_tests/test_6sv21_pipeline_parity.py`: `corrected_lut@17`, `test_satellite_continental_coefficients_match_6sv21@34`, `test_fortran_toa_reflectance_recovers_surface_reflectance@62`
- `libsixsv/developer_tests/test_fortran_compat.py`: `_ensure_fortran_objects@73`, `_compile_driver@84`, `_run_driver@96`
- `libsixsv/developer_tests/test_lut.py`: `_make_lut@50`
- `libsixsv/examples/01_basic_lut.c`: `main@16`
- `libsixsv/examples/01_basic_lut.py`: `_fp@74`, `compute_lut@80`, `lut_slice@140`, `invert@158`
- `libsixsv/examples/02_scene_correction.c`: `main@22`
- `libsixsv/examples/02_scene_correction.py`: `_fp@71`, `compute_lut@75`, `lut_slice@131`, `invert@148`
- `libsixsv/examples/03_retrievals.c`: `fill_band@29`, `main@35`
- `libsixsv/examples/03_retrievals.py`: `_fp@73`, `compute_lut@77`, `band@145`
- `libsixsv/examples/04_brdf.c`: `main@27`
- `libsixsv/examples/04_brdf.py`: `_fp@35`
- `libsixsv/examples/05_spatial_filters.c`: `main@29`
- `libsixsv/examples/05_spatial_filters.py`: `_fp@72`, `compute_lut@76`, `lut_slice@132`
- `libsixsv/examples/06_full_pipeline.c`: `fill_band@41`, `main@47`
- `libsixsv/examples/06_full_pipeline.py`: `_fp@78`, `compute_lut@82`, `lut_slice@138`, `invert@155`
- `libsixsv/src/aeroprof.c`: `sixs_aeroprof@31`
- `libsixsv/src/aerosol.c`: `sixs_aerosol_init@44`
- `libsixsv/src/atcorr.c`: `atcorr_version@19`
- `libsixsv/src/atmosphere.c`: `sixs_init_atmosphere@212`
- `libsixsv/src/brdf.c`: `clampf@32`, `brdf_rahman@39`, `brdf_roujean@65`, `brdf_hapke@94`, `brdf_ocean@124`, `brdf_minnaert@204`, `brdf_rossthick_std@362`, `brdf_lisparse_std@384`
- `libsixsv/src/chand.c`: `sixs_chand@25`
- `libsixsv/src/csalbr.c`: `fintexp1@15`, `fintexp3@34`, `sixs_csalbr@50`
- `libsixsv/src/discom.c`: `set_aerosol_phase_matrix@45`
- `libsixsv/src/gas_abs.c`: `get_gas_coef@28`, `profile_columns@336`, `sixs_gas_profile_columns@367`, `default_columns@372`, `column_scale@381`
- `libsixsv/src/gauss.c`: `sixs_gauss@23`, `sixs_gauss_setup@70`
- `libsixsv/src/lut.c`: `atcorr_compute_lut@73`, `find_bracket@297`
- `libsixsv/src/oe_invert.c`: `_h2o_depth@65`
- `libsixsv/src/possol.c`: `day_number@20`
- `libsixsv/src/pressure.c`: `compute_columns@28`, `sixs_pressure_checked@75`, `sixs_pressure@194`, `sixs_pressure_columns@213`, `sixs_presplane@220`
- `libsixsv/src/rayleigh.c`: `sixs_odrayl@27`
- `libsixsv/src/retrieve.c`: `retrieve_pressure_isa@296`, `_float_cmp@467`, `retrieve_aod_maiac@488`, `leaf_albedo_nir@803`
- `libsixsv/src/solar.c`: `sixs_E0@19`, `sixs_earth_sun_dist2@46`
- `libsixsv/src/spatial.c`: `spatial_gaussian_filter@131`
- `libsixsv/src/spectral_brdf.c`: `spectral_smooth_tikhonov@102`
- `libsixsv/src/srf_conv.c`: `gas_spectrum_free@98`, `find_uvspec@117`, `find_data_path@160`, `interp1d_nm@260`, `atcorr_srf_free@670`
- `libsixsv/src/surface_model.c`: `interp1@81`, `surface_model_alloc@107`, `surface_model_discrepancy@268`, `surface_model_free@290`
- `libsixsv/src/terrain.c`: `skyview_factor@70`, `atcorr_terrain_T_up@129`
- `libsixsv/src/trunca.c`: `sixs_trunca@29`
- `libsixsv/src/uncertainty.c`: `cmp_float_asc@33`, `uncertainty_estimate_nedl@55`
- `libsixsv/tools/extract_aerosol_polar_tables.py`: `numbers@15`, `parse_vector@22`, `parse_phase@40`, `format_vector@63`, `format_matrix@68`, `main@79`
- `libsixsv/tools/extract_gas_tables.py`: `parse_acr@23`, `format_table@41`, `parse_data_array@57`, `format_vector@80`, `main@90`
- `main.c`: `json_write_string@219`, `write_json_member@266`, `write_atcorr_metadata@275`, `remove_raster3d_output@384`, `wavelength_unit_name@397`, `wavelength_to_um@408`, `fwhm_to_um@421`, `kv_unescape@434`, `parse_csv_floats@613`, `write_u32@635`, `write_i32@640`, `write_f32a@650`, `radiance_um_factor@660`, `parse_band_wl@700`, `find_closest_band@857`, `main@1756`
- `python/atcorr.py`: `version@157`, `solar_E0@162`, `earth_sun_dist2@177`, `compute_lut@246`, `lut_slice@328`, `invert@381`, `apply_srf_correction@435`, `retrieve_pressure_isa@645`, `retrieve_h2o_940@653`, `retrieve_h2o_triplet@685`, `retrieve_h2o_consensus@739`, `retrieve_o3_chappuis@776`, `retrieve_aod_ddv@793`, `retrieve_pressure_o2a@831`, `retrieve_quality_mask@860`, `retrieve_aod_maiac@901`, `oe_invert_aod_h2o@920`, `spectral_smooth_tikhonov@1041`, `mcd43_disaggregate@1069`, `retrieve_dasf@1130`
- `tests/test_basic.c`: `main@29`
- `tests/test_reflectance.py`: `_load_data@108`, `_compute_correction@133`, `_t_total@157`, `_invert@162`, `_build_masks@176`, `_per_wavelength_stats@203`, `_print_report@242`
- `testsuite/test_fortran_compat.py`: `_ensure_fortran_objects@54`, `_compile_driver@67`, `_run_driver@79`, `_c_chand@102`, `_c_odrayl@124`, `_c_csalbr@135`, `_c_gauss@149`
- `testsuite/test_lut.py`: `_make_lut@36`
- `testsuite/test_retrievals.py`: `_uniform@35`
- `tools/extract_tables.py`: `fortran_float@18`, `extract_data_array@24`, `_extract_values_from_data@70`, `extract_2d_array_ordered@87`, `extract_acr_array@189`, `write_gas_tables@248`, `extract_aerosol_component@394`, `write_aerosol_tables@474`, `write_solar_table@556`

## Documentation found in the project

<!-- source: i.hyper.atcorr.html -->

## DESCRIPTION

*i.hyper.atcorr* performs atmospheric correction of a hyperspectral 3D raster map. The input is calibrated top of atmosphere spectral radiance. The output is unitless bottom of atmosphere surface reflectance.

The module uses the 6SV2.1 radiative transfer model to compute a lookup table over aerosol optical depth (AOD) at 550 nm, column water vapour, and wavelength. It converts radiance to top of atmosphere reflectance using the acquisition day, solar zenith angle, and solar irradiance spectrum, then interpolates the lookup table to invert surface reflectance.

The *lut* option writes the table computed by the current invocation. It is output-only and is never read as correction input. A lookup table can be written without correcting a raster. Correction requires both *input* and *output*; *lut* may additionally save the table used by that correction.

Atmospheric conditions can be supplied as scene values with *aod_val* and *h2o_val*, or as raster maps with *aod_map* and *h2o_map*. Raster map values take precedence over scene values where they are not null. The atmospheric maps can be smoothed before correction.

The module can estimate selected atmospheric quantities from suitable input bands. It can also apply adjacency, terrain illumination, and surface anisotropy corrections. Optional outputs include reflectance uncertainty, a quality mask, and the directional area scattering factor (DASF).

## OPTIONS

The *aod* and *h2o* options define the lookup table axes. The default H2O grid is `0.5,1.0,1.5,2.0,3.5,5.0` g/cm2. The scene fallback *h2o_val* defaults to 2.0 g/cm2. The wavelength axis is defined by *wl_min*, *wl_max*, and *wl_step* in nanometres. The axes should cover input wavelengths and expected atmospheric values.

The atmosphere can be represented by a standard profile selected with *atmosphere*. The aerosol model is selected with *aerosol*. `aerosol=desert` selects the complete background desert model (BDM), including its optical properties and phase matrices. When `aerosol=custom` is used, *mie_r*, *mie_sigma*, *mie_mr*, and *mie_mi* define a log-normal spherical Mie aerosol.

The *altitude* option is sensor altitude in kilometres. Values less than or equal to zero select ground mode. Values greater than zero and less than 100 select aircraft mode and use partial Rayleigh, aerosol, and gas columns between target and sensor. Values greater than or equal to 100 select satellite mode and use the full atmospheric column. The default is 1000 km.

Flag *-P* enables vector radiative transfer. The built-in aerosol choices `none`, `continental`, `maritime`, `urban`, and `desert` use the complete available polarization phase-matrix data. Combining *-P* with `aerosol=custom` is rejected because custom Mie polarization is unsupported. The vector solver propagates Stokes I, Q, and U internally so polarization feeds back into Stokes I. The module uses the resulting Stokes-I path reflectance but does not output Q or U.

Flags *-a*, *-w*, and *-z* estimate AOD, water vapour, and ozone from the input map. Flag *-p* estimates surface pressure from the oxygen A band. Flag *-e* performs a joint AOD and water vapour retrieval. These operations require wavelength metadata and suitable input bands. The *dem* option instead uses mean terrain elevation to set surface pressure for lookup table computation. Image-based retrievals remain dependent on scene content, metadata, model choices, and configured lookup table ranges; they are not a general standalone replacement for ancillary atmospheric information.

The *slope* and *aspect* raster maps enable terrain illumination correction and must be supplied together. The *sun_azimuth* option or supported scene metadata supplies solar azimuth. Per-pixel view geometry can be given with *view_zenith* for terrain path-length correction and with *view_zenith* and *view_azimuth* for BRDF normalization.

The *brdf_fiso*, *brdf_fvol*, and *brdf_fgeo* raster maps enable nadir BRDF adjusted reflectance normalization and must all be supplied. The *mcd43_fiso*, *mcd43_fvol*, and *mcd43_fgeo* options provide spectral MCD43 kernel weights and must also be supplied together. All MCD43 raster and comma-separated inputs must already have the product scale factor applied. The module does not apply a 0.001 scale factor.

Flag *-u* computes reflectance uncertainty, written when *uncertainty* is specified. Flag *-m* computes the bitmask written with *quality*. The quality mask is an output product only and is not applied to mask or null the corrected reflectance cube. Flag *-D* computes DASF and writes it with *dasf*. Flag *-r* applies surface prior regularisation and requires the complete reflectance cube to be held in memory.

The `quality` output is a 2-D integer raster whose **category values** describe the pre-correction scene classes. Each pixel's value may combine several classes (1 = cloud, 2 = shadow, 4 = water, 8 = snow/ice, summed). The mask is diagnostic only and is not applied to null or clip the reflectance cube. The module currently writes the map without a category table; assign labels with `r.category` if desired.

| Category | Meaning                     |
|----------|-----------------------------|
| 0        | No class detected (clear)   |
| 1        | Cloud                       |
| 2        | Shadow                      |
| 3        | Cloud + Shadow              |
| 4        | Water                       |
| 5        | Cloud + Water               |
| 6        | Shadow + Water              |
| 7        | Cloud + Shadow + Water      |
| 8        | Snow / ice                  |
| 9        | Cloud + Snow / ice          |
| 10       | Shadow + Snow / ice         |
| 11       | Cloud + Shadow + Snow / ice |
| 12       | Water + Snow / ice          |
| 13       | Cloud + Water + Snow / ice  |
| 14       | Shadow + Water + Snow / ice |
| 15       | All classes                 |

## RADIATIVE TRANSFER

The lookup table stores four effective inversion coefficients at every grid point: gas-weighted atmospheric path reflectance `R_atm`, total downward transmittance `T_down`, gas-weighted total upward transmittance `T_up`, and atmospheric spherical albedo `s_alb`.

`R_atm` is not gas-free path reflectance. Its aerosol and multiple-scattering part and its Rayleigh part are weighted by their applicable gas transmittances. Similarly, the stored upward coefficient is `T_up_sca * T_gas,total / T_gas,down`, while the stored downward coefficient is `T_down_sca * T_gas,down`. Their product therefore includes total gas absorption over the complete Sun-surface-sensor path.

For a Lambertian surface, the inversion is

<div class="code">

    rho_toa = pi * L * d2 / (E0 * cos(sza))
    y = (rho_toa - R_atm) / (T_down * T_up)
    rho_boa = y / (1 + s_alb * y)

</div>

where `L` is radiance per micrometre, `d2` is squared Earth-Sun distance, and `E0` is solar spectral irradiance. The spherical-albedo denominator uses `y`, not the unknown `rho_boa` on its right-hand side.

Automatic libRadtran/reptran spectral response function correction is disabled and unsupported. Its gas parameterization cannot be multiplied into the current 6SV effective coefficients consistently. Support remains pending a mathematically consistent integration into `R_atm`, `T_down`, and `T_up`.

## NOTES

Radiometric metadata may declare spectral radiance per nanometre or per micrometre. Per-nanometre values are multiplied by 1000; per-micrometre values are unchanged, giving internal W m-2 sr-1 um-1. Missing radiometric units produce a warning and are assumed to be per micrometre. Reflectance input and other unsupported radiometric units are rejected.

Band centre and FWHM metadata may use `nm`, `um`, or `cm-1`. Nanometres are divided by 1000 and micrometres are unchanged. Wavenumber centres are converted as `wavelength_um = 10000 / wavenumber_cm-1`; wavenumber FWHM is converted as `fwhm_um = 10000 * fwhm_cm-1 / wavenumber_cm-1^2`. Missing wavelength units default to nm. Unsupported unit strings are rejected. The module reads resolved metadata exclusively through *i.hyper.metadata*; input maps must provide valid hyperspectral metadata.

Output and uncertainty metadata are derived from the input in one atomic *i.hyper.metadata* operation. Each output receives a new dataset identifier, one source-to-output history entry, and its local radiometry and atmospheric correction settings. Failure to create valid output metadata aborts the module.

The module reads the following resolved input metadata. Product availability refers to metadata written by *i.hyper.import*; "when present" means that the field is conditional in the source product.

| Use or option        | Resolved metadata key                             | Units or values                                                   | EnMAP        | PRISMA       | Tanager               | Module fallback                   |
|----------------------|---------------------------------------------------|-------------------------------------------------------------------|--------------|--------------|-----------------------|-----------------------------------|
| Band centres         | `bands.wavelength`                                | `nm`, `um` (µm), or `cm-1`                                        | Yes          | Yes          | Yes                   | LUT wavelength grid, with warning |
| Band FWHM            | `bands.fwhm`                                      | Same unit as band centres                                         | Yes          | Yes          | Yes                   | 0 (unavailable)                   |
| Wavelength units     | `wavelength_units`                                | `nm`, `um`, or `cm-1`                                             | Yes          | Yes          | Yes                   | `nm`                              |
| Radiometric quantity | `radiometric_quantity`                            | Radiance or reflectance                                           | Yes          | Yes          | Yes                   | Unset                             |
| Radiometric units    | `radiometric_units`                               | W m-2 sr-1 nm-1 or W m-2 sr-1 µm-1                                | Yes          | Yes          | Yes                   | W m-2 sr-1 µm-1, with warning     |
| *sza*                | `extended_metadata.geometry.sun_zenith_deg`       | Degrees                                                           | Yes          | Yes          | Yes                   | Required                          |
| *vza*                | `extended_metadata.geometry.view_zenith_deg`      | Degrees                                                           | Yes          | Yes          | Yes                   | 0                                 |
| *raa*                | `extended_metadata.geometry.relative_azimuth_deg` | Degrees                                                           | Yes          | Yes          | Yes                   | 0                                 |
| *sun_azimuth*        | `extended_metadata.geometry.sun_azimuth_deg`      | Degrees clockwise from north                                      | Yes          | Yes          | Yes                   | 180                               |
| *altitude*           | `extended_metadata.geometry.sensor_altitude_m`    | Metadata in m; option in km                                       | When present | No           | No                    | 1000 km                           |
| *doy*                | `extended_metadata.acquisition.day_of_year`       | Day index, 1-366                                                  | Yes          | Yes          | Yes                   | 180                               |
| *aod_val*            | `extended_metadata.atmosphere.aod_550`            | Unitless, at 550 nm                                               | When present | No           | Map mean when present | 0.1                               |
| *h2o_val*            | `extended_metadata.atmosphere.h2o_g_cm2`          | g/cm2                                                             | When present | No           | Map mean when present | 2.0 g/cm2                         |
| *ozone*              | `extended_metadata.atmosphere.ozone_du`           | Dobson units (DU)                                                 | When present | No           | No                    | 300 DU                            |
| *atmosphere*         | `extended_metadata.atmosphere.atmosphere_model`   | `us62`, `midsum`, `midwin`, `tropical`, `subsum`, or `subwin`     | No           | When present | No                    | `us62`                            |
| *aerosol*            | `extended_metadata.atmosphere.aerosol_model`      | `none`, `continental`, `maritime`, `urban`, `desert`, or `custom` | No           | No           | No                    | `continental`                     |

For metadata-backed options, values are resolved in this order: command line option, input map metadata, module fallback. Lookup table axes, flags, files, and ancillary raster maps are not read from metadata.

The day-of-year range is 1 through 366, with a default of 180. It is used for Earth-Sun distance. The solar and view angles must describe the input acquisition geometry.

Values outside an AOD or water vapour lookup table axis are limited to its nearest boundary. A finer table increases computation and memory use. The default binary table, with 6 AOD points, 6 H2O points, and 211 wavelengths, is 122448 bytes (about 120 KiB). The format size is `20 + 4*(n_aod+n_h2o+n_wl) + 16*n_aod*n_h2o*n_wl` bytes.

The 2D ancillary raster maps are read in the current computational region. Set the region to the horizontal extent and resolution of the input 3D raster before running the module. Null radiance cells remain null. Bands with round-trip transmittance below 0.10 are also written as null.

Final output reflectance is clipped to the interval from -0.01 to 1.5, retaining the module's established range after all optional processing.

The source-vendored *libsixsv* tree is compiled directly into the GRASS module by both supported build descriptions. A separately installed *libsixsv* shared library is not required. Building requires GRASS development libraries, a C11 compiler, the math library, and OpenMP support. libRadtran is not a supported module dependency while automatic SRF correction is disabled.

Surface prior regularisation, uncertainty calculation, DASF retrieval, and some image-based retrievals need arrays for the complete scene. Memory use therefore increases with the number of cells and bands.

## EXAMPLES

Compute and write a lookup table without correcting a 3D raster:

<div class="code">

    i.hyper.atcorr lut=scene.lut \
        sza=35 vza=4 raa=95 \
        atmosphere=midsum aerosol=continental \
        aod=0.0,0.1,0.2,0.5 h2o=0.5,1.0,1.5,2.0,3.5,5.0 \
        wl_min=400 wl_max=2500 wl_step=10

</div>

Compute a table in memory, optionally save it, and correct a radiance cube using scene AOD and water vapour:

<div class="code">

    i.hyper.atcorr input=scene_radiance output=scene_reflectance \
        lut=scene_correction.lut sza=35 vza=4 raa=95 doy=180 \
        atmosphere=midsum aerosol=continental \
        aod_val=0.15 h2o_val=2.0

</div>

Use the BDM desert aerosol for a Saharan scene:

<div class="code">

    i.hyper.atcorr input=sahara_radiance output=sahara_reflectance \
        sza=28 vza=3 raa=110 doy=120 \
        atmosphere=tropical aerosol=desert \
        aod_val=0.35 h2o_val=1.0

</div>

Use atmospheric raster maps instead of scene values:

<div class="code">

    i.hyper.atcorr input=scene_radiance output=scene_reflectance \
        sza=35 vza=4 raa=95 doy=180 \
        atmosphere=midsum aerosol=continental \
        aod_map=aod_550 h2o_map=water_vapour smooth=2

</div>

## SEE ALSO

*[i.atcorr](https://grass.osgeo.org/grass-stable/manuals/i.atcorr.html), [i.hyper.metadata](i.hyper.metadata.html), [i.atcorr2](https://github.com/YannChemin/i.atcorr2), [i.hyper.atcorr reference implementation](https://github.com/YannChemin/i.hyper.atcorr)*

## REFERENCES

- Vermote, E.F., Tanre, D., Deuze, J.L., Herman, M. and Morcrette, J.J. (1997). Second simulation of the satellite signal in the solar spectrum, 6S: An overview. *IEEE Transactions on Geoscience and Remote Sensing*, 35(3), 675-686.
- Kotchenova, S.Y., Vermote, E.F., Matarrese, R. and Klemm, F.J. (2006). Validation of a vector version of the 6S radiative transfer code for atmospheric correction of satellite data. *Applied Optics*, 45(26), 6762-6774.
- Thompson, D.R. et al. (2018). Optimal estimation for imaging spectrometer atmospheric correction. *Remote Sensing of Environment*, 216, 355-373.

## AUTHORS

Yann Chemin, Seilio Douar EI  
Tomaz Zagar and Alen Mangafic, Geodetic Institute of Slovenia

<!-- source: i.hyper.atcorr.md -->

## DESCRIPTION

*i.hyper.atcorr* performs atmospheric correction of a hyperspectral 3D
raster map. The input is calibrated top of atmosphere spectral radiance. The
output is unitless bottom of atmosphere surface reflectance.

The module uses the 6SV2.1 radiative transfer model to compute a lookup table
over aerosol optical depth (AOD) at 550 nm, column water vapour, and
wavelength. It converts radiance to top of atmosphere reflectance using the
acquisition day, solar zenith angle, and solar irradiance spectrum, then
interpolates the lookup table to invert surface reflectance.

The *lut* option writes the table computed by the current invocation. It is
output-only and is never read as correction input. A lookup table can be
written without correcting a raster. Correction requires both *input* and
*output*; *lut* may additionally save the table used by that correction.

Atmospheric conditions can be supplied as scene values with *aod_val* and
*h2o_val*, or as raster maps with *aod_map* and *h2o_map*. Raster map values
take precedence over scene values where they are not null. The atmospheric
maps can be smoothed before correction.

The module can estimate selected atmospheric quantities from suitable input
bands. It can also apply adjacency, terrain illumination, and surface
anisotropy corrections. Optional outputs include reflectance uncertainty, a
quality mask, and the directional area scattering factor (DASF).

## OPTIONS

The *aod* and *h2o* options define the lookup table axes. The default H2O grid
is `0.5,1.0,1.5,2.0,3.5,5.0` g/cm2. The scene fallback *h2o_val* defaults to
2.0 g/cm2. The wavelength axis is defined by *wl_min*, *wl_max*, and
*wl_step* in nanometres. The axes should cover input wavelengths and expected
atmospheric values.

The atmosphere can be represented by a standard profile selected with
*atmosphere*. The aerosol model is selected with *aerosol*.
`aerosol=desert` selects the complete background desert model (BDM), including
its optical properties and phase matrices. When `aerosol=custom` is used,
*mie_r*, *mie_sigma*, *mie_mr*, and *mie_mi* define a log-normal spherical
Mie aerosol.

The *altitude* option is sensor altitude in kilometres. Values less than or
equal to zero select ground mode. Values greater than zero and less than 100
select aircraft mode and use partial Rayleigh, aerosol, and gas columns
between target and sensor. Values greater than or equal to 100 select
satellite mode and use the full atmospheric column. The default is 1000 km.

Flag *-P* enables vector radiative transfer. The built-in aerosol choices
`none`, `continental`, `maritime`, `urban`, and `desert` use the complete
available polarization phase-matrix data. Combining *-P* with
`aerosol=custom` is rejected because custom Mie polarization is unsupported.
The vector solver propagates Stokes I, Q, and U internally so polarization
feeds back into Stokes I. The module uses the resulting Stokes-I path
reflectance but does not output Q or U.

Flags *-a*, *-w*, and *-z* estimate AOD, water vapour, and ozone from the
input map. Flag *-p* estimates surface pressure from the oxygen A band. Flag
*-e* performs a joint AOD and water vapour retrieval. These operations require
wavelength metadata and suitable input bands. The *dem* option instead uses
mean terrain elevation to set surface pressure for lookup table computation.
Image-based retrievals remain dependent on scene content, metadata, model
choices, and configured lookup table ranges; they are not a general
standalone replacement for ancillary atmospheric information.

The *slope* and *aspect* raster maps enable terrain illumination correction
and must be supplied together. The *sun_azimuth* option or supported scene
metadata supplies solar azimuth. Per-pixel view geometry can be given with
*view_zenith* for terrain path-length correction and with *view_zenith* and
*view_azimuth* for BRDF normalization.

The *brdf_fiso*, *brdf_fvol*, and *brdf_fgeo* raster maps enable nadir BRDF
adjusted reflectance normalization and must all be supplied. The
*mcd43_fiso*, *mcd43_fvol*, and *mcd43_fgeo* options provide spectral MCD43
kernel weights and must also be supplied together. All MCD43 raster and
comma-separated inputs must already have the product scale factor applied.
The module does not apply a 0.001 scale factor.

Flag *-u* computes reflectance uncertainty, written when *uncertainty* is
specified. Flag *-m* computes the bitmask written with *quality*. The quality
mask is an output product only and is not applied to mask or null the
corrected reflectance cube. Flag *-D* computes DASF and writes it with *dasf*.
Flag *-r* applies surface prior regularisation and requires the complete
reflectance cube to be held in memory.

The `quality` output is a 2-D integer raster whose **category values** describe
the pre-correction scene classes. Each pixel's value may combine several
classes (1 = cloud, 2 = shadow, 4 = water, 8 = snow/ice, summed). The mask is
diagnostic only and is not applied to null or clip the reflectance cube. The
module currently writes the map without a category table; assign labels with
`r.category` if desired.

| Category | Meaning |
| --- | --- |
| 0 | No class detected (clear) |
| 1 | Cloud |
| 2 | Shadow |
| 3 | Cloud + Shadow |
| 4 | Water |
| 5 | Cloud + Water |
| 6 | Shadow + Water |
| 7 | Cloud + Shadow + Water |
| 8 | Snow / ice |
| 9 | Cloud + Snow / ice |
| 10 | Shadow + Snow / ice |
| 11 | Cloud + Shadow + Snow / ice |
| 12 | Water + Snow / ice |
| 13 | Cloud + Water + Snow / ice |
| 14 | Shadow + Water + Snow / ice |
| 15 | All classes |

## RADIATIVE TRANSFER

The lookup table stores four effective inversion coefficients at every grid
point: gas-weighted atmospheric path reflectance `R_atm`, total downward
transmittance `T_down`, gas-weighted total upward transmittance `T_up`, and
atmospheric spherical albedo `s_alb`.

`R_atm` is not gas-free path reflectance. Its aerosol and multiple-scattering
part and its Rayleigh part are weighted by their applicable gas
transmittances. Similarly, the stored upward coefficient is
`T_up_sca * T_gas,total / T_gas,down`, while the stored downward coefficient
is `T_down_sca * T_gas,down`. Their product therefore includes total gas
absorption over the complete Sun-surface-sensor path.

For a Lambertian surface, the inversion is

```text
rho_toa = pi * L * d2 / (E0 * cos(sza))
y = (rho_toa - R_atm) / (T_down * T_up)
rho_boa = y / (1 + s_alb * y)
```

where `L` is radiance per micrometre, `d2` is squared Earth-Sun distance, and
`E0` is solar spectral irradiance. The spherical-albedo denominator uses `y`,
not the unknown `rho_boa` on its right-hand side.

Automatic libRadtran/reptran spectral response function correction is
disabled and unsupported. Its gas parameterization cannot be multiplied into
the current 6SV effective coefficients consistently. Support remains pending
a mathematically consistent integration into `R_atm`, `T_down`, and `T_up`.

## NOTES

Radiometric metadata may declare spectral radiance per nanometre or per
micrometre. Per-nanometre values are multiplied by 1000; per-micrometre values
are unchanged, giving internal W m-2 sr-1 um-1. Missing radiometric units
produce a warning and are assumed to be per micrometre. Reflectance input and
other unsupported radiometric units are rejected.

Band centre and FWHM metadata may use `nm`, `um`, or `cm-1`. Nanometres are
divided by 1000 and micrometres are unchanged. Wavenumber centres are
converted as `wavelength_um = 10000 / wavenumber_cm-1`; wavenumber FWHM is
converted as `fwhm_um = 10000 * fwhm_cm-1 / wavenumber_cm-1^2`. Missing
wavelength units default to nm. Unsupported unit strings are rejected. The
module reads resolved metadata exclusively through `i.hyper.metadata`; input
maps must provide valid hyperspectral metadata.

Output and uncertainty metadata are derived from the input in one atomic
`i.hyper.metadata` operation. Each output receives a new dataset identifier,
one source-to-output history entry, and its local radiometry and atmospheric
correction settings. Failure to create valid output metadata aborts the module.

The module reads the following resolved input metadata. Product availability
refers to metadata written by *i.hyper.import*; "when present" means that the
field is conditional in the source product.

| Use or option | Resolved metadata key | Units or values | EnMAP | PRISMA | Tanager | Module fallback |
| --- | --- | --- | --- | --- | --- | --- |
| Band centres | `bands.wavelength` | `nm`, `um` (µm), or `cm-1` | Yes | Yes | Yes | LUT wavelength grid, with warning |
| Band FWHM | `bands.fwhm` | Same unit as band centres | Yes | Yes | Yes | 0 (unavailable) |
| Wavelength units | `wavelength_units` | `nm`, `um`, or `cm-1` | Yes | Yes | Yes | `nm` |
| Radiometric quantity | `radiometric_quantity` | Radiance or reflectance | Yes | Yes | Yes | Unset |
| Radiometric units | `radiometric_units` | W m-2 sr-1 nm-1 or W m-2 sr-1 µm-1 | Yes | Yes | Yes | W m-2 sr-1 µm-1, with warning |
| *sza* | `extended_metadata.geometry.sun_zenith_deg` | Degrees | Yes | Yes | Yes | Required |
| *vza* | `extended_metadata.geometry.view_zenith_deg` | Degrees | Yes | Yes | Yes | 0 |
| *raa* | `extended_metadata.geometry.relative_azimuth_deg` | Degrees | Yes | Yes | Yes | 0 |
| *sun_azimuth* | `extended_metadata.geometry.sun_azimuth_deg` | Degrees clockwise from north | Yes | Yes | Yes | 180 |
| *altitude* | `extended_metadata.geometry.sensor_altitude_m` | Metadata in m; option in km | When present | No | No | 1000 km |
| *doy* | `extended_metadata.acquisition.day_of_year` | Day index, 1-366 | Yes | Yes | Yes | 180 |
| *aod_val* | `extended_metadata.atmosphere.aod_550` | Unitless, at 550 nm | When present | No | Map mean when present | 0.1 |
| *h2o_val* | `extended_metadata.atmosphere.h2o_g_cm2` | g/cm2 | When present | No | Map mean when present | 2.0 g/cm2 |
| *ozone* | `extended_metadata.atmosphere.ozone_du` | Dobson units (DU) | When present | No | No | 300 DU |
| *atmosphere* | `extended_metadata.atmosphere.atmosphere_model` | `us62`, `midsum`, `midwin`, `tropical`, `subsum`, or `subwin` | No | When present | No | `us62` |
| *aerosol* | `extended_metadata.atmosphere.aerosol_model` | `none`, `continental`, `maritime`, `urban`, `desert`, or `custom` | No | No | No | `continental` |

For metadata-backed options, values are resolved in this order: command line
option, input map metadata, module fallback. Lookup table axes, flags, files,
and ancillary raster maps are not read from metadata.

The day-of-year range is 1 through 366, with a default of 180.
It is used for Earth-Sun distance. The solar and view angles must describe the
input acquisition geometry.

Values outside an AOD or water vapour lookup table axis are limited to its
nearest boundary. A finer table increases computation and memory use. The
default binary table, with 6 AOD points, 6 H2O points, and 211 wavelengths,
is 122448 bytes (about 120 KiB). The format size is
`20 + 4*(n_aod+n_h2o+n_wl) + 16*n_aod*n_h2o*n_wl` bytes.

The 2D ancillary raster maps are read in the current computational region.
Set the region to the horizontal extent and resolution of the input 3D raster
before running the module. Null radiance cells remain null. Bands with
round-trip transmittance below 0.10 are also written as null.

Final output reflectance is clipped to the interval from
-0.01 to 1.5, retaining the module's established range after all optional
processing.

The source-vendored *libsixsv* tree is compiled directly into the GRASS
module by both supported build descriptions. A separately installed
*libsixsv* shared library is not required. Building requires GRASS development
libraries, a C11 compiler, the math library, and OpenMP support. libRadtran is
not a supported module dependency while automatic SRF correction is disabled.

Surface prior regularisation, uncertainty calculation, DASF retrieval, and
some image-based retrievals need arrays for the complete scene. Memory use
therefore increases with the number of cells and bands.

## EXAMPLES

Compute and write a lookup table without correcting a 3D raster:

```sh
i.hyper.atcorr lut=scene.lut \
    sza=35 vza=4 raa=95 \
    atmosphere=midsum aerosol=continental \
    aod=0.0,0.1,0.2,0.5 h2o=0.5,1.0,1.5,2.0,3.5,5.0 \
    wl_min=400 wl_max=2500 wl_step=10
```

Compute a table in memory, optionally save it, and correct a radiance cube
using scene AOD and water vapour:

```sh
i.hyper.atcorr input=scene_radiance output=scene_reflectance \
    lut=scene_correction.lut sza=35 vza=4 raa=95 doy=180 \
    atmosphere=midsum aerosol=continental \
    aod_val=0.15 h2o_val=2.0
```

Use the BDM desert aerosol for a Saharan scene:

```sh
i.hyper.atcorr input=sahara_radiance output=sahara_reflectance \
    sza=28 vza=3 raa=110 doy=120 \
    atmosphere=tropical aerosol=desert \
    aod_val=0.35 h2o_val=1.0
```

Use atmospheric raster maps instead of scene values:

```sh
i.hyper.atcorr input=scene_radiance output=scene_reflectance \
    sza=35 vza=4 raa=95 doy=180 \
    atmosphere=midsum aerosol=continental \
    aod_map=aod_550 h2o_map=water_vapour smooth=2
```

## SEE ALSO

*[i.atcorr](https://grass.osgeo.org/grass-stable/manuals/i.atcorr.html),
[i.hyper.metadata](i.hyper.metadata.md),
[i.atcorr2](https://github.com/YannChemin/i.atcorr2),
[i.hyper.atcorr reference implementation](https://github.com/YannChemin/i.hyper.atcorr)*

## REFERENCES

- Vermote, E.F., Tanre, D., Deuze, J.L., Herman, M. and Morcrette, J.J.
  (1997). Second simulation of the satellite signal in the solar spectrum,
  6S: An overview. *IEEE Transactions on Geoscience and Remote Sensing*,
  35(3), 675-686.
- Kotchenova, S.Y., Vermote, E.F., Matarrese, R. and Klemm, F.J. (2006).
  Validation of a vector version of the 6S radiative transfer code for
  atmospheric correction of satellite data. *Applied Optics*, 45(26),
  6762-6774.
- Thompson, D.R. et al. (2018). Optimal estimation for imaging spectrometer
  atmospheric correction. *Remote Sensing of Environment*, 216, 355-373.

## AUTHORS

Yann Chemin, Seilio Douar EI; Tomaž Žagar and Alen Mangafić, Geodetic Institute
of Slovenia

