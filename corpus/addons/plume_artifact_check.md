# plume_artifact_check

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/i.hyper.methane`
> **Language**: make, python. Entry point: `plume_artifact_check.py`.
> **Status**: local source; not necessarily published online.

Flag i.hyper.methane hotspots that spatially coincide with POME ponds (Sentinel-2 water classification), a signature of retrieval artifact rather than genuine emission

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| alpha_map |  | yes |  |  | i.hyper.methane matched-filter output raster |
| sentinel2_green |  | yes |  |  | Sentinel-2 B3 (green) surface reflectance [0,1], resampled/aligned to alpha_map's region |
| sentinel2_nir |  | no |  |  | Sentinel-2 B8 (NIR) surface reflectance [0,1] -- for standard NDWI (McFeeters 1996). Give either this or sentinel2_swir, not both |
| sentinel2_swir |  | no |  |  | Sentinel-2 B11 (SWIR1) surface reflectance [0,1] -- for MNDWI (Xu 2006), more robust than NDWI for turbid/organic-laden POME ponds. Give either this or sentinel2_nir, not both |
| water_threshold | double | no |  | 0.0 | NDWI/MNDWI threshold above which a pixel is classified as water/pond |
| percentile | double | no |  | 90 | Percentile of alpha_map defining the hotspot ("plume") pixel set to test against the water mask |
| artifact_fraction_threshold | double | no |  | 0.8 | If at least this fraction of hotspot pixels fall inside the water/pond mask, flag the hotspot as a likely retrieval artifact |
| water_mask_output |  | no |  |  | Optionally save the Sentinel-2-derived water/pond classification raster |

## Source map

- `ch4_unit_spectrum.py`: `_load_methane_module@186`, `soft_nearest_band@197`, `extract_band_flat@206`, `to_c_float@221`, `load_libsixsv@228`, `retrieve_atmosphere@250`, `albedo_from_landsat@330`, `albedo_from_sentinel2@345`, `resolve_albedo@377`, `build_uvspec_input@394`, `run_uvspec@435`, `main@452`
- `i.hyper.methane.py`: `extract_z_slice@104`, `parse_wavelength_from_metadata@124`, `convert_wavelength_to_nm@140`, `_load_hyper_json_bands@152`, `get_all_band_wavelengths@177`, `nearest_band@205`, `select_window_bands@220`, `build_absorption_template@224`, `main@266`
- `plume_artifact_check.py`: `classify_water_sentinel2@88`, `hotspot_water_overlap@106`, `main@150`
- `plume_wind.py`: `fetch_wind@129`, `_last_value@145`, `sample_wind_at_point@155`, `plume_pixels_near_source@184`, `plume_orientation_deg@218`, `plume_direction_deg@231`, `wind_consistency@284`, `direction_agreement@297`, `ppm_m_to_kg_m2@309`, `estimate_flux@324`, `main@347`
- `testsuite/test_ch4_unit_spectrum.py`: `grass_session@46`, `run_generator@57`, `run_methane@64`, `write_swir_cube@71`, `test_generates_physically_sensible_ch4_spectrum@90`, `test_aod_anchored_to_real_vnir_band@118`, `test_fails_loudly_without_albedo@153`, `test_generated_spectrum_feeds_i_hyper_methane@170`
- `testsuite/test_i_hyper_methane.py`: `grass_session@28`, `run_module@39`, `write_hyper_json@46`, `test_matched_filter_flags_synthetic_plume@55`, `test_fails_loudly_without_wavelength_metadata@95`, `test_fails_loudly_when_no_band_within_tolerance@107`, `test_fails_loudly_with_too_few_window_bands@127`
- `testsuite/test_plume_artifact_check.py`: `grass_session@21`, `run_check@31`, `setup_rasters@38`, `test_flags_hotspot_matching_pond_boundary@57`, `test_does_not_flag_hotspot_exceeding_pond_boundary@71`, `test_fails_loudly_with_both_nir_and_swir@85`
- `testsuite/test_plume_wind.py`: `grass_session@30`, `mod@41`, `test_orientation_detects_east_west_elongation@48`, `test_orientation_detects_north_south_elongation@57`, `test_direction_resolves_sign_toward_ne@66`, `test_direction_resolves_sign_toward_sw@83`, `test_direction_none_for_symmetric_hotspot@99`, `test_direction_agreement_matches_and_mismatches@112`, `test_wind_consistency_aligned_and_perpendicular@122`, `test_flux_none_without_calibration@134`, `test_flux_positive_with_calibration@139`, `test_ppm_m_to_kg_m2_positive_and_scales_linearly@146`, `test_image_only_flag_skips_era5_and_reports_direction@153`, `test_fails_loudly_without_date_or_image_only_flag@192`

