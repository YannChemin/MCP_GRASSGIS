# plume_wind

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/i.hyper.methane`
> **Language**: make, python. Entry point: `plume_wind.py`.
> **Status**: local source; not necessarily published online.

Image-derived plume direction and IME-based flux estimate (ERA5 wind speed via t.in.era5) for an i.hyper.methane hotspot

## Interface (from parser directives / C definitions)

Flags:

- `-i` Image direction only -- skip ERA5 entirely (no date/hour needed, no wind comparison, no flux). Use when you only want the direction resolved from the plume's own spatial pattern, not an emission-rate estimate

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| alpha_map |  | yes |  |  | i.hyper.methane matched-filter output raster |
| source |  | yes |  |  | Easting,northing of the candidate source/hotspot, in the current project's CRS |
| date | string | no |  |  | Acquisition date, YYYY-MM-DD, for the ERA5 wind lookup. Required unless -i is given |
| hour | string | no |  |  | Acquisition hour, HH:MM:SS (UTC), to fetch hourly ERA5-Land wind and sample the specific overpass hour instead of the daily mean -- the daily mean can substantially smooth short-lived wind conditions relevant to a specific plume observation |
| radius | double | no |  | 500 | Radius (map units) around source to consider for plume-orientation and flux estimation |
| percentile | double | no |  | 90 | Percentile threshold (of alpha_map values within radius) above which pixels count as plume for orientation/flux |
| consistency_tolerance | double | no |  | 45 | Maximum angle (degrees) between plume orientation and wind direction to call them consistent |
| alpha_to_ppm_m | double | no |  |  | Conversion factor from alpha_map units to ppm-m CH4 enhancement. Required for an absolute flux (kg/h) estimate -- with i.hyper.methane's default synthetic-Gaussian target this factor is not known, so omitting it reports a relative flux proxy only |
| output_prefix | string | no |  | plume_wind | STRDS name prefix for the ERA5 wind data (passed to t.in.era5) |
| era5_cache_dir | string | no |  |  | Cache directory for t.in.era5 downloads (default: a run-scoped temporary directory, re-downloaded every run) |

## Source map

- `ch4_unit_spectrum.py`: `_load_methane_module@186`, `soft_nearest_band@197`, `extract_band_flat@206`, `to_c_float@221`, `load_libsixsv@228`, `retrieve_atmosphere@250`, `albedo_from_landsat@330`, `albedo_from_sentinel2@345`, `resolve_albedo@377`, `build_uvspec_input@394`, `run_uvspec@435`, `main@452`
- `i.hyper.methane.py`: `extract_z_slice@104`, `parse_wavelength_from_metadata@124`, `convert_wavelength_to_nm@140`, `_load_hyper_json_bands@152`, `get_all_band_wavelengths@177`, `nearest_band@205`, `select_window_bands@220`, `build_absorption_template@224`, `main@266`
- `plume_artifact_check.py`: `classify_water_sentinel2@88`, `hotspot_water_overlap@106`, `main@150`
- `plume_wind.py`: `fetch_wind@129`, `_last_value@145`, `sample_wind_at_point@155`, `plume_pixels_near_source@184`, `plume_orientation_deg@218`, `plume_direction_deg@231`, `wind_consistency@284`, `direction_agreement@297`, `ppm_m_to_kg_m2@309`, `estimate_flux@324`, `main@347`
- `testsuite/test_ch4_unit_spectrum.py`: `grass_session@46`, `run_generator@57`, `run_methane@64`, `write_swir_cube@71`, `test_generates_physically_sensible_ch4_spectrum@90`, `test_aod_anchored_to_real_vnir_band@118`, `test_fails_loudly_without_albedo@153`, `test_generated_spectrum_feeds_i_hyper_methane@170`
- `testsuite/test_i_hyper_methane.py`: `grass_session@28`, `run_module@39`, `write_hyper_json@46`, `test_matched_filter_flags_synthetic_plume@55`, `test_fails_loudly_without_wavelength_metadata@95`, `test_fails_loudly_when_no_band_within_tolerance@107`, `test_fails_loudly_with_too_few_window_bands@127`
- `testsuite/test_plume_artifact_check.py`: `grass_session@21`, `run_check@31`, `setup_rasters@38`, `test_flags_hotspot_matching_pond_boundary@57`, `test_does_not_flag_hotspot_exceeding_pond_boundary@71`, `test_fails_loudly_with_both_nir_and_swir@85`
- `testsuite/test_plume_wind.py`: `grass_session@30`, `mod@41`, `test_orientation_detects_east_west_elongation@48`, `test_orientation_detects_north_south_elongation@57`, `test_direction_resolves_sign_toward_ne@66`, `test_direction_resolves_sign_toward_sw@83`, `test_direction_none_for_symmetric_hotspot@99`, `test_direction_agreement_matches_and_mismatches@112`, `test_wind_consistency_aligned_and_perpendicular@122`, `test_flux_none_without_calibration@134`, `test_flux_positive_with_calibration@139`, `test_ppm_m_to_kg_m2_positive_and_scales_linearly@146`, `test_image_only_flag_skips_era5_and_reports_direction@153`, `test_fails_loudly_without_date_or_image_only_flag@192`

