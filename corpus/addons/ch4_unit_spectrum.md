# ch4_unit_spectrum

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/i.hyper.methane`
> **Language**: make, python. Entry point: `ch4_unit_spectrum.py`.
> **Status**: local source; not necessarily published online.

Generate a physically-based CH4 unit absorption spectrum for i.hyper.methane via libRadtran uvspec

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input |  | yes |  |  | Input hyperspectral 3D raster map (from i.hyper.import); ideally covers VIS-SWIR for atmosphere-band retrieval |
| output |  | yes |  |  | Output two-column text file (wavelength_nm, absorption), usable as i.hyper.methane's absorption_spectrum |
| left_shoulder | double | no |  | 2120 | Lower bound (nanometers) of the output wavelength grid, matching i.hyper.methane's matched-filter window |
| right_shoulder | double | no |  | 2400 | Upper bound (nanometers) of the output wavelength grid, matching i.hyper.methane's matched-filter window |
| tolerance | double | no |  | 15 | Maximum allowed distance (nanometers) for matching requested wavelengths (CH4 window or ancillary atmosphere bands) to available bands |
| sza | double | yes |  |  | Solar zenith angle (degrees, 0-89) |
| doy | integer | no |  | 180 | Day of year, for Earth-Sun distance (1-365) |
| zout | string | no |  | toa | uvspec output altitude: 'toa' (default, TOA-equivalent, omits the zout line -- an explicit zout produced all-zero radiance in local testing) or a numeric altitude in km for an airborne platform (e.g. 4 for AVIRIS-NG-like; not yet verified to produce valid output) |
| elevation |  | no |  |  | 2D elevation raster [m], for ISA surface-pressure estimation (scene mean); falls back to 1013.25 hPa if not given |
| albedo | double | no |  |  | Scalar surface albedo (0-1). Overrides albedo_sensor/albedo_bands if given |
| albedo_sensor | string | no |  |  | Sensor that albedo_bands were imported from (via r.in.landsat or r.in.sentinel) |
| albedo_bands |  | no |  |  | Raster band maps for albedo estimation. Landsat: i.albedo's expected band order/count for the chosen sensor. Sentinel-2: exactly 6 reflectance bands [0,1] in B2,B3,B4,B8,B11,B12 order (Bonafoni & Sekertekin 2020 narrow-to-broadband coefficients) |
| ch4_baseline_ppm | double | no |  | 1.9 | Baseline atmospheric CH4 mixing ratio (ppm) for the reference uvspec run |
| ch4_enhancement_ppm | double | no |  | 0.5 | CH4 mixing-ratio perturbation (ppm) used for the finite-difference unit absorption spectrum |
| uvspec_bin | string | no |  | uvspec | Path to the uvspec binary (libRadtran) |
| libradtran_data | string | no |  |  | libRadtran data/ directory. Auto-detected as <dir of uvspec_bin>/../data if not given |
| solar_source | string | no |  | kurudz_1.0nm.dat | Solar source spectrum file (in libradtran_data/solar_flux/) covering the requested SWIR window; the libRadtran default (atlas_plus_modtran) only covers 200-800 nm and will fail here |
| libsixsv | string | no |  |  | Path to libsixsv.so, for atmosphere-composition retrieval. Auto-detected next to this script's i.hyper.atcorr sibling if not given |

## Source map

- `ch4_unit_spectrum.py`: `_load_methane_module@186`, `soft_nearest_band@197`, `extract_band_flat@206`, `to_c_float@221`, `load_libsixsv@228`, `retrieve_atmosphere@250`, `albedo_from_landsat@330`, `albedo_from_sentinel2@345`, `resolve_albedo@377`, `build_uvspec_input@394`, `run_uvspec@435`, `main@452`
- `i.hyper.methane.py`: `extract_z_slice@104`, `parse_wavelength_from_metadata@124`, `convert_wavelength_to_nm@140`, `_load_hyper_json_bands@152`, `get_all_band_wavelengths@177`, `nearest_band@205`, `select_window_bands@220`, `build_absorption_template@224`, `main@266`
- `plume_artifact_check.py`: `classify_water_sentinel2@88`, `hotspot_water_overlap@106`, `main@150`
- `plume_wind.py`: `fetch_wind@129`, `_last_value@145`, `sample_wind_at_point@155`, `plume_pixels_near_source@184`, `plume_orientation_deg@218`, `plume_direction_deg@231`, `wind_consistency@284`, `direction_agreement@297`, `ppm_m_to_kg_m2@309`, `estimate_flux@324`, `main@347`
- `testsuite/test_ch4_unit_spectrum.py`: `grass_session@46`, `run_generator@57`, `run_methane@64`, `write_swir_cube@71`, `test_generates_physically_sensible_ch4_spectrum@90`, `test_aod_anchored_to_real_vnir_band@118`, `test_fails_loudly_without_albedo@153`, `test_generated_spectrum_feeds_i_hyper_methane@170`
- `testsuite/test_i_hyper_methane.py`: `grass_session@28`, `run_module@39`, `write_hyper_json@46`, `test_matched_filter_flags_synthetic_plume@55`, `test_fails_loudly_without_wavelength_metadata@95`, `test_fails_loudly_when_no_band_within_tolerance@107`, `test_fails_loudly_with_too_few_window_bands@127`
- `testsuite/test_plume_artifact_check.py`: `grass_session@21`, `run_check@31`, `setup_rasters@38`, `test_flags_hotspot_matching_pond_boundary@57`, `test_does_not_flag_hotspot_exceeding_pond_boundary@71`, `test_fails_loudly_with_both_nir_and_swir@85`
- `testsuite/test_plume_wind.py`: `grass_session@30`, `mod@41`, `test_orientation_detects_east_west_elongation@48`, `test_orientation_detects_north_south_elongation@57`, `test_direction_resolves_sign_toward_ne@66`, `test_direction_resolves_sign_toward_sw@83`, `test_direction_none_for_symmetric_hotspot@99`, `test_direction_agreement_matches_and_mismatches@112`, `test_wind_consistency_aligned_and_perpendicular@122`, `test_flux_none_without_calibration@134`, `test_flux_positive_with_calibration@139`, `test_ppm_m_to_kg_m2_positive_and_scales_linearly@146`, `test_image_only_flag_skips_era5_and_reports_direction@153`, `test_fails_loudly_without_date_or_image_only_flag@192`

