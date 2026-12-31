# i.hyper.atcorr

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/imagery/i.hyper`
> **Language**: c, make, python. Entry point: `i.hyper.atcorr/main.c`.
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

- `i.hyper.atcorr/libsixsv/developer_tests/_support.py`: `_find_lib@32`, `omp_get_max_threads@65`, `omp_set_num_threads@73`, `omp_get_num_devices@81`, `_fptr@139`, `compute_lut@256`, `srf_compute_is_disabled@270`, `lut_slice@291`, `invert@322`, `solar_E0@335`, `earth_sun_dist2@351`, `chand@362`, `pressure_profile@412`, `fixed_us62_reference_after_init@427`, `gas_transmittance@445`, `gas_quantities@461`, `odrayl@509`, `csalbr@522`, `gauss@541`, `spatial_box_filter@561`, `spatial_gaussian_filter@588`
- `i.hyper.atcorr/libsixsv/developer_tests/generate_6sv21_extended_reference.py`: `snap_to_sixs_grid@17`, `values@34`, `verify_checkout@38`, `satellite_input@70`, `aircraft_input@95`, `enmap_rgb_input@118`, `run@151`, `main@190`
- `i.hyper.atcorr/libsixsv/developer_tests/generate_6sv21_reference.py`: `verify_checkout@22`, `sixs_input@54`, `values@75`, `run_case@79`, `main@116`
- `i.hyper.atcorr/libsixsv/developer_tests/test_6sv21_extended_parity.py`: `compute_case@17`, `test_polarized_aerosol_and_bdm_parity@58`, `test_aircraft_partial_column_parity@86`, `test_positive_surface_pressure_parity@111`, `test_water_continuum_parity@161`, `test_ground_observer_parity@180`
- `i.hyper.atcorr/libsixsv/developer_tests/test_6sv21_pipeline_parity.py`: `corrected_lut@17`, `test_satellite_continental_coefficients_match_6sv21@34`, `test_fortran_toa_reflectance_recovers_surface_reflectance@62`
- `i.hyper.atcorr/libsixsv/developer_tests/test_fortran_compat.py`: `_ensure_fortran_objects@73`, `_compile_driver@84`, `_run_driver@96`
- `i.hyper.atcorr/libsixsv/developer_tests/test_lut.py`: `_make_lut@50`
- `i.hyper.atcorr/libsixsv/src/aeroprof.c`: `sixs_aeroprof@31`
- `i.hyper.atcorr/libsixsv/src/aerosol.c`: `sixs_aerosol_init@44`
- `i.hyper.atcorr/libsixsv/src/atcorr.c`: `atcorr_version@19`
- `i.hyper.atcorr/libsixsv/src/atmosphere.c`: `sixs_init_atmosphere@212`
- `i.hyper.atcorr/libsixsv/src/brdf.c`: `clampf@32`, `brdf_rahman@39`, `brdf_roujean@65`, `brdf_hapke@94`, `brdf_ocean@124`, `brdf_minnaert@204`, `brdf_rossthick_std@362`, `brdf_lisparse_std@384`
- `i.hyper.atcorr/libsixsv/src/chand.c`: `sixs_chand@25`
- `i.hyper.atcorr/libsixsv/src/csalbr.c`: `fintexp1@15`, `fintexp3@34`, `sixs_csalbr@50`
- `i.hyper.atcorr/libsixsv/src/discom.c`: `set_aerosol_phase_matrix@45`
- `i.hyper.atcorr/libsixsv/src/gas_abs.c`: `get_gas_coef@28`, `profile_columns@336`, `sixs_gas_profile_columns@367`, `default_columns@372`, `column_scale@381`
- `i.hyper.atcorr/libsixsv/src/gauss.c`: `sixs_gauss@23`, `sixs_gauss_setup@70`
- `i.hyper.atcorr/libsixsv/src/lut.c`: `atcorr_compute_lut@73`, `find_bracket@297`
- `i.hyper.atcorr/libsixsv/src/oe_invert.c`: `_h2o_depth@65`
- `i.hyper.atcorr/libsixsv/src/possol.c`: `day_number@20`
- `i.hyper.atcorr/libsixsv/src/pressure.c`: `compute_columns@28`, `sixs_pressure_checked@75`, `sixs_pressure@194`, `sixs_pressure_columns@213`, `sixs_presplane@220`
- `i.hyper.atcorr/libsixsv/src/rayleigh.c`: `sixs_odrayl@27`
- `i.hyper.atcorr/libsixsv/src/retrieve.c`: `retrieve_pressure_isa@296`, `_float_cmp@467`, `retrieve_aod_maiac@488`, `leaf_albedo_nir@803`
- `i.hyper.atcorr/libsixsv/src/solar.c`: `sixs_E0@19`, `sixs_earth_sun_dist2@46`
- `i.hyper.atcorr/libsixsv/src/spatial.c`: `spatial_gaussian_filter@131`
- `i.hyper.atcorr/libsixsv/src/spectral_brdf.c`: `spectral_smooth_tikhonov@102`
- `i.hyper.atcorr/libsixsv/src/srf_conv.c`: `gas_spectrum_free@100`, `find_uvspec@119`, `find_data_path@162`, `interp1d_nm@262`, `atcorr_srf_free@678`
- `i.hyper.atcorr/libsixsv/src/surface_model.c`: `interp1@81`, `surface_model_alloc@107`, `surface_model_discrepancy@268`, `surface_model_free@290`
- `i.hyper.atcorr/libsixsv/src/terrain.c`: `skyview_factor@70`, `atcorr_terrain_T_up@129`
- `i.hyper.atcorr/libsixsv/src/trunca.c`: `sixs_trunca@29`
- `i.hyper.atcorr/libsixsv/src/uncertainty.c`: `cmp_float_asc@33`, `uncertainty_estimate_nedl@55`
- `i.hyper.atcorr/libsixsv/tools/extract_aerosol_polar_tables.py`: `numbers@15`, `parse_vector@22`, `parse_phase@40`, `format_vector@63`, `format_matrix@68`, `main@79`
- `i.hyper.atcorr/libsixsv/tools/extract_gas_tables.py`: `parse_acr@23`, `format_table@41`, `parse_data_array@57`, `format_vector@80`, `main@90`
- `i.hyper.atcorr/main.c`: `json_write_string@219`, `write_json_member@266`, `write_atcorr_metadata@275`, `remove_raster3d_output@384`, `wavelength_unit_name@397`, `wavelength_to_um@408`, `fwhm_to_um@421`, `kv_unescape@434`, `parse_csv_floats@613`, `write_u32@635`, `write_i32@640`, `write_f32a@650`, `radiance_um_factor@660`, `parse_band_wl@700`, `find_closest_band@857`, `main@1756`
- `i.hyper.composite/i.hyper.composite.py`: `_get_hyper_meta_class@74`, `_band_count@96`, `_band_wavelengths@104`, `_explode_cube@145`, `_nearest_index@158`, `_enhance_and_composite@163`, `main@195`
- `i.hyper.explore/i.hyper.explore.py`: `_get_hyper_meta_class@82`, `_pad_or_trim@109`, `_band_count@116`, `_dataset_metadata@124`, `_full_map_name@168`, `_command_options@175`, `_candidate_uncertainty_maps@191`, `_is_compatible_uncertainty@219`, `_find_uncertainty_map@243`, `_expand_values_with_validity@261`, `_align_values_to_source_axis@275`, `_sample_all_bands_at_point@287`, `_sample_at_3dpoint@319`, `_plot_results_multi@331`, `_parse_maps@585`, `_parse_coordinates@595`, `_read_points_from_vector@608`, `main@633`
- `i.hyper.export/i.hyper.export.py`: `_mapset_path@78`, `_grid3_map_path@85`, `_validate_hyper_map@89`, `_copy_tree@95`, `_list_related_composites@103`, `_copy_raster_support@111`, `_normalize_output_path@129`, `_dms_to_decimal@142`, `_normalize_r3_info@152`, `_load_hyper_metadata@190`, `_load_resolved_bands@198`, `_get_projection_wkt@232`, `_build_export_metadata@239`, `_parse_chunks@283`, `_safe_numeric_array@305`, `_create_slices@312`, `_cleanup_slices@338`, `_stack_cube@352`, `_write_gtiff_metadata@360`, `_export_native_archive@417`, `_export_gtiff@465`, `_write_h5_metadata@496`, `_export_h5@527`, `_export_zarr@561`, `main@617`
- `i.hyper.import/i.hyper.import.py`: `_mapset_path@102`, `_is_safe_archive_member_name@107`, `_manifest_composite_members@112`, `_open_ihyper_archive@142`, `_safe_extract_ihyper@198`, `_update_region_from_cube@286`, `import_by_product@290`, `main@315`
- `i.hyper.import/tests/i_hyper_import_emit_test.py`: `_write_granule@29`, `raise_on_error@60`, `_ortho@66`, `test_crop_matches_full_read@72`, `test_radiance_units_from_file@97`, `test_reflectance_units@107`, `test_folder_prefers_radiance_over_obs@114`, `test_obs_file_rejected@121`, `test_region_outside_scene_rejected@127`
- `i.hyper.metadata/i.hyper.metadata.py`: `_import_hyper_meta@119`, `_load_raw_metadata@148`, `_get_raster_depth@153`, `_get_copy_command@162`, `_discover_dataset_index@167`, `_resolve_history_names@172`, `_collect_aggregated_history@176`, `_summary_from_data@180`, `_write_csv@184`, `_print_summary@191`, `_to_csv_value@205`, `_print_full@211`, `_kv_escape@219`, `_print_key_value@230`, `_unwrap_form_values@258`, `_resolved_metadata_view@269`, `_parse_extended_selectors@302`, `_get_nested_value@335`, `_set_nested_value@345`, `_select_extended_metadata@358`, `_build_band_rows@386`, `_print_bands@393`, `_print_history@422`, `_validate_metadata@485`, `_print_validate@502`, `_copy_metadata_from_other_cube@527`, `_merge_overrides@629`, `_load_overrides@693`, `_apply_derive_overrides@716`, `_validate_derive_bands@761`, `_derive_metadata@806`, `_add_history_entry@870`, `main@914`
- `i.hyper.metadata/testsuite/test_metadata_unit.py`: `_install_grass_stub@22`, `_load_module@36`
- `i.hyper.preproc/i.hyper.preproc.py`: `_import_from_i_hyper_lib@212`, `_load_processing_libs@231`, `_load_hyper_meta_class@244`, `_fill_nans_1d@263`, `_get_wavelengths@275`, `_to_full_map_name@286`, `_copy_and_update_hyper_metadata@293`, `_set_dr_metadata_payload@325`, `_set_dr_metadata@361`, `preprocess_hyperspectral@401`, `main@625`
- `i.hyper.specresamp/i.hyper.specresamp.py`: `_import_from_i_hyper_lib@83`, `_load_hyper_meta_class@102`, `_to_full_map_name@121`, `_get_raster_depth@128`, `_load_input_meta@136`, `_resolve_target_wavelengths@174`, `_clip_to_input_range@214`, `_write_resampled_metadata@229`, `main@267`
- `i_hyper_lib/base_corr.py`: `_baseline_correction@5`
- `i_hyper_lib/check_proj.py`: `_load_proj_module@13`, `get_proj_info@48`, `_format_grid@56`, `_format_swath@76`, `_format_local@100`, `format_proj_info@117`, `print_proj_info@135`, `_is_xy_location@140`, `_normalize_srid@149`, `_current_location_srid@158`, `check_import_allowed@166`
- `i_hyper_lib/continuum_rem.py`: `_continuum_removal@7`
- `i_hyper_lib/dim_red.py`: `_parse_band_intervals@12`, `_choose_train_subset@28`, `_fit_once_then_transform_in_chunks@36`, `_apply_dimensionality_reduction@52`
- `i_hyper_lib/emit.py`: `_require@33`, `_resolve_nc@38`, `_find_nearest_band_1based@54`, `_temp_name@59`, `_write_float_raster@63`, `_decode_text@69`, `_to_iso_utc@86`, `_day_of_year@103`, `_relative_azimuth@118`, `_to_float@124`, `_to_int@133`, `_radiometric_units@142`, `_crop_window@156`, `_read_emit_netcdf@169`, `_orthorectify_band@289`, `_populate_emit_extended_metadata@303`, `get_emit_proj_info@368`, `_create_emit_3d_cube@415`, `_build_emit_metadata@443`, `import_emit@504`, `run_import@787`
- `i_hyper_lib/enmap.py`: `_to_float@27`, `_first_nonempty_text@36`, `_first_float@47`, `_enmap_sun_zenith@51`, `_enmap_sun_azimuth@75`, `_to_int@88`, `_to_iso_utc@97`, `_day_of_year@114`, `_relative_azimuth@129`, `_to_int_list@136`, `_enmap_center_latlon@151`, `_enmap_line_time_summary@175`, `_enmap_jitter_summary@202`, `suppress_stderr@219`, `_enmap_product_level@230`, `_enmap_radiometry_from_metadata@239`, `parse_band_metadata@305`, `parse_dataset_metadata@436`, `_populate_enmap_extended_metadata@517`, `_find_optional_file@1120`, `_find_required_file@1136`, `_find_product_image@1155`, `_enmap_spectral_sources@1176`, `find_nearest_band@1226`, `_warp_to_northup_tif@1232`, `get_enmap_proj_info@1268`, `import_enmap@1329`, `_resolve_enmap_dir@1616`, `run_import@1623`
- `i_hyper_lib/hyper_meta.py`: `load_hyper_metadata@1796`, `save_hyper_metadata@1801`, `has_hyper_metadata@1812`, `copy_hyper_metadata@1817`, `remove_hyper_metadata@1828`
- `i_hyper_lib/prisma.py`: `_require@37`, `_resolve_he5@42`, `_find_nearest_band_1based@51`, `_temp_name@56`, `_to_float@60`, `_decode_text@69`, `_first_attr@88`, `_to_iso_utc@103`, `_day_of_year@120`, `_mean_dataset@135`, `_line_time_summary@145`, `_populate_prisma_extended_metadata@165`, `_compute_edges_from_centers@381`, `_force_region_exact_for_transposed@414`, `_median_spacing@434`, `_target_transformer_from_location@448`, `_geocode_cube_nearest@454`, `_set_region_from_grid@525`, `_write_float_raster@539`, `import_prisma@546`, `run_import@863`
- `i_hyper_lib/prisma_reader.py`: `_detect_prisma_product_type@72`, `_get_prisma_paths@89`, `_read_attr_as_array@254`, `_read_attr_scalar@278`, `_select_present_bands@295`, `_maybe_read@301`, `_load_bandinfo_from_attrs@305`, `_read_corners@320`, `_infer_utm_epsg@336`, `_project_lonlat_corners@345`, `_project_grid_corners@382`, `_l2d_bil_to_rows_cols_bands@410`, `load_prisma_l2d@421`, `get_prisma_proj_info@588`, `concatenate_hyperspectral@696`, `_open_prisma_h5@751`
- `i_hyper_lib/sav_gol.py`: `_savgol_preserve_nan@8`
- `i_hyper_lib/specresamp.py`: `_gen_range@17`, `parse_wavelength_ranges@23`, `gaussian_weight_matrix@103`, `resample_gaussian@126`, `resample_linear@147`, `resample_nearest@177`, `resample@188`
- `i_hyper_lib/tanager.py`: `_require@43`, `_resolve_h5@48`, `_find_nearest_band_1based@61`, `_temp_name@66`, `_write_float_raster@70`, `_decode_text@76`, `_to_iso_utc@93`, `_day_of_year@110`, `_relative_azimuth@125`, `_to_int@131`, `_to_iso_from_epoch@140`, `_line_time_summary@157`, `_mean_dataset@174`, `_coverage_percent@191`, `_populate_tanager_extended_metadata@206`, `import_tanager@466`, `run_import@750`
- `i_hyper_lib/tanager_reader.py`: `_maybe@133`, `_units_from_attrs@137`, `_read_tanager_h5_product@156`, `load_tanager_basic@236`, `_parse_structmetadata_pair@262`, `_read_tanager_map_grid_from_h5@270`, `read_planet_map_grid@344`, `get_tanager_proj_info@364`, `_transform_lonlat@400`, `map_grid_center_lonlat@409`, `build_splat_plan@427`, `splat_band_with_plan@506`, `project_band_to_map_grid@535`, `_open_tanager_h5@557`

