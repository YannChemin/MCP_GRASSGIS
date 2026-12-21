# i.hypro.pipeline

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/i.hypro`
> **Language**: c, make, python, shell. Entry point: `i.hypro.pipeline/i.hypro.pipeline.py`.
> **Status**: local source; not necessarily published online.

Runs the i.hypro chain of a HySpex flight, from the raw images to L2b.

## Interface (from parser directives / C definitions)

Flags:

- `-s` Skip the leading steps whose outputs exist (resume); every step after the first one run is run
- `-n` Print the commands without running them
- `-l` List the steps (key, enabled, done) and exit

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| config |  | no |  |  | Configuration (JSON, as saved by the i.hypro GUI); default: the Hourtin flight |
| steps | string | no | yes |  | Steps to run, by key or key prefix (e.g. radiance,merge,l2b); default: the enabled steps |
| exclude | string | no | yes |  | Steps not to run, by key or key prefix |

## Source map

- `gui/build/i-hypro-gui_0.1.0-1_all/usr/share/i-hypro-gui/i_hypro_gui.py`: `default_grass@46`, `build_steps@166`, `command_of@588`, `gnome_prefers_dark@599`, `gtk_prefer_dark@622`, `load_bitmap@674`, `merge_config@1431`, `main@1438`
- `gui/build/i-hypro-gui_0.2.0-1_all/usr/share/i-hypro-gui/hypro_chain.py`: `default_grass@17`, `level_of@157`, `build_steps@164`, `command_of@656`, `merge_config@663`, `load_config@670`, `step_done@680`
- `gui/build/i-hypro-gui_0.2.0-1_all/usr/share/i-hypro-gui/i_hypro_gui.py`: `_import_chain@43`, `gnome_prefers_dark@72`, `gtk_prefer_dark@95`, `load_bitmap@147`, `main@1005`
- `gui/build/i-hypro-gui_0.2.1-1_all/usr/share/i-hypro-gui/hypro_chain.py`: `default_grass@17`, `level_of@157`, `build_steps@164`, `command_of@657`, `merge_config@664`, `load_config@671`, `step_done@681`
- `gui/build/i-hypro-gui_0.2.1-1_all/usr/share/i-hypro-gui/i_hypro_gui.py`: `_import_chain@43`, `gnome_prefers_dark@72`, `gtk_prefer_dark@95`, `load_bitmap@147`, `main@1005`
- `gui/build/i-hypro-gui_0.2.2-1_all/usr/share/i-hypro-gui/hypro_chain.py`: `default_grass@17`, `level_of@161`, `build_steps@168`, `command_of@668`, `merge_config@675`, `load_config@682`, `step_done@692`
- `gui/build/i-hypro-gui_0.2.2-1_all/usr/share/i-hypro-gui/i_hypro_gui.py`: `_import_chain@43`, `gnome_prefers_dark@72`, `gtk_prefer_dark@95`, `load_bitmap@147`, `main@1012`
- `gui/build/i-hypro-gui_0.2.3-1_all/usr/share/i-hypro-gui/hypro_chain.py`: `default_grass@17`, `level_of@161`, `build_steps@168`, `command_of@668`, `merge_config@675`, `load_config@682`, `step_done@692`
- `gui/build/i-hypro-gui_0.2.3-1_all/usr/share/i-hypro-gui/i_hypro_gui.py`: `_import_chain@43`, `gnome_prefers_dark@72`, `gtk_prefer_dark@95`, `load_bitmap@147`, `main@1012`
- `gui/i_hypro_gui.py`: `_import_chain@43`, `gnome_prefers_dark@72`, `gtk_prefer_dark@95`, `load_bitmap@147`, `main@1012`
- `gui/tools/screenshots.py`: `shot@40`, `theme@57`, `select@62`, `wait_until@75`, `running@82`, `finished@86`, `scene_1@90`, `scene_2@97`, `scene_2b@104`, `scene_3@111`, `scene_4@121`, `scene_4b@126`, `scene_5@131`, `scene_6@135`, `scene_7@145`, `scene_8@149`, `done@160`
- `i.hypro.L0.import/main.c`: `base_name@35`, `default_envi_path@45`, `envi_long@61`, `check_envi@78`, `json_uint@206`, `json_num@215`, `json_str@222`, `main@329`
- `i.hypro.L0.import/tests/L0_import_test.py`: `read_cube@28`, `metadata@34`, `mapset_path@40`, `test_values_identical@50`, `test_header_kept_verbatim@59`, `test_metadata@67`, `test_metadata_region_is_the_cube@95`, `test_no_settings_no_fwhm@115`, `test_refuses_projected_project@121`, `test_refuses_truncated_file@140`, `test_refuses_envi_mismatch@148`, `test_refuses_settings_of_other_camera@155`, `test_refuses_settings_not_used_in_flight@162`, `test_refuses_existing_output@170`, `extract_frames@178`, `test_real_hourtin_extract@204`, `test_header_parser_matches_hypro@222`
- `i.hypro.L0.import/tests/conftest.py`: `xy_session@19`, `l0@28`
- `i.hypro.L0.navigation/main.c`: `make_transform@74`, `main@105`
- `i.hypro.L0.navigation/tests/L0_navigation_test.py`: `run@28`, `table@40`, `coordinates@53`, `expected_times@65`, `test_segment_and_times@71`, `test_positions_and_attitude@80`, `test_grid_convergence@100`, `test_heading_across_north@110`, `test_turn_flagged_not_dropped@126`, `test_other_formats_same_result@144`, `test_segment_forced@157`, `test_ambiguous_segments_refused@164`, `test_no_matching_segment_refused@172`, `test_lines_outside_trajectory_refused@179`, `test_unsorted_trajectory_refused@186`, `test_xy_project_refused@195`, `test_geoid_egm96@210`, `test_frames_per_event_must_be_whole@221`, `test_hourtin_matches_hypro@230`
- `i.hypro.L0.navigation/tests/conftest.py`: `flight@28`, `write_events@40`, `utm_session@61`, `nav@70`
- `i.hypro.L0.navigation/track.c`: `track_format_name@29`, `parse_numbers@45`, `is_blank@68`, `detect@80`, `grow@112`, `track_read@123`, `track_free@204`, `cmp_double@216`, `segments_find@223`, `segments_free@252`, `alloc_lines@259`, `scanlines_free@347`
- `i.hypro.L1a.angles/main.c`: `read_raster@32`, `main@115`
- `i.hypro.L1a.angles/tests/L1a_angles_test.py`: `ground_offset@24`, `psa_sun@29`, `world@67`, `ang@107`, `run@117`, `test_view_angles@137`, `test_orthometric_datum_uses_geoid@149`, `test_null_igm_gives_null_view_angles@157`, `test_sun_position_per_line_in_utc@165`, `test_psa_reference_is_astronomically_sound@184`, `test_line_count_mismatch_refused@192`, `test_date_needed@209`
- `i.hypro.L1a.atmlut/main.c`: `wave_axis@103`, `read_float@340`, `scan_angles@352`, `write_list@396`, `find_data_path@409`, `main@462`
- `i.hypro.L1a.atmlut/tests/L1a_atmlut_test.py`: `hypro_wave@45`, `fake_spectrum@52`, `write_navigation@62`, `world@85`, `lut@116`, `run@126`, `test_values_and_layout@159`, `test_angle_grids_from_flight@173`, `test_heights_and_inputs@187`, `test_hypro_heights@203`, `test_ellipsoidal_dem_needs_geoid@214`, `test_uvspec_failure_is_fatal@225`, `test_interrupted_run_resumes@233`, `test_existing_output_needs_overwrite@279`, `test_bad_options@294`, `test_real_uvspec@304`
- `i.hypro.L1a.boresight/main.c`: `base_name@30`, `name_serial@38`, `main@48`
- `i.hypro.L1a.boresight/tests/L1a_boresight_test.py`: `hypro_heuristic@29`, `create_cube@36`, `bs@62`, `read@73`, `test_angles_as_delivered@80`, `test_angles_as_scipy@88`, `test_shell_style@95`, `test_stored_with_the_cube@103`, `test_other_camera_refused@116`, `test_unnamed_file_warns@123`, `test_cube_without_metadata_refused@140`, `test_other_convention_refused@148`, `test_bad_files_refused@165`
- `i.hypro.L1a.desmile/main.c`: `read_smile@37`, `main@127`
- `i.hypro.L1a.desmile/tests/L1a_desmile_test.py`: `write_cube@23`, `write_smile@58`, `shifted@70`, `ds@76`, `run@87`, `test_linear_spectrum_restored@98`, `test_identical_to_scipy@118`, `test_negative_kept_unless_z@138`, `test_null_band_is_skipped@146`, `test_metadata@158`, `test_table_size_must_match@172`, `test_bad_table_refused@178`
- `i.hypro.L1a.igm/main.c`: `line_rotation@91`, `main@308`
- `i.hypro.L1a.igm/tests/L1a_igm_test.py`: `run_igm@27`, `read_igm@45`, `ground_hit@56`, `navigation@63`, `test_flat_ground_follows_hypro_geometry@70`, `test_attitude_boresight_and_convergence@85`, `test_box_top_wall_and_ground_behind@100`, `test_null_cells_give_null_pixels@123`, `test_orthometric_datum_uses_geoid@136`, `test_orthometric_without_geoid_refused@148`, `test_line_count_mismatch_refused@155`, `test_sample_count_mismatch_refused@163`, `test_boresight_from_cube_metadata@175`, `test_missing_boresight_is_an_error@211`, `test_map_project_must_be_projected@218`, `test_openmp_and_opencl_agree@225`, `test_hourtin_matches_hypro@257`
- `i.hypro.L1a.igm/tests/conftest.py`: `across_angles@28`, `navigation_rows@40`, `expected_ray@60`, `write_navigation@71`, `world@114`, `igm@149`
- `i.hypro.L1a.merge/main.c`: `open_camera@45`, `main@65`
- `i.hypro.L1a.merge/tests/L1a_merge_test.py`: `write_cube@25`, `vnir_value@63`, `swir_value@68`, `mg@74`, `run@96`, `waves_of@115`, `test_default_splice_in_the_overlap@120`, `test_absorption_bands_marked_invalid@133`, `test_splice_given@142`, `test_splice_none_keeps_every_band@148`, `test_mask_and_metadata@162`, `test_one_depth_unit_per_band@172`, `test_registration_outside_refused@181`, `test_splice_outside_refused@190`
- `i.hypro.L1a.preclass/main.c`: `closest@109`, `covers@121`, `main@224`
- `i.hypro.L1a.preclass/tests/L1a_preclass_test.py`: `irradiance_band@28`, `irradiance@33`, `gaussian@38`, `irradiance_bands@43`, `radiance@56`, `write_cube@62`, `vnir_refl@101`, `swir_refl@107`, `pc@114`, `classify@125`, `test_drone_vnir_alone@144`, `test_drone_swir_alone@151`, `test_drone_pair@157`, `test_unregistered_pixels_use_single_camera_rules@191`, `test_bad_pixel_uses_nearest_valid_band@205`, `test_airborne_cloud_and_cirrus@223`, `test_sun_zenith_per_line@238`, `test_no_key_bands_refused@248`
- `i.hypro.L1a.radiance/main.c`: `base_name@45`, `read_cube_header@53`, `read_correction@74`, `main@249`
- `i.hypro.L1a.radiance/tests/L1a_radiance_test.py`: `expected_radiance@31`, `correction_factors@65`, `xy_session@72`, `rdn@81`, `read_cube@95`, `test_radiance_formula@102`, `test_precision@112`, `test_clamp_negative@132`, `test_bad_pixels_kept@143`, `test_bad_pixels_null_in_every_frame@155`, `test_empirical_correction@164`, `test_constant_dark_frame@182`, `test_metadata@193`, `test_identical_to_hypro@226`, `test_cube_without_header_refused@253`, `test_bad_correction_file_refused@271`, `test_metadata_json_is_valid@281`
- `i.hypro.L1a.registration/main.c`: `cmp_double@114`, `main@160`
- `i.hypro.L1a.registration/tests/L1a_registration_test.py`: `grid@18`, `write_igm@24`, `brute_force@33`, `reg@48`, `run@59`, `test_nearest_partner_pixel@72`, `test_occlusion_not_bridged@87`, `test_null_pixels@101`, `test_identical_geometry_is_identity@116`, `test_radius_caps_reach@126`, `test_mismatched_igm_refused@139`, `test_map_project_refused@150`
- `i.hypro.L1a.sensormodel/main.c`: `base_name@27`, `serial_in_name@37`, `read_parge@48`, `main@94`
- `i.hypro.L1a.sensormodel/tests/L1a_sensormodel_test.py`: `xy_session@24`, `sm@33`, `read_model@47`, `test_raw_grid_from_settings@54`, `test_resampled_grid_is_mirrored@63`, `test_parge_model_of_the_camera@73`, `test_model_with_another_sample_count_refused@87`, `test_model_of_another_camera_refused@99`, `test_settings_of_another_camera_refused@110`, `test_settings_not_used_in_flight_refused@120`, `test_settings_or_model_required@131`
- `i.hypro.L1a.smile/main.c`: `polyfit_eval@140`, `cost@252`, `gradient@273`, `bfgs@291`, `fill_columns@357`, `list_text@627`, `main@639`
- `i.hypro.L1a.smile/tests/L1a_smile_test.py`: `centres@25`, `write_settings@32`, `write_cube@52`, `ds@75`, `read_table@87`, `test_table_from_settings@93`, `test_desmile_with_settings_table@112`, `test_settings_checked@136`
- `i.hypro.L1b.glt/main.c`: `key_min@40`, `make_key@50`, `main@58`
- `i.hypro.L1b.glt/tests/L1b_glt_test.py`: `regular@21`, `jittered@27`, `occluded@35`, `write_igm@41`, `world@51`, `glt@75`, `run@85`, `cell_centres@105`, `test_extent_snapped_as_hypro@113`, `test_cells_hold_nearest_pixel@124`, `test_null_pixel_is_never_chosen@142`, `test_spread_lines_are_bridged@148`, `test_occlusion_is_not_bridged@157`, `test_radius_limits_reach@166`, `test_region_grid_without_res@178`, `test_openmp_and_opencl_agree@190`, `test_sensor_project_refused@201`, `test_mismatched_igm_refused@212`
- `i.hypro.L1b.ortho/main.c`: `read_glt@62`, `input_kind@99`, `main@261`
- `i.hypro.L1b.ortho/tests/L1b_ortho_test.py`: `cube_value@24`, `glt_indices@29`, `create_metadata@40`, `world@66`, `ortho@111`, `run@121`, `read_cube@128`, `read_raster@134`, `expected@143`, `test_cube_gathered_through_glt@152`, `test_output_on_glt_grid@164`, `test_metadata_derived_as_l1b@177`, `test_cube_without_metadata_warns@198`, `test_rasters_keep_type_and_nulls@222`, `test_input_output_counts_must_match@236`, `test_inputs_must_share_the_image_size@242`, `test_glt_of_another_image_refused@248`, `test_existing_output_needs_overwrite@254`, `test_sensor_project_refused@262`
- `i.hypro.L2a.brdf/main.c`: `rtls@83`, `main@98`
- `i.hypro.L2a.brdf/tests/L2a_brdf_test.py`: `kernels@46`, `expected@63`, `ds@78`, `write_scene@89`, `run@117`, `test_normalised_to_nadir@132`, `test_hotspot_direction@150`, `test_not_reflectance@166`
- `i.hypro.L2a.lutresample/main.c`: `main@54`
- `i.hypro.L2a.lutresample/tests/L2a_lutresample_test.py`: `hypro_weights@33`, `hypro_fwhms@49`, `read_meta@56`, `write_lut@80`, `write_cube@110`, `ds@136`, `resample@147`, `test_hypro_weights@165`, `test_metadata_as_hypro@174`, `test_linear_spectrum_exact@192`, `test_narrow_band_interpolates@211`, `test_constant_spectrum@220`, `test_fwhm_from_spacing@228`, `test_fwhm_from_spacing_at_splice@235`, `test_bands_outside_table@250`, `test_errors@263`
- `i.hypro.L2a.reflectance/main.c`: `param_at@123`, `clamp@130`, `hypro_absorption@167`, `main@172`
- `i.hypro.L2a.reflectance/tests/L2a_reflectance_test.py`: `terms@28`, `radiance@37`, `write_lut@42`, `write_scene@73`, `ds@101`, `run@113`, `test_inverts_reflectance@125`, `test_constant_parameters@136`, `test_negative_and_clip@146`, `test_blue_blend@161`, `test_metadata_and_mask@180`, `test_errors@206`, `test_opencl_matches_openmp@216`
- `i.hypro.L2a.visibility/main.c`: `read_map@53`, `read_band@64`, `cmp_double@199`, `median@207`, `write_ddv@239`, `main@277`
- `i.hypro.L2a.visibility/tests/L2a_visibility_test.py`: `terms@30`, `radiance@43`, `write_lut@48`, `write_scene@71`, `ds@104`, `run@115`, `varying_vis@127`, `test_retrieves_visibility@132`, `test_radiance_increasing_with_visibility@143`, `test_beyond_range_and_mean_fill@155`, `test_ddv_threshold_and_constant_fallback@173`, `test_blue_constraint@187`, `test_mask_and_water_vapour@196`, `test_errors@213`
- `i.hypro.L2a.watervapour/main.c`: `main@420`
- `i.hypro.L2a.watervapour/tests/L2a_watervapour_test.py`: `transmittance@31`, `surface@38`, `write_lut@46`, `reflectance@67`, `write_scene@73`, `ds@119`, `run@131`, `test_retrieves_nodes@150`, `test_between_nodes@161`, `test_windows_at_splice@175`, `test_dark_and_masked_pixels@186`, `test_errors@204`, `test_window_maps@216`, `test_windows_differ@245`, `band_weights@268`, `write_raw_lut@290`, `camera_cube@309`, `write_cameras@341`, `run_cameras@359`, `window@375`, `test_camera_windows@379`, `test_both940_and_disagreement@411`, `test_null_bands_at_window_ends@435`, `test_estimate_errors@455`
- `i.hypro.L2b.ortho/i.hypro.L2b.ortho.py`: `metadata@72`, `sensor_env@86`, `main@100`
- `i.hypro.L2b.ortho/tests/L2b_ortho_test.py`: `create_metadata@24`, `world@43`, `mapset@83`, `test_l2b@93`, `test_not_l2a@123`
- `i.hypro.lib/compute.c`: `hypro_compute_define_options@28`, `omp_threads@64`, `set_openmp@73`, `hypro_compute_describe@81`, `hypro_compute_list_devices@96`, `hypro_compute_free@122`, `hypro_cl_errstr@128`, `hypro_cl_check@174`, `contains_nocase@181`, `hypro_compute_list_devices@243`, `release_cl@287`, `hypro_compute_free@459`, `hypro_cl_kernel@465`, `hypro_cl_release@515`, `hypro_cl_run_1d@523`
- `i.hypro.lib/cube.c`: `hypro_cube_open_read@42`, `hypro_cube_set_precision@167`, `hypro_define_precision_option@174`, `hypro_parse_precision@189`, `write_tile@258`, `flush_rows@282`, `flush_bands@319`, `to_cell@355`, `hypro_cube_close@427`
- `i.hypro.lib/env.c`: `hypro_env_use_other@21`, `hypro_env_use_current@33`, `hypro_env_set_other@45`
- `i.hypro.lib/hyper_meta_create.py`: `_import_hyper_meta@112`, `_get_raster_depth@134`, `_load_overrides@151`, `_apply_create_overrides@176`, `_validate_create_bands@212`, `create_metadata@247`, `main@298`
- `i.hypro.lib/hyper_meta_derive_file.py`: `derive_from_file@87`, `main@159`
- `i.hypro.lib/hypro_chain.py`: `default_grass@17`, `level_of@161`, `build_steps@168`, `command_of@668`, `merge_config@675`, `load_config@682`, `step_done@692`
- `i.hypro.lib/hypro_lut.h`: `hypro_lut_rho@90`
- `i.hypro.lib/hyspex.c`: `read_bytes@32`, `get_u32@41`, `get_u64@47`, `read_u32@52`, `read_i32@61`, `read_f64@66`, `read_text@80`, `read_f64_array@87`, `hypro_hyspex_frame_bytes@239`, `hypro_hyspex_free_header@265`
- `i.hypro.lib/idlsave.c`: `need@62`, `align4@69`, `get_u32@74`, `get_i32@85`, `get_u64@90`, `skip@97`, `get_string@104`, `get_string_data@121`, `get_arraydesc@138`, `get_structdesc@170`, `packed_size@235`, `get_scalar@261`, `free_registry@426`, `slurp@440`
- `i.hypro.lib/igm.c`: `hypro_igm_read_band@24`, `cmp_double@55`, `hypro_input_name@142`
- `i.hypro.lib/lut.c`: `read_meta@30`, `hypro_lut_meta_write@118`, `hypro_lut_read@152`, `hypro_lut_free@185`, `hypro_lut_check_rho@263`
- `i.hypro.lib/meta.c`: `kv_unescape@32`, `hypro_meta_read@48`, `run_metadata@117`, `run_metadata_on@128`, `write_temp@153`, `hypro_meta_create@163`, `hypro_meta_merge@313`
- `i.hypro.lib/nav.c`: `hypro_nav_read@23`, `hypro_nav_free@136`
- `i.hypro.lib/spectra.c`: `gaussian@21`, `hypro_continuum_removal@91`, `hypro_closest_wave@100`, `hypro_np_interp@110`
- `i.hypro.lib/sun.c`: `days_from_civil@22`, `civil_from_days@34`, `hypro_gps_leap_seconds@49`, `hypro_sun_earth_distance@146`, `gaussian@175`, `hypro_fwhm_from_spacing@238`
- `i.hypro.lib/test/main.c`: `pattern@40`, `same@47`, `test_kernel@52`, `verify_cube@133`, `test_cube@181`, `test_meta@236`, `test_create@268`, `print_array@304`, `test_hyspex@322`, `main@362`
- `i.hypro.lib/tests/conftest.py`: `parse_kv@13`, `list_device_types@27`, `xy_session@42`, `hypro@51`
- `i.hypro.lib/tests/hypro_lib_test.py`: `pattern@17`, `run_units@24`, `available_backends@29`, `test_list_devices@39`, `test_openmp_backend@45`, `test_auto_prefers_gpu_then_cpu@51`, `test_auto_falls_back_to_openmp@64`, `test_explicit_device_missing_fails@73`, `test_kernel_parity_all_backends@85`, `test_cube_round_trip@92`, `test_cube_statistics_independent@106`, `test_cube_row_zero_is_north@127`, `metadata_supports_derive@147`, `test_metadata_read_and_derive@164`, `create_script@213`, `full_metadata@218`, `test_metadata_create@224`, `test_metadata_create_then_derive@257`, `test_metadata_create_refuses_existing@274`, `test_metadata_create_rejects_band_mismatch@291`
- `i.hypro.lib/text.c`: `trim@24`, `normalize_key@37`, `hypro_envi_read@55`, `is_identifier@130`, `split_assignment@142`, `hypro_set_open@161`, `base64_value@221`, `hypro_set_int@294`, `hypro_set_close@310`, `hypro_json_init@318`, `append@326`, `hypro_json_raw@338`, `hypro_json_string@343`, `hypro_json_number@383`, `hypro_json_key@395`, `hypro_json_numbers@401`, `hypro_json_free@414`, `hypro_repr@421`
- `i.hypro.pipeline/i.hypro.pipeline.py`: `import_chain@68`, `selected@84`, `main@89`
- `i.hypro.pipeline/tests/pipeline_test.py`: `pl@25`, `run@58`, `module_of@68`, `test_selected_steps_in_order@74`, `test_dry_run_and_list@89`, `test_failure_stops@101`, `test_resume@114`, `test_refuses_own_mapset@130`
- `testing/hypro_testdata.py`: `write_hyspex@49`, `write_envi@125`, `write_settings@144`, `write_track@173`
- `tools/i_hypro_figures.py`: `import_chain@43`, `parse_args@58`, `run_phases@70`, `default_output@92`, `nice_step@859`, `main@872`
- `tools/md2html.py`: `inline@14`, `convert@23`

