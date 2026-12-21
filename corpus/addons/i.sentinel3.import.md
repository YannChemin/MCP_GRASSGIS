# i.sentinel3.import

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/imagery`
> **Language**: c, make, perl, python, shell. Entry point: `i.sentinel/i.sentinel3.import/i.sentinel3.import.py`.
> **Status**: local source; also in grass-addons (online).

Import and pre-process Sentinel-3 data from the Copernicus program

## Interface (from parser directives / C definitions)

Flags:

- `-c` Import LST in degree celsius (default is kelvin)
- `-d` Import data with decimals as double precision
- `-e` Import also elevation from the geolocation of the product
- `-n` Import data at native resolution of the bands (default is use current region)
- `-j` Write metadata json for each band to LOCATION/MAPSET/cell_misc/BAND/description.json
- `-k` Keep original cell values during interpolation (see: r.fill.stats)
- `-o` Process oblique view (default is nadir)
- `-p` Print names of the maps that would be imported and exit
- `-r` Rescale radiance bands to reflectance

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input |  | yes | yes |  | Either a (commaseparated list of) path(s) to Sentinel-3 zip files or a textfile with such paths (one per row) |
| product_type | string | yes | no | S3SL2LST | Sentinel-3 product type to import (currently, only S3SL1RBT and S3SL2LST are supported) |
| bands |  | yes | yes | all | Data bands to import (e.g. LST, default is all available) |
| ancillary_bands |  | no | yes |  | Ancillary data bands to import (e.g. biome, default is None, use "all" to import all available) |
| flag_bands |  | no | yes |  | Quality flag bands to import (e.g. bayes_in, default is None, use "all" to import all available) |
| basename |  | no |  |  | Basename used as prefix for map names (default is derived from the input file(s)) |
| register_output |  | no |  |  | Name for output file to use with t.register |
| metadata |  | no |  |  | Name of directory into which Sentinel metadata json dumps are saved |
| maximum_solar_angle | double | no |  |  | Import only pixels where solar angle is lower than the given maximum |

## Source map

- `i.ann.maskrcnn/i.ann.maskrcnn.detect/i.ann.maskrcnn.detect.py`: `main@98`, `external_georeferencing@297`, `copy_georeferencing@337`, `apply_mask@352`, `parse_instances@372`
- `i.ann.maskrcnn/i.ann.maskrcnn.train/i.ann.maskrcnn.train.py`: `main@178`
- `i.ann.maskrcnn/maskrcnnlib/model.py`: `log@48`, `compute_backbone_shapes@82`, `identity_block@112`, `conv_block@153`, `resnet_graph@216`, `apply_box_deltas_graph@269`, `clip_boxes_graph@293`, `log2_graph@408`, `overlaps_graph@532`, `detection_targets_graph@562`, `refine_detections_graph@768`, `rpn_graph@920`, `build_rpn_model@977`, `fpn_classifier_graph@1005`, `build_fpn_mask_graph@1073`, `smooth_l1_loss@1136`, `rpn_class_loss_graph@1146`, `rpn_bbox_loss_graph@1171`, `mrcnn_class_loss_graph@1199`, `mrcnn_bbox_loss_graph@1235`, `mrcnn_mask_loss_graph@1269`, `load_image_gt@1315`, `build_detection_targets@1434`, `build_rpn_targets@1596`, `generate_random_rois@1706`, `data_generator@1776`, `compose_image_meta@3138`, `parse_image_meta@3164`, `parse_image_meta_graph@3188`, `mold_image@3212`, `unmold_image@3220`, `trim_zeros_graph@3230`, `batch_pack_graph@3242`, `norm_boxes_graph@3252`, `denorm_boxes_graph@3269`
- `i.ann.maskrcnn/maskrcnnlib/utils.py`: `extract_bboxes@38`, `compute_iou@64`, `compute_overlaps@85`, `compute_overlaps_masks@104`, `non_max_suppression@126`, `apply_box_deltas@163`, `box_refinement_graph@187`, `box_refinement@213`, `resize_image@437`, `resize_mask@543`, `minimize_mask@565`, `expand_mask@585`, `mold_mask@604`, `unmold_mask@608`, `generate_anchors@632`, `generate_pyramid_anchors@671`, `trim_zeros@700`, `compute_matches@710`, `compute_ap@777`, `compute_ap_range@828`, `compute_recall@869`, `batch_slice@894`, `norm_boxes@930`, `denorm_boxes@947`, `resize@964`
- `i.cutlines/i.cutlines.py`: `cleanup@176`, `listzip@185`, `main@193`
- `i.cva/i.cva.py`: `delta_calculation@80`, `angle_calculation@88`, `magnitude_calculation@96`, `change_map_calculation@104`, `main@118`, `cleanup@235`
- `i.destripe/fourier.c`: `fourier@9`
- `i.destripe/main.c`: `main@25`
- `i.eb.deltat/delta_t.c`: `delta_t@9`
- `i.eb.deltat/main.c`: `main@26`
- `i.eb.hsebal95/U_0.c`: `U_0@5`
- `i.eb.hsebal95/dtair_desert.c`: `dt_air_desert@6`
- `i.eb.hsebal95/h1.c`: `h1@5`
- `i.eb.hsebal95/h_0.c`: `h_0@5`
- `i.eb.hsebal95/main.c`: `main@33`
- `i.eb.hsebal95/psi_h.c`: `psi_h@7`
- `i.eb.hsebal95/psi_m.c`: `psi_m@7`
- `i.eb.hsebal95/rah1.c`: `rah1@7`
- `i.eb.hsebal95/rah_0.c`: `rah_0@5`
- `i.eb.hsebal95/roh_air.c`: `rohair@5`
- `i.eb.hsebal95/roh_air_0.c`: `roh_air_0@5`
- `i.eb.hsebal95/zom_0.c`: `zom_0@5`
- `i.eb.z0m/main.c`: `main@27`
- `i.eb.z0m/z0m.c`: `z0m_pawan@18`
- `i.eb.z0m0/main.c`: `main@24`
- `i.eb.z0m0/zom_0.c`: `zom_0@4`
- `i.edge/canny.c`: `custom_hypot@106`, `thresholdEdges@330`
- `i.edge/gauss.c`: `getKernelWidth@7`, `gaussian@12`
- `i.edge/main.c`: `writeMap@88`, `main@118`
- `i.eodag/i.eodag.py`: `_parse_queryable_v4@320`, `_parse_queryable_v3@334`, `get_eodag_providers@502`, `get_eodag_collections@507`, `get_available_providers@514`, `get_product_property@523`, `get_aoi_box@529`, `get_aoi@581`, `search_by_ids@653`, `setup_environment_variables@701`, `parse_datetime@719`, `normalize_time@742`, `list_products@754`, `list_products_json@805`, `remove_duplicates@817`, `dates_to_iso_format@836`, `parse_query@875`, `filter_result@955`, `sort_result@1134`, `get_download_record@1174`, `get_scene_zip@1192`, `check_zip_integrity@1218`, `remove_corrupt_download@1249`, `get_expected_size@1270`, `location_to_path@1284`, `get_download_dir@1291`, `find_existing_download@1306`, `remove_existing_download@1323`, `verify_download@1354`, `skip_existing@1434`, `save_footprints@1507`, `save_search_result@1539`, `print_eodag_configuration@1569`, `print_eodag_providers@1608`, `print_eodag_products@1623`, `print_eodag_queryables@1652`, `print_query@1692`, `get_time_offset@1721`, `get_creodias_totp_secret@1737`, `main@1755`
- `i.eodag/tests/i_eodag_test.py`: `eodag_module@15`, `good_zip@24`, `test_valid_zip@32`, `test_truncated_zip@40`, `test_crc_error_only_found_by_full_check@45`, `test_size_mismatch@53`, `test_expected_size@59`, `test_get_scene_zip@67`, `test_extracted_scene_has_no_zip@86`, `test_remove_corrupt_download@93`, `test_skip_existing_checks_every_scene@110`, `test_skip_existing_uses_eodag4_property_names@138`, `make_scene@158`, `prepare_existing_downloads@166`, `test_find_existing_download@178`, `test_remove_existing_download_extracted@187`, `test_remove_existing_download_not_extracted@205`, `test_remove_existing_download_moved_archive@223`, `test_verify_download_succeeds@270`, `test_verify_download_fails_when_retries_are_exhausted@284`, `test_verify_download_retries_failed_scenes@299`, `test_verify_download_fails_if_scene_is_never_delivered@308`, `test_parse_query_keeps_values@318`, `filter_products@330`, `filter_by_query@360`, `test_filter_result_compares_datetimes@368`, `test_filter_result_datetime_equality_ignores_notation@381`, `test_filter_result_compares_non_dates_as_strings@387`, `test_filter_result_assumes_utc_without_timezone@409`, `test_filter_result_maps_eodag3_queryables_to_eodag4@423`, `test_filter_result_converts_eodag4_values@452`, `test_filter_result_reports_missing_operator_without_warning@481`
- `i.eodag/testsuite/test_eodag.py`: `get_sensor_mode@62`
- `i.evapo.potrad/et_pot_day.c`: `et_pot_day@6`
- `i.evapo.potrad/main.c`: `main@33`
- `i.evapo.potrad/r_net_day.c`: `r_net_day@6`
- `i.evapo.potrad/solar_day.c`: `solar_day@8`
- `i.evapo.senay/et_pot_day.c`: `et_pot_day@6`
- `i.evapo.senay/evapfr_senay.c`: `evapfr_senay@6`
- `i.evapo.senay/main.c`: `main@33`
- `i.evapo.senay/r_net_day.c`: `r_net_day@6`
- `i.evapo.senay/solar_day.c`: `solar_day@8`
- `i.evapo.zk/main.c`: `main@28`
- `i.evapo.zk/zk_daily_et.c`: `fc@21`, `bdpc@36`, `mVPD@55`, `esat@67`, `vpdeficit@73`, `rhumidity@80`, `slopesvpcurve@90`, `rhoair@97`
- `i.feotio2/clementine_mapplanet.c`: `feolucey2000@4`, `feolawrence2002@11`, `feowilcox2005@21`, `omatlucey2000@27`, `omatwilcox2005@34`, `tio2lucey2000@40`
- `i.feotio2/feo.c`: `feo@8`, `feozhang2013@21`
- `i.feotio2/main.c`: `main@36`
- `i.feotio2/tio2.c`: `tio2@9`
- `i.fusion.hpf/high_pass_filter.py`: `get_kernel_size@18`, `get_center_cell@28`, `get_modulator_factor@39`, `get_modulator_factor2@66`, `get_row@88`, `get_mid_row@94`, `get_kernel@103`, `matrix_to_string@128`, `get_high_pass_filter@134`
- `i.fusion.hpf/i.fusion.hpf.py`: `run@202`, `cleanup@208`, `avg@215`, `stddev@222`, `hpf_weight@229`, `hpf_ascii@246`, `main@262`
- `i.fusion.hpf/test_high_pass_filter.py`: `test_get_row@15`, `test_get_mid_row@22`, `test_get_kernel@31`
- `i.gabor/i.gabor.py`: `deg_to_radians@106`, `gabor2d@110`, `gabor_convolve@136`, `main@146`
- `i.gcp/main.c`: `main@33`
- `i.gcp/points.c`: `I_read_control_points@12`, `backup_point_file@43`, `restore_backup_point_file@61`, `list_backup_point_file@75`, `remove_backup_point_file@100`, `find_point_file@109`, `remove_point_file@114`, `create_point_file@123`, `list_points@139`
- `i.gravity/gravity.c`: `g_lambda@5`, `delta_g_eotvos@14`, `free_air@24`, `delta_g_bouguer@32`
- `i.gravity/main.c`: `main@35`
- `i.histo.match/i.histo.match.py`: `create_image_histogram_array@74`, `get_cumulative_image_histogram@89`, `get_average_cumulative_image_histogram@130`, `reclassify_image@154`, `main@196`
- `i.hyper/i.hyper.atcorr/libsixsv/developer_tests/_support.py`: `_find_lib@32`, `omp_get_max_threads@65`, `omp_set_num_threads@73`, `omp_get_num_devices@81`, `_fptr@139`, `compute_lut@256`, `srf_compute_is_disabled@270`, `lut_slice@291`, `invert@322`, `solar_E0@335`, `earth_sun_dist2@351`, `chand@362`, `pressure_profile@412`, `fixed_us62_reference_after_init@427`, `gas_transmittance@445`, `gas_quantities@461`, `odrayl@509`, `csalbr@522`, `gauss@541`, `spatial_box_filter@561`, `spatial_gaussian_filter@588`
- `i.hyper/i.hyper.atcorr/libsixsv/developer_tests/generate_6sv21_extended_reference.py`: `snap_to_sixs_grid@17`, `values@34`, `verify_checkout@38`, `satellite_input@70`, `aircraft_input@95`, `enmap_rgb_input@118`, `run@151`, `main@190`
- `i.hyper/i.hyper.atcorr/libsixsv/developer_tests/generate_6sv21_reference.py`: `verify_checkout@22`, `sixs_input@54`, `values@75`, `run_case@79`, `main@116`
- `i.hyper/i.hyper.atcorr/libsixsv/developer_tests/test_6sv21_extended_parity.py`: `compute_case@17`, `test_polarized_aerosol_and_bdm_parity@58`, `test_aircraft_partial_column_parity@86`, `test_positive_surface_pressure_parity@111`, `test_water_continuum_parity@161`, `test_ground_observer_parity@180`
- `i.hyper/i.hyper.atcorr/libsixsv/developer_tests/test_6sv21_pipeline_parity.py`: `corrected_lut@17`, `test_satellite_continental_coefficients_match_6sv21@34`, `test_fortran_toa_reflectance_recovers_surface_reflectance@62`
- `i.hyper/i.hyper.atcorr/libsixsv/developer_tests/test_fortran_compat.py`: `_ensure_fortran_objects@73`, `_compile_driver@84`, `_run_driver@96`
- `i.hyper/i.hyper.atcorr/libsixsv/developer_tests/test_lut.py`: `_make_lut@50`
- `i.hyper/i.hyper.atcorr/libsixsv/src/aeroprof.c`: `sixs_aeroprof@31`
- `i.hyper/i.hyper.atcorr/libsixsv/src/aerosol.c`: `sixs_aerosol_init@44`
- `i.hyper/i.hyper.atcorr/libsixsv/src/atcorr.c`: `atcorr_version@19`
- `i.hyper/i.hyper.atcorr/libsixsv/src/atmosphere.c`: `sixs_init_atmosphere@212`
- `i.hyper/i.hyper.atcorr/libsixsv/src/brdf.c`: `clampf@32`, `brdf_rahman@39`, `brdf_roujean@65`, `brdf_hapke@94`, `brdf_ocean@124`, `brdf_minnaert@204`, `brdf_rossthick_std@362`, `brdf_lisparse_std@384`
- `i.hyper/i.hyper.atcorr/libsixsv/src/chand.c`: `sixs_chand@25`
- `i.hyper/i.hyper.atcorr/libsixsv/src/csalbr.c`: `fintexp1@15`, `fintexp3@34`, `sixs_csalbr@50`
- `i.hyper/i.hyper.atcorr/libsixsv/src/discom.c`: `set_aerosol_phase_matrix@45`
- `i.hyper/i.hyper.atcorr/libsixsv/src/gas_abs.c`: `get_gas_coef@28`, `profile_columns@336`, `sixs_gas_profile_columns@367`, `default_columns@372`, `column_scale@381`
- `i.hyper/i.hyper.atcorr/libsixsv/src/gauss.c`: `sixs_gauss@23`, `sixs_gauss_setup@70`
- `i.hyper/i.hyper.atcorr/libsixsv/src/lut.c`: `atcorr_compute_lut@73`, `find_bracket@297`
- `i.hyper/i.hyper.atcorr/libsixsv/src/oe_invert.c`: `_h2o_depth@65`
- `i.hyper/i.hyper.atcorr/libsixsv/src/possol.c`: `day_number@20`
- `i.hyper/i.hyper.atcorr/libsixsv/src/pressure.c`: `compute_columns@28`, `sixs_pressure_checked@75`, `sixs_pressure@194`, `sixs_pressure_columns@213`, `sixs_presplane@220`
- `i.hyper/i.hyper.atcorr/libsixsv/src/rayleigh.c`: `sixs_odrayl@27`
- `i.hyper/i.hyper.atcorr/libsixsv/src/retrieve.c`: `retrieve_pressure_isa@296`, `_float_cmp@467`, `retrieve_aod_maiac@488`, `leaf_albedo_nir@803`
- `i.hyper/i.hyper.atcorr/libsixsv/src/solar.c`: `sixs_E0@19`, `sixs_earth_sun_dist2@46`
- `i.hyper/i.hyper.atcorr/libsixsv/src/spatial.c`: `spatial_gaussian_filter@131`
- `i.hyper/i.hyper.atcorr/libsixsv/src/spectral_brdf.c`: `spectral_smooth_tikhonov@102`
- `i.hyper/i.hyper.atcorr/libsixsv/src/srf_conv.c`: `gas_spectrum_free@100`, `find_uvspec@119`, `find_data_path@162`, `interp1d_nm@262`, `atcorr_srf_free@678`
- `i.hyper/i.hyper.atcorr/libsixsv/src/surface_model.c`: `interp1@81`, `surface_model_alloc@107`, `surface_model_discrepancy@268`, `surface_model_free@290`
- `i.hyper/i.hyper.atcorr/libsixsv/src/terrain.c`: `skyview_factor@70`, `atcorr_terrain_T_up@129`
- `i.hyper/i.hyper.atcorr/libsixsv/src/trunca.c`: `sixs_trunca@29`
- `i.hyper/i.hyper.atcorr/libsixsv/src/uncertainty.c`: `cmp_float_asc@33`, `uncertainty_estimate_nedl@55`
- `i.hyper/i.hyper.atcorr/libsixsv/tools/extract_aerosol_polar_tables.py`: `numbers@15`, `parse_vector@22`, `parse_phase@40`, `format_vector@63`, `format_matrix@68`, `main@79`
- `i.hyper/i.hyper.atcorr/libsixsv/tools/extract_gas_tables.py`: `parse_acr@23`, `format_table@41`, `parse_data_array@57`, `format_vector@80`, `main@90`
- `i.hyper/i.hyper.atcorr/main.c`: `json_write_string@219`, `write_json_member@266`, `write_atcorr_metadata@275`, `remove_raster3d_output@384`, `wavelength_unit_name@397`, `wavelength_to_um@408`, `fwhm_to_um@421`, `kv_unescape@434`, `parse_csv_floats@613`, `write_u32@635`, `write_i32@640`, `write_f32a@650`, `radiance_um_factor@660`, `parse_band_wl@700`, `find_closest_band@857`, `main@1756`
- `i.hyper/i.hyper.composite/i.hyper.composite.py`: `_get_hyper_meta_class@74`, `_band_count@96`, `_band_wavelengths@104`, `_explode_cube@145`, `_nearest_index@158`, `_enhance_and_composite@163`, `main@195`
- `i.hyper/i.hyper.explore/i.hyper.explore.py`: `_get_hyper_meta_class@82`, `_pad_or_trim@109`, `_band_count@116`, `_dataset_metadata@124`, `_full_map_name@168`, `_command_options@175`, `_candidate_uncertainty_maps@191`, `_is_compatible_uncertainty@219`, `_find_uncertainty_map@243`, `_expand_values_with_validity@261`, `_align_values_to_source_axis@275`, `_sample_all_bands_at_point@287`, `_sample_at_3dpoint@319`, `_plot_results_multi@331`, `_parse_maps@585`, `_parse_coordinates@595`, `_read_points_from_vector@608`, `main@633`
- `i.hyper/i.hyper.export/i.hyper.export.py`: `_mapset_path@78`, `_grid3_map_path@85`, `_validate_hyper_map@89`, `_copy_tree@95`, `_list_related_composites@103`, `_copy_raster_support@111`, `_normalize_output_path@129`, `_dms_to_decimal@142`, `_normalize_r3_info@152`, `_load_hyper_metadata@190`, `_load_resolved_bands@198`, `_get_projection_wkt@232`, `_build_export_metadata@239`, `_parse_chunks@283`, `_safe_numeric_array@305`, `_create_slices@312`, `_cleanup_slices@338`, `_stack_cube@352`, `_write_gtiff_metadata@360`, `_export_native_archive@417`, `_export_gtiff@465`, `_write_h5_metadata@496`, `_export_h5@527`, `_export_zarr@561`, `main@617`
- `i.hyper/i.hyper.import/i.hyper.import.py`: `_mapset_path@107`, `_is_safe_archive_member_name@112`, `_manifest_composite_members@117`, `_open_ihyper_archive@147`, `_safe_extract_ihyper@203`, `_update_region_from_cube@291`, `import_by_product@295`, `main@320`
- `i.hyper/i.hyper.import/tests/conftest.py`: `module_session@16`, `envi@25`
- `i.hyper/i.hyper.import/tests/i_hyper_import_envi_test.py`: `cube_values@19`, `write_envi@27`, `read_cube@71`, `hyper_json@82`, `test_bsq_float_streamed@95`, `test_bil_int16_big_endian_offset_and_nodata@121`, `test_extra_nodata_values_and_none@144`, `test_print_projection_info@163`
- `i.hyper/i.hyper.metadata/i.hyper.metadata.py`: `_import_hyper_meta@119`, `_load_raw_metadata@148`, `_get_raster_depth@153`, `_get_copy_command@162`, `_discover_dataset_index@167`, `_resolve_history_names@172`, `_collect_aggregated_history@176`, `_summary_from_data@180`, `_write_csv@184`, `_print_summary@191`, `_to_csv_value@205`, `_print_full@211`, `_kv_escape@219`, `_print_key_value@230`, `_unwrap_form_values@258`, `_resolved_metadata_view@269`, `_parse_extended_selectors@302`, `_get_nested_value@335`, `_set_nested_value@345`, `_select_extended_metadata@358`, `_build_band_rows@386`, `_print_bands@393`, `_print_history@422`, `_validate_metadata@485`, `_print_validate@502`, `_copy_metadata_from_other_cube@527`, `_merge_overrides@629`, `_load_overrides@693`, `_apply_derive_overrides@716`, `_validate_derive_bands@761`, `_derive_metadata@806`, `_add_history_entry@870`, `main@914`
- `i.hyper/i.hyper.metadata/testsuite/test_metadata_unit.py`: `_install_grass_stub@22`, `_load_module@36`
- `i.hyper/i.hyper.preproc/i.hyper.preproc.py`: `_import_from_i_hyper_lib@212`, `_load_processing_libs@231`, `_load_hyper_meta_class@244`, `_fill_nans_1d@263`, `_get_wavelengths@275`, `_to_full_map_name@286`, `_copy_and_update_hyper_metadata@293`, `_set_dr_metadata_payload@325`, `_set_dr_metadata@361`, `preprocess_hyperspectral@401`, `main@625`
- `i.hyper/i.hyper.specresamp/i.hyper.specresamp.py`: `_import_from_i_hyper_lib@83`, `_load_hyper_meta_class@102`, `_to_full_map_name@121`, `_get_raster_depth@128`, `_load_input_meta@136`, `_resolve_target_wavelengths@174`, `_clip_to_input_range@214`, `_write_resampled_metadata@229`, `main@267`
- `i.hyper/i_hyper_lib/base_corr.py`: `_baseline_correction@5`
- `i.hyper/i_hyper_lib/check_proj.py`: `_load_proj_module@13`, `get_proj_info@50`, `_format_grid@58`, `_format_swath@78`, `_format_local@102`, `format_proj_info@119`, `print_proj_info@137`, `_is_xy_location@142`, `_normalize_srid@151`, `_current_location_srid@160`, `check_import_allowed@168`
- `i.hyper/i_hyper_lib/continuum_rem.py`: `_continuum_removal@7`
- `i.hyper/i_hyper_lib/dim_red.py`: `_parse_band_intervals@12`, `_choose_train_subset@28`, `_fit_once_then_transform_in_chunks@36`, `_apply_dimensionality_reduction@52`
- `i.hyper/i_hyper_lib/emit.py`: `_require@33`, `_resolve_nc@38`, `_find_nearest_band_1based@51`, `_temp_name@56`, `_write_float_raster@60`, `_decode_text@66`, `_to_iso_utc@83`, `_day_of_year@100`, `_relative_azimuth@115`, `_to_float@121`, `_to_int@130`, `_read_emit_netcdf@142`, `_orthorectify_band@217`, `_populate_emit_extended_metadata@231`, `get_emit_proj_info@299`, `_create_emit_3d_cube@346`, `_build_emit_metadata@372`, `import_emit@433`, `run_import@707`
- `i.hyper/i_hyper_lib/enmap.py`: `_to_float@27`, `_first_nonempty_text@36`, `_first_float@47`, `_enmap_sun_zenith@51`, `_enmap_sun_azimuth@75`, `_to_int@88`, `_to_iso_utc@97`, `_day_of_year@114`, `_relative_azimuth@129`, `_to_int_list@136`, `_enmap_center_latlon@151`, `_enmap_line_time_summary@175`, `_enmap_jitter_summary@202`, `suppress_stderr@219`, `_enmap_product_level@230`, `_enmap_radiometry_from_metadata@239`, `parse_band_metadata@305`, `parse_dataset_metadata@436`, `_populate_enmap_extended_metadata@517`, `_find_optional_file@1120`, `_find_required_file@1136`, `_find_product_image@1155`, `_enmap_spectral_sources@1176`, `find_nearest_band@1226`, `_warp_to_northup_tif@1232`, `get_enmap_proj_info@1268`, `import_enmap@1329`, `_resolve_enmap_dir@1616`, `run_import@1623`
- `i.hyper/i_hyper_lib/envi.py`: `_require@55`, `_temp_name@60`, `_write_float_raster@64`, `_find_nearest_band_1based@71`, `_normalize_key@78`, `parse_envi_header_text@82`, `_get_int@114`, `_get_float@124`, `_get_str_list@134`, `_get_float_list@141`, `_parse_map_info@156`, `_wavelength_scale@226`, `_srid_from_wkt@245`, `_identify_srs@256`, `_srid_from_header@280`, `resolve_envi_pair@300`, `read_envi_header@350`, `get_envi_proj_info@487`, `_numpy_dtype@532`, `_open_cube_memmap@537`, `_read_band@557`, `_optimal_tile_dimension@594`, `_available_memory_bytes@613`, `_set_tile_cache_env@625`, `_can_stream_with_r3_in_bin@662`, `_write_cube_streamed@672`, `_write_cube_by_band@713`, `_populate_envi_extended_metadata@728`, `_write_metadata@774`, `_parse_nodata_option@828`, `_resolve_composites@858`, `_make_composites@878`, `import_envi@961`, `run_import@1055`
- `i.hyper/i_hyper_lib/hyper_meta.py`: `load_hyper_metadata@1796`, `save_hyper_metadata@1801`, `has_hyper_metadata@1812`, `copy_hyper_metadata@1817`, `remove_hyper_metadata@1828`
- `i.hyper/i_hyper_lib/prisma.py`: `_require@37`, `_resolve_he5@42`, `_find_nearest_band_1based@51`, `_temp_name@56`, `_to_float@60`, `_decode_text@69`, `_first_attr@88`, `_to_iso_utc@103`, `_day_of_year@120`, `_mean_dataset@135`, `_line_time_summary@145`, `_populate_prisma_extended_metadata@165`, `_compute_edges_from_centers@381`, `_force_region_exact_for_transposed@414`, `_median_spacing@434`, `_target_transformer_from_location@448`, `_geocode_cube_nearest@454`, `_set_region_from_grid@525`, `_write_float_raster@539`, `import_prisma@546`, `run_import@863`
- `i.hyper/i_hyper_lib/prisma_reader.py`: `_detect_prisma_product_type@72`, `_get_prisma_paths@89`, `_read_attr_as_array@254`, `_read_attr_scalar@278`, `_select_present_bands@295`, `_maybe_read@301`, `_load_bandinfo_from_attrs@305`, `_read_corners@320`, `_infer_utm_epsg@336`, `_project_lonlat_corners@345`, `_project_grid_corners@382`, `_l2d_bil_to_rows_cols_bands@410`, `load_prisma_l2d@421`, `get_prisma_proj_info@588`, `concatenate_hyperspectral@696`, `_open_prisma_h5@751`
- `i.hyper/i_hyper_lib/sav_gol.py`: `_savgol_preserve_nan@8`
- `i.hyper/i_hyper_lib/specresamp.py`: `_gen_range@17`, `parse_wavelength_ranges@23`, `gaussian_weight_matrix@103`, `resample_gaussian@126`, `resample_linear@147`, `resample_nearest@177`, `resample@188`
- `i.hyper/i_hyper_lib/tanager.py`: `_require@43`, `_resolve_h5@48`, `_find_nearest_band_1based@61`, `_temp_name@66`, `_write_float_raster@70`, `_decode_text@76`, `_to_iso_utc@93`, `_day_of_year@110`, `_relative_azimuth@125`, `_to_int@131`, `_to_iso_from_epoch@140`, `_line_time_summary@157`, `_mean_dataset@174`, `_coverage_percent@191`, `_populate_tanager_extended_metadata@206`, `import_tanager@466`, `run_import@750`
- `i.hyper/i_hyper_lib/tanager_reader.py`: `_maybe@133`, `_units_from_attrs@137`, `_read_tanager_h5_product@156`, `load_tanager_basic@236`, `_parse_structmetadata_pair@262`, `_read_tanager_map_grid_from_h5@270`, `read_planet_map_grid@344`, `get_tanager_proj_info@364`, `_transform_lonlat@400`, `map_grid_center_lonlat@409`, `build_splat_plan@427`, `splat_band_with_plan@506`, `project_band_to_map_grid@535`, `_open_tanager_h5@557`
- `i.image.bathymetry/i.image.bathymetry.py`: `main@101`, `cleanup@477`
- `i.in.probav/i.in.probav.py`: `cleanup@70`, `main@74`
- `i.landsat/i.landsat.download/i.landsat.download.py`: `normalize_time@164`, `get_custom_eodag_config@179`, `main@299`
- `i.landsat/i.landsat.import/i.landsat.import.py`: `_untar@131`, `_check_projection@184`, `_raster_resolution@196`, `_raster_epsg@210`, `_map_name@226`, `import_raster@230`, `write_register_file@263`, `print_products@294`, `main@303`
- `i.landsat/i.landsat.qa/i.landsat.qa.py`: `check_user_input@160`, `main@195`
- `i.landsat8.swlst/column_water_vapor.py`: `estimate_cwv_big_expression@452`
- `i.landsat8.swlst/csv_to_dictionary.py`: `set_csvfile@47`, `is_number@57`, `to_tuple@71`, `replace_dot_comma_space@78`, `csv_reader@96`, `csv_to_dictionary@138`, `get_average_emissivities@235`, `get_column_water_vapor@255`, `main@275`, `test_csvfile@313`, `test@382`
- `i.landsat8.swlst/data_validation.py`: `check_t1x_range@1`, `check_cwv@18`
- `i.landsat8.swlst/dummy_mapcalc_strings.py`: `replace_dummies@4`
- `i.landsat8.swlst/emissivity.py`: `determine_average_emissivity@9`, `determine_delta_emissivity@44`
- `i.landsat8.swlst/helpers.py`: `cleanup@8`, `tmp_map_name@24`, `run@35`, `save_map@42`, `extract_number_from_string@50`, `add_timestamp@68`, `mask_clouds@90`
- `i.landsat8.swlst/i.landsat8.swlst.py`: `main@374`
- `i.landsat8.swlst/landsat8_mtl.py`: `set_mtlfile@18`, `main@274`
- `i.landsat8.swlst/radiance.py`: `digital_numbers_to_radiance@10`, `radiance_to_brightness_temperature@44`
- `i.landsat8.swlst/randomness.py`: `random_digital_numbers@4`, `random_column_water_vapor_subrange@20`, `random_column_water_vapor@31`, `random_column_water_vapor_value@40`, `random_adjacent_pixel_values@48`, `random_window_size@65`, `random_adjacent_pixel_values@70`, `random_brightness_temperature_values@75`
- `i.landsat8.swlst/temperature.py`: `tirs_to_at_satellite_temperature@18`, `estimate_lst@74`
- `i.lmf/invert_matrix.c`: `invert_matrix@15`
- `i.lmf/lmf.c`: `lmf@31`
- `i.lmf/main.c`: `main@47`
- `i.lmf/make_matrix.c`: `make_matrix@11`
- `i.lmf/maxmin.c`: `maxmin@7`
- `i.lmf/minmax.c`: `minmax@7`
- `i.lswt/i.lswt.py`: `main@291`
- `i.modis/i.modis.download/i.modis.download.py`: `check_folder@101`, `checkdate@112`, `main@160`
- `i.modis/i.modis.import/i.modis.import.py`: `list_files@139`, `spectral@183`, `confile@202`, `metadata@245`, `modis_prefix@279`, `import_tif@288`, `findfile@364`, `doy2date@372`, `single@380`, `mosaic@462`, `main@588`
- `i.modis/libmodis/rmodislib.py`: `get_proj@23`
- `i.nightlights.intercalibration/i.nightlights.intercalibration.py`: `cleanup@226`, `run@238`, `retrieve_model_parameters@245`, `total_light_index@259`, `normalised_difference_index@269`, `main@277`
- `i.nightlights.intercalibration/intercalibration_equations.py`: `csv_to_dictionary@31`, `export_to_ascii@63`, `main@89`
- `i.nightlights.intercalibration/test_intercalibration_models.py`: `random_digital_numbers@16`, `random_digital_number@29`, `calibrate_digital_number@36`, `test_model@52`
- `i.omnicloudmask/i.omnicloudmask.py`: `cleanup@295`, `ensure_dependencies@307`, `parse_band_order@318`, `omnicloud_common_kwargs@336`, `none_if_auto@373`, `build_input_array@380`, `raster_to_numpy@388`, `write_numpy_to_raster@393`, `apply_categories_and_colors@402`, `write_support_metadata@414`, `write_confidence_metadata@439`, `confidence_color_rules@465`, `apply_confidence_colors@476`, `apply_softmax_in_grass@483`, `import_raster_from_geotiff@551`, `build_inference_description@570`, `_handle_inference_error@595`, `run_array_prediction@623`, `run_array_confidence_prediction@650`, `write_class_raster@679`, `write_confidence_rasters@697`, `decorate_confidence_rasters@720`, `select_loader_for_geotiff@738`, `run_geotiff_prediction@752`, `process_raster_inputs@787`, `process_geotiff_input@832`, `import_confidence_geotiff@893`, `check_output_exists@916`, `validate_options@938`, `main@956`
- `i.ortho.corr/i.ortho.corr.py`: `main@87`, `controlPoints@127`, `mapTile@161`, `vector_what@189`, `calcMap@235`
- `i.points.auto/cellhd.c`: `set_target_window@4`
- `i.points.auto/creat_rand.c`: `make_rand@14`, `init_rand@19`, `labs@26`, `make_rand@31`, `init_rand@36`
- `i.points.auto/crs.c`: `term@331`
- `i.points.auto/equ.c`: `Compute_equation@4`
- `i.points.auto/find_points.c`: `diagonal@23`, `Extract_matrix_auto@29`
- `i.points.auto/group.c`: `get_group@8`
- `i.points.auto/main.c`: `main@27`
- `i.points.auto/overlap.c`: `overlap@5`
- `i.points.auto/target.c`: `get_target@11`, `select_env@49`, `select_current_env@60`, `select_target_env@71`
- `i.pr/PRLIB/blob.c`: `in_blob@57`
- `i.pr/PRLIB/bootstrap.c`: `Bootsamples@15`, `Bootsamples_rseed@64`
- `i.pr/PRLIB/dist.c`: `squared_distance@12`, `euclidean_distance@30`, `scalar_product@48`, `euclidean_norm@64`
- `i.pr/PRLIB/eigen.c`: `tred2@18`, `tqli@96`, `eigen_of_double_matrix@164`, `eigsrt@199`
- `i.pr/PRLIB/entropy.c`: `Entropy@12`, `Clog@31`, `histo@39`, `histo1@52`
- `i.pr/PRLIB/features.c`: `compute_features@15`, `write_features@332`, `standardize_features@540`, `write_header_features@593`, `read_features@722`, `read_header_features@1003`
- `i.pr/PRLIB/getline.c`: `GetLine@13`
- `i.pr/PRLIB/gm.c`: `compute_covar@89`, `compute_mean@112`, `write_gm@128`, `test_gm@202`, `compute_test_gm@289`, `predict_gm_multiclass@311`, `predict_gm_2class@374`
- `i.pr/PRLIB/integration.c`: `trapzd@22`, `trapzd1@49`, `trapzd2@78`, `qtrap@107`, `qtrap1@130`, `qtrap2@156`
- `i.pr/PRLIB/lu.c`: `ludcmp@18`, `lubksb@82`, `inverse_of_double_matrix@113`, `determinant_of_double_matrix@151`
- `i.pr/PRLIB/matrix.c`: `transpose_double_matrix@78`, `double_matrix_to_vector@103`
- `i.pr/PRLIB/nn.c`: `write_nn@41`, `test_nn@202`
- `i.pr/PRLIB/open.c`: `open_new_CELL@13`, `open_new_DCELL@38`
- `i.pr/PRLIB/pca.c`: `inizialize_pca@14`, `write_pca@34`, `read_pca@55`
- `i.pr/PRLIB/percent.c`: `percent@13`
- `i.pr/PRLIB/random.c`: `ran1@25`, `gasdev@65`, `expdev@93`, `gamdev@98`
- `i.pr/PRLIB/read_models.c`: `read_bsvm@113`, `read_btree@144`, `read_tree@174`, `read_svm@239`, `read_gm@317`, `read_nn@381`
- `i.pr/PRLIB/soft_margin_boosting.c`: `maximize@15`
- `i.pr/PRLIB/sort.c`: `shell@19`, `indexx_1@48`, `indexx@75`
- `i.pr/PRLIB/stats.c`: `mean_of_double_array@21`, `var_of_double_array@38`, `sd_of_double_array@64`, `var_of_double_array_given_mean@90`, `sd_of_double_array_given_mean@112`, `auto_covariance_of_2_double_array@252`, `covariance_of_double_matrix@276`, `entropy@305`, `gaussian_kernel@322`, `squared_gaussian_kernel@341`, `min@360`, `max@375`
- `i.pr/PRLIB/svm.c`: `svm_smo@171`, `learned_func_linear@229`, `learned_func_nonlinear@242`, `rbf_kernel@256`, `dot_product_func@270`, `examineExample@281`, `takeStep@346`, `estimate_cv_error@791`, `write_svm@911`, `test_svm@1016`, `predict_svm@1092`, `predict_bsvm@1499`, `test_bsvm@1527`, `dot_product@1724`
- `i.pr/PRLIB/test.c`: `probks@91`, `probks2@112`, `normal_distribution@135`, `cumulative_normal_distribution@148`, `gammln@164`, `betacf@186`, `betai@223`
- `i.pr/PRLIB/training.c`: `inizialize_training@15`, `read_training@37`
- `i.pr/PRLIB/tree.c`: `write_tree@323`, `test_regularized_boosting@915`, `write_bagging_boosting_tree@1219`, `predict_tree_multiclass@1306`, `predict_tree_2class@1330`, `test_tree@1362`, `predict_btree_2class@1449`, `test_btree@1505`, `test_btree_progressive@1595`, `predict_btree_2class_progressive@1705`
- `i.pr/PRLIB/write_matrix.c`: `write_matrix@4`
- `i.pr/i.pr.blob/main.c`: `main@27`
- `i.pr/i.pr.classify/main.c`: `main@29`
- `i.pr/i.pr.features/main.c`: `main@27`
- `i.pr/i.pr.features_additional/main.c`: `main@29`, `generate_features@136`
- `i.pr/i.pr.features_extract/main.c`: `main@31`, `read_selection@156`
- `i.pr/i.pr.features_selection/main.c`: `main@27`
- `i.pr/i.pr.model/main.c`: `main@27`
- `i.pr/i.pr.sites_aggregate/main.c`: `main@30`
- `i.pr/i.pr.statistics/cell.c`: `Dcell@25`
- `i.pr/i.pr.statistics/main.c`: `main@36`, `pearsn@485`, `erfcc@520`
- `i.pr/i.pr.subsets/main.c`: `main@29`
- `i.pr/i.pr.subsets/old/main_orig.c`: `main@9`
- `i.pr/i.pr.subsets/old/main_orig_2.c`: `main@9`
- `i.pr/i.pr.training/conv.c`: `view_to_col@2`, `view_to_row@7`, `col_to_view@12`, `row_to_view@17`, `northing_to_row@34`, `easting_to_col@39`, `from_screen_to_geo@44`
- `i.pr/i.pr.training/graphics.c`: `makeview@6`, `Init_graphics2@43`, `Init_graphics@86`, `Outline_box@129`, `Text_width@138`, `Uparrow@159`, `Downarrow@168`, `exit_button@261`, `info_button@274`
- `i.pr/i.pr.training/main.c`: `main@12`
- `i.pr/i.pr.training/mouse.c`: `Mouse_pointer@4`
- `i.pr/i.pr.training/points.c`: `display_one_point@5`, `dot@16`, `point_in_view@34`, `rectangle@45`, `point@54`
- `i.pr/i.pr.training/sites.c`: `read_points_from_file@6`
- `i.pr/i.pr.training/title.c`: `display_title@5`
- `i.pr/i.pr.training/view.c`: `In_view@31`, `Erase_view@37`, `magnification@43`
- `i.pr/i.pr.training/write_map.c`: `write_map@7`
- `i.pr/i.pr.uxb/main.c`: `main@30`
- `i.pysptools.unmix/i.pysptools.unmix.py`: `get_rastertype@106`, `mask_rasternd@117`, `main@128`
- `i.rh/main.c`: `main@27`
- `i.rh/rh.c`: `esat@4`, `eact@13`, `eatm@23`, `rh@32`
- `i.rotate/main.c`: `ad2d@28`, `main@38`
- `i.sam2/i.sam2.py`: `get_device@74`, `read_raster_group@95`, `normalize_rgb_array@111`, `run_langsam_segmentation@141`, `run_samgeo_segmentation@175`, `merge_masks@195`, `write_raster@214`, `main@229`
- `i.sar.speckle/i.sar.speckle.py`: `lee_filter@64`, `main@105`
- `i.segment.gsoc/create_isegs.c`: `create_isegs@33`, `region_growing@172`, `merge_pixels@1259`, `set_candidate_flag@1306`, `my_dispose_list@1327`, `compare_ids@1345`, `compare_pixels@1360`, `set_all_candidate_flags@1382`
- `i.segment.gsoc/estimate_threshold.c`: `estimate_threshold@9`, `check_group@30`, `read_range@46`, `calc_t@88`
- `i.segment.gsoc/flag.c`: `flag_clear_all@4`, `flag_create@17`, `flag_destroy@41`
- `i.segment.gsoc/main.c`: `main@29`
- `i.segment.gsoc/open_files.c`: `open_files@11`
- `i.segment.gsoc/write_output.c`: `write_output@11`, `close_files@76`
- `i.segment.hierarchical/i.segment.hierarchical.py`: `segment@221`
- `i.segment.hierarchical/isegpatch.py`: `rpatch_row@19`, `rpatch_map@34`
- `i.segment.stats/i.segment.stats.py`: `cleanup@113`, `update@137`, `finalize@147`, `worker@156`, `main@171`
- `i.segment.uspo/i.segment.uspo.py`: `iteritems@314`, `check_progs@322`, `cleanup@335`, `drange@345`, `rg_hier_worker@354`, `rg_nonhier_worker@400`, `rg_hierarchical_seg@449`, `rg_non_hierarchical_seg@489`, `ms_worker@522`, `ms_seg@569`, `get_variance@610`, `get_nb_matrix@634`, `get_autocorrelation@653`, `normalize_criteria@711`, `create_optimization_list@729`, `find_optimal_value_indices@753`, `main@766`
- `i.sentinel/i.sentinel.coverage/i.sentinel.coverage.py`: `cleanup@117`, `scenename_split@131`, `get_size@183`, `main@209`
- `i.sentinel/i.sentinel.download/i.sentinel.download.py`: `create_dir@197`, `normalize_time@211`, `parse_scene_size@226`, `main@283`
- `i.sentinel/i.sentinel.import/i.sentinel.import.py`: `main@1028`
- `i.sentinel/i.sentinel.mask/i.sentinel.mask.py`: `parse_input_file@213`, `get_sun_position@237`, `get_overlap@346`, `is_decreasing@385`, `cleanup@393`, `compute_shadow_shift@400`, `create_empty_maps@468`, `main@481`
- `i.sentinel/i.sentinel.parallel.download/i.sentinel.parallel.download.py`: `scenename_split@126`, `main@170`
- `i.sentinel/i.sentinel.preproc/i.sentinel.preproc.py`: `main@177`
- `i.sentinel/i.sentinel3.import/i.sentinel3.import.py`: `cleanup@556`, `np_as_scalar@580`, `get_dtype_range@589`, `consolidate_metadata_dicts@616`, `write_metadata@650`, `convert_units@656`, `extend_region@685`, `adjust_region@694`, `intersect_region@722`, `parse_s3_file_name@778`, `extract_file_info@809`, `get_row_window@892`, `get_geocoding@926`, `setup_import_multi_module@1021`, `parse_timestr@1107`, `get_file_metadata@1113`, `next_value@1143`, `get_valid_range@1150`, `get_band_metadata@1192`, `transform_coordinates@1270`, `write_xyz@1292`, `import_s3@1337`, `get_solar_angle_bounds@2098`, `check_region_validity@2116`, `_get_grass_metadata@2131`, `main@2138`
- `i.sentinel/i.sentinel3.import/tests/test_i_sentinel3_import.py`: `write_nc@46`, `make_zip@68`, `make_scene@81`, `set_region@175`, `read_array@179`, `session@185`, `s3@195`, `scene@208`, `scene_region@213`, `tool@218`, `test_np_as_scalar@230`, `test_get_dtype_range_integer@246`, `test_get_dtype_range_float@250`, `test_get_dtype_range_unsupported@259`, `test_consolidate_metadata_dicts@264`, `test_extend_region@277`, `test_adjust_region@283`, `test_intersect_region_aligned_to_current@307`, `test_intersect_region_aligned_to_stripe@318`, `test_intersect_region_keeps_pixel_grid_of_current_region@329`, `test_check_region_validity@345`, `test_get_grass_metadata@351`, `test_parse_s3_file_name@360`, `test_parse_s3_file_name_invalid@380`, `test_extract_file_info_single_scene@385`, `test_extract_file_info_custom_basename@394`, `test_extract_file_info_merges_scenes@399`, `test_extract_file_info_rejects_different_relative_orbits@414`, `test_extract_file_info_tested_baseline_is_silent@421`, `test_extract_file_info_warns_for_untested_baseline@427`, `test_extract_file_info_warns_for_missing_baseline@433`, `test_s3band_lst@442`, `test_s3band_radiance@454`, `test_s3band_oblique_view@470`, `test_s3band_brightness_temperature_is_not_adjusted@476`, `test_s3band_flag_and_ancillary@483`, `test_s3band_unknown_band@497`, `test_s3band_elevation@505`, `test_s3product_map_names@512`, `test_s3product_stripe_content@526`
- `i.signature.copy/i.signature.copy.py`: `main@77`
- `i.signature.list/i.signature.list.py`: `main@47`
- `i.spec.sam/hist.c`: `make_history@4`
- `i.spec.sam/main.c`: `main@66`, `myround@266`
- `i.spec.sam/open.c`: `open_files@17`, `G_matrix_read2@109`
- `i.spec.sam/spec_angle.c`: `spectral_angle@33`
- `i.spec.sam/test1_spec_angle.py`: `prod@32`, `l2@37`, `specangle@42`
- `i.spec.unmix/hist.c`: `make_history@4`
- `i.spec.unmix/histogram.c`: `do_histogram@4`
- `i.spec.unmix/main.c`: `find_max@53`, `main@58`
- `i.spec.unmix/open.c`: `G_matrix_read2@144`
- `i.spec.unmix/spec_angle.c`: `spectral_angle@32`
- `i.spec.unmix/test/gmath_test.c`: `main@9`
- `i.superpixels.slic/cache.c`: `cache_get_r@6`, `cache_put_r@11`, `cache_get_s@16`, `cache_put_s@23`, `cache_destroy@64`, `cache_get@76`, `cache_put@81`
- `i.superpixels.slic/main.c`: `main@45`
- `i.superpixels.slic/minsize.c`: `avl_free_item@15`, `cmp_nbrs@20`, `cmp_rc@28`
- `i.superpixels.slic/pavl.c`: `pavl_find@61`, `pavl_probe@84`, `pavl_insert@230`, `pavl_replace@241`, `pavl_delete@258`, `pavl_t_init@450`, `pavl_t_first@459`, `pavl_t_last@478`, `pavl_t_copy@557`, `pavl_t_next@570`, `pavl_t_prev@600`, `pavl_t_cur@628`, `pavl_t_replace@638`, `pavl_destroy@773`, `pavl_malloc@800`, `pavl_free@809`
- `i.superpixels.slic/rclist.c`: `rclist_init@5`, `rclist_add@12`, `rclist_drop@37`, `rclist_destroy@55`
- `i.theilsen/main.c`: `main@33`, `open_files@225`
- `i.theilsen/mk.c`: `sign@7`, `normcdf@18`, `mk_test@47`
- `i.variance/i.variance.py`: `cleanup@81`, `FindMaxima@92`, `main@116`
- `i.vi.mpi/main.c`: `main@35`
- `i.water/main.c`: `main@27`
- `i.water/water.c`: `water@3`
- `i.water/water_modis.c`: `water_modis@3`
- `i.wavelet/arrays.c`: `ai1d@5`, `af1d@11`, `ad1d@17`, `ai2d@24`, `af2d@33`, `ad2d@42`
- `i.wavelet/main.c`: `main@34`
- `i.wi/awei.c`: `awei_noshadow@12`
- `i.wi/lswi.c`: `ls_wi@11`
- `i.wi/main.c`: `main@33`
- `i.wi/ndwi.c`: `ndwi_mcfeeters@11`, `ndwi_xu@30`
- `i.zero2null/i.zero2null.py`: `cleanup@42`, `main@56`

