# r.green.hydro.financial

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/raster`
> **Language**: c, c++, make, python, shell. Entry point: `r.green/r.green.hydro/r.green.hydro.financial/r.green.hydro.financial.py`.
> **Status**: local source; also in grass-addons (online).

Assess the financial costs and values

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| plant |  | yes |  |  | Name of the input vector map with the segments of the plants |
| struct |  | yes |  |  | Name of the input vector map with the structure of the plants |
| plant_layer |  | no |  | 1 | Name of the vector map layer of the segments |
| struct_layer |  | no |  | 1 | Name of the vector map layer of the structure of the plants |
| struct_column_id | string | no |  | plant_id | Table of the struct map: column name with plant id |
| struct_column_power | string | no |  | power | Table of the struct map: column name with power value |
| struct_column_head | string | no |  | gross_head | Table of the struct map: column name with head value |
| struct_column_side | string | no |  | side | Table of the struct map: column name with the strings that define the side of the plant |
| struct_column_kind | string | no |  | kind | Table of the struct map: column name with the strings that define if it's a derivation channel or a penstock |
| struct_kind_intake | string | no |  | conduct | Table of the structures map: Value contained in the column 'kind' which corresponds to the derivation channel |
| struct_kind_turbine | string | no |  | penstock | Table of the structures map: Value contained in the column 'kind' which corresponds to the penstock |
| plant_column_id |  | no |  | plant_id | Table of the plants map: Column name with the plant id |
| plant_basename | string | no |  | case1 | Table of the plants map: basename of the columns that will be added to the input plants vector map |
| interest_rate | double | no |  | 0.03 | Interest rate value |
| gamma_comp | double | no |  | 1.25 | Coefficient |
| life | double | no |  | 30 | Life of the hydropower plant [year] |
| landvalue |  | no |  |  | Name of the raster map with the land value [currency/ha] |
| tributes |  | no |  |  | Name of the raster map with the tributes [currency/ha] |
| stumpage |  | no |  |  | Name of the raster map with the stumpage value [currency/ha] |
| rotation |  | no |  |  | Name of the raster map with the rotation period per landuse type [year] |
| age |  | no |  |  | Name of the raster map with the average age [year] |
| landuse |  | no |  |  | Name of the raster map with the landuse categories |
| rules_landvalue | string | no |  |  | Rule file for the reclassification of the landuse to associate a value for each landuse [currency/ha] |
| rules_tributes | string | no |  |  | Rule file for the reclassification of the landuse to associate a tribute rate for each landuse [currency/ha] |
| rules_stumpage | string | no |  |  | Rule file for the reclassification of the landuse to associate a stumpage value for each landuse [currency/ha] |
| rules_rotation | string | no |  |  | Rule file for the reclassification of the landuse to associate a rotation value for each landuse [year] |
| rules_age | string | no |  |  | Rule file for the reclassification of the landuse to associate an age for each landuse [year] |
| width | double | no |  | 2. | Width of the excavation works [m] |
| depth | double | no |  | 2. | Depth of the excavation works [m] |
| slope_limit | double | no |  | 50. | Slope limit, above this limit the cost will be equal to the maximum [degree] |
| min_exc |  | no |  |  | Minimum excavation costs [currency/mc] |
| max_exc |  | no |  |  | Maximum excavation costs [currency/mc] |
| slope |  | yes |  |  | Slope raster map |
| rules_min_exc | string | no |  |  | Rule file for the reclassification of the landuse to associate a minimum excavation cost for each landuse [currency/mc]. |
| rules_max_exc | string | no |  |  | Rule file for the reclassification of the landuse to associate a maximum excavation cost for each landuse [currency/mc]. |
| alpha_em | double | no |  | 0.56 | Electro-mechanical costs alpha parameter, default values taken from Aggidis et al. 2010 |
| beta_em | double | no |  | -0.112 | Electro-mechanical costs beta parameter, default values taken from Aggidis et al. 2010 |
| gamma_em | double | no |  | 15600.0 | Electro-mechanical costs gamma parameter, default values taken from Aggidis et al. 2010 |
| const_em | double | no |  | 0. | Electro-mechanical costs constant value, default values taken from Aggidis et al. 2010 |
| lc_pipe | double |  |  | 310. | Supply and installation linear cost for the pipeline [currency/m] |
| lc_electro | double |  |  | 250. | Supply and installation linear cost for the electroline [currency/m] |
| electro |  | yes |  |  | Name of the vector map with the electric grid |
| electro_layer |  | no |  | 1 | Vector map layer of the grid |
| elines |  | no |  |  | Output name of the vector map with power lines |
| alpha_station | double |  |  | 0.52 | Power station costs are assessed as a fraction of the Electro-mechanical costs |
| alpha_inlet | double |  |  | 0.38 | Inlet costs are assessed as a fraction of the Electro-mechanical costs |
| grid | double |  |  | 50000 | Cost for grid connection |
| general | double |  |  | 0.15 | Factor for general expenses |
| hindrances | double |  |  | 0.1 | Factor for hindrances expenses |
| cost_maintenance_per_kw | double |  |  | 7000. | Maintenace costs per kW |
| alpha_maintenance | double |  |  | 0.05 | Alpha coefficient to assess the maintenance costs |
| beta_maintenance | double |  |  | 0.45 | Beta coefficient to assess the maintenance costs |
| const_maintenance | double |  |  | 0. | Constant to assess the maintenance costs |
| energy_price | double |  |  | 0.1 | Energy price per kW [currency/kW] |
| eta | double |  |  | 0.81 | Efficiency of electro-mechanical components |
| operative_hours | double |  |  | 3392. | Number of operative hours per year [hours/year] |
| const_revenue | double |  |  | 0. | Constant to assess the revenues |
| output_struct |  | yes |  |  | Name of the output vector map: plants' structure including the main costs in the table |
| compensation |  | no |  |  | Output raster map with the compensation values |
| excavation |  | no |  |  | Output raster map with the excavation costs |
| upper |  | no |  |  | Output raster map with the value upper part of the soil |

## Source map

- `r.accumulate/accumulate_iterative.c`: `is_incomplete@230`, `init_up_stack@254`, `free_up_stack@260`, `push_up@267`, `pop_up@277`, `get_up@293`
- `r.accumulate/calculate_lfp_iterative.c`: `init_up_stack@369`, `free_up_stack@375`, `push_up@382`, `pop_up@392`, `init_headwater_list@408`, `free_headwater_list@414`, `add_headwater@421`, `compare_neighbor_max_length@433`
- `r.accumulate/calculate_lfp_recursive.c`: `copy_neighbor@317`, `init_headwater_list@327`, `reset_headwater_list@333`, `free_headwater_list@338`, `add_headwater@345`, `compare_neighbor_max_length@358`
- `r.accumulate/delineate_subwatersheds_iterative.c`: `init_up_stack@159`, `free_up_stack@165`, `push_up@172`, `pop_up@182`
- `r.accumulate/line_list.c`: `init_line_list@5`, `reset_line_list@11`, `free_line_list@16`, `add_line@29`
- `r.accumulate/main.c`: `main@34`
- `r.accumulate/point_list.c`: `init_point_list@5`, `reset_point_list@11`, `free_point_list@16`, `add_point@26`
- `r.accumulate/raster.c`: `set@4`, `get@19`, `is_null@38`, `set_null@57`
- `r.agent/r.agent.aco/r.agent.aco.py`: `setmaps@220`, `letantsdance@262`, `main@307`
- `r.agent/r.agent.rand/r.agent.rand.py`: `setmaps@92`, `run@117`, `main@133`
- `r.anim/r.anim.morph/r.anim.morph.py`: `cleanup@230`, `tmp_raster@240`, `mapcalc@246`, `raster_range@251`, `binary_mask@259`, `mask_is_empty@268`, `no_cells@272`, `distance_to@278`, `normalized@287`, `edge_order@296`, `plan_zones@302`, `build_plan@425`, `match_statistics@467`, `frame_names@484`, `check_outputs@499`, `report_plan@512`, `main@522`
- `r.anim/r.anim.morph/tests/conftest.py`: `session@10`
- `r.anim/r.anim.morph/tests/r_anim_morph_test.py`: `univar@16`, `as_array@20`, `raster_names@24`, `test_blend_endpoints_and_nulls@28`, `test_existing_frames_need_overwrite@42`, `test_multiband_frame_names@52`, `test_band_count_mismatch_fails@63`, `test_contraction_plan_order@69`, `test_appearance_edge_first_and_plan_only@101`, `test_expansion_near_old_contour_first@119`, `test_dem_high_first_and_invert@137`, `test_directional_north_sweeps_from_south@168`, `test_radial_from_coordinates@185`, `test_plan_primitive_renders_saved_plan@202`, `test_stages_compose_min_start_max_end@234`, `test_missing_mask_fails@266`, `test_blend_duration_exceeding_window_fails@274`, `test_statistics_matching_flag@287`
- `r.area.createweight/r.area.createweight.py`: `lazy_import@215`, `cleanup@238`, `check_no_missing_zones@261`, `create_clumped_grid@286`, `clip_basemaps@308`, `extract_raster_categories@336`, `category_list_check@353`, `spatial_boundaries@378`, `compute_proportion_csv@455`, `atoi@472`, `natural_keys@482`, `join_2csv@490`, `join_multiplecsv@558`, `labels_from_csv@608`, `RandomForest@677`, `main@957`
- `r.area/main.c`: `main@24`
- `r.barplot/r.barplot.py`: `create_temporary_name@252`, `cleanup@259`, `lazy_import_py_modules@268`, `strip_mapset@284`, `check_map_exists@289`, `check_integer@298`, `get_valid_color@317`, `get_labels@331`, `get_zonal_colors@351`, `univar_table@373`, `count_table@403`, `apply_unit@422`, `format_value@446`, `main@453`
- `r.basin/r.basin.py`: `check_progs@85`, `main@107`
- `r.bearing.distance/azimuth.c`: `calc_azimuth@29`, `calc_azimuth_axial_diff@224`, `calc_azimuth_axial_diff_signed@249`, `calc_azimuth_clockwise_diff@281`, `calc_segment@295`, `calc_distance@345`
- `r.bearing.distance/file.c`: `Create_file@5`
- `r.bearing.distance/main.c`: `main@101`
- `r.bearing.distance/raster_file.c`: `Allocate_raster_buf_with_null@23`, `Check_raster_outfile@50`, `Close_raster_file@67`, `Print_raster_buf@311`
- `r.bioclim/r.bioclim.py`: `cleanup@87`, `main@94`
- `r.bitpattern/main.c`: `main@42`
- `r.boxplot/r.boxplot.py`: `lazy_import_py_modules@316`, `apply_style@331`, `create_unique_name@346`, `create_temporary_name@358`, `restore_mask_backup@370`, `cleanup@402`, `strip_mapset@424`, `check_integer@437`, `raster_stats@449`, `checkmask@473`, `check_regionraster_match@483`, `get_valid_color@500`, `get_output_options@514`, `bx_labels@544`, `get_zonalcolors@564`, `bx_zonal_stats@611`, `get_bx_stats@650`, `notch_limits@691`, `raster_ncells@708`, `compute_notch@732`, `zonal_ncells@749`, `compute_outliers@793`, `bxp_nozones_stats@883`, `build_bxp_kwargs@934`, `bxp_nozones@982`, `bxp_zones@1084`, `main@1383`
- `r.buildvrt.gdal/r.buildvrt.gdal.py`: `get_raster_gdalpath@76`, `main@121`
- `r.catchment/r.catchment.py`: `out2dictnum@130`, `main@147`
- `r.category.trim/r.category.trim.py`: `main@84`
- `r.cell.area/r.cell.area.py`: `main@58`
- `r.cell.area/testsuite/test_r_cell_area.py`: `_grass_tmp_flag@26`, `_run_in_tmp_project@41`, `_parse_univar@60`
- `r.centroids/r.centroids.py`: `main@41`
- `r.centroids/tests/conftest.py`: `clumps_session@14`, `clump_setup@37`
- `r.centroids/tests/r_centroids_test.py`: `test_output_has_one_point_per_clump_excluding_background@14`, `test_volume_columns_are_dropped@26`, `test_overwrite_protection@35`, `test_centroid_matches_expected_coordinates@43`
- `r.change.info/bufs.c`: `allocate_bufs@13`, `rotate_bufs@33`
- `r.change.info/chisq.c`: `chisq@19`, `chisq1@53`, `chisq2@58`, `chisq3@63`
- `r.change.info/dist.c`: `dist@16`, `dist1@54`, `dist2@59`, `dist3@64`
- `r.change.info/gain.c`: `gain@21`, `pc@67`, `gain1@74`, `gain2@79`, `gain3@84`
- `r.change.info/gather.c`: `circle_mask@14`, `eai@44`, `shi@52`, `eah@60`, `shh@68`, `set_alpha@73`, `types_differ@88`, `gather@107`
- `r.change.info/gini.c`: `gini@14`, `gini1@61`, `gini2@66`, `gini3@71`
- `r.change.info/main.c`: `find_method@71`, `main@86`, `make_colors@481`
- `r.change.info/null_cats.c`: `null_cats@5`
- `r.change.info/ratio.c`: `ratio@14`, `ratio1@76`, `ratio2@81`, `ratio3@86`
- `r.change.info/readcell.c`: `readcell@7`
- `r.clip/r.clip.py`: `main@30`
- `r.clip/tests/conftest.py`: `base_session@13`, `ll_session@28`, `utm_session@40`, `clip_fixture@51`, `clip_ll@59`, `clip_utm@64`
- `r.clip/tests/r_clip_test.py`: `test_default_clips_to_region_and_preserves_resolution@8`, `test_r_flag_resamples_to_region_resolution@20`, `test_clipped_values_match_input@30`, `test_overwrite_protection@42`, `test_region_larger_than_input_produces_nulls_outside@51`, `test_default_grows_misaligned_region_to_input_grid@62`, `test_projected_crs_clip_preserves_resolution@74`
- `r.colors.contrastbrightness/main.c`: `main@20`
- `r.colors.cubehelix/r.colors.cubehelix.py`: `values_to_rule@141`, `mpl_cmap_to_rules@150`, `main@186`
- `r.colors.matplotlib/r.colors.matplotlib.py`: `values_to_rule@90`, `mpl_cmap_to_rules@99`, `main@135`
- `r.colors.out_sld/r.colors.out_sld.py`: `set_output_encoding@69`, `main@80`
- `r.colors.qml/r.colors.qml.py`: `_strip_ns@82`, `_try_float@87`, `_hex_to_rgb@95`, `parse_color_string@108`, `get_separator_char@119`, `clean_label@132`, `interpolate_rgb@140`, `get_discrete_color_for_val@176`, `parse_qml@189`, `generate_rules@270`, `main@359`
- `r.colors.toqml/r.colors.toqml.py`: `_rgb_to_hex@61`, `_try_float@83`, `_sort_key_value@91`, `raster_datatype@97`, `raster_range@103`, `entries_numeric_minmax@118`, `present_cell_values@126`, `read_category_labels@137`, `read_color_rules@153`, `is_ramp_stepped@195`, `make_discrete_items@207`, `determine_renderer@221`, `build_qml_paletted@267`, `build_qml_singleband@309`, `main@360`
- `r.confusionmatrix/r.confusionmatrix.py`: `cleanup@89`, `print_descriptions@96`, `set_reference@157`, `get_r_kappa@186`, `convert_output@230`, `main@285`
- `r.confusionmatrix/tests/r_confusionmatrix_test.py`: `session@20`, `test_region_kept_after_successful_run@38`, `test_region_kept_when_rasterization_fails@48`, `test_no_region_left_behind_when_rasterization_fails@61`
- `r.connectivity/r.connectivity.corridors/r.connectivity.corridors.py`: `write_raster_history@182`, `cleanup@199`, `main@207`
- `r.connectivity/r.connectivity.distance/r.connectivity.distance.py`: `cleanup@245`, `main@265`
- `r.connectivity/r.connectivity.network/r.connectivity.network.py`: `cleanup@225`, `is_number@239`, `main@250`
- `r.convergence/main.c`: `main@21`
- `r.convergence/memory.c`: `open_map@3`, `get_cell@42`, `create_maps@69`, `shift_buffers@92`, `free_map@137`
- `r.convergence/slope_aspect.c`: `get_distance@3`, `create_distance_aspect_matrix@31`, `get_slope_aspect@98`, `calculate_convergence@159`
- `r.cpt2grass/r.cpt2grass.py`: `HSVtoRGB@60`, `main@128`
- `r.crater/crater.c`: `mass_impactor@20`, `kinetic_energy@27`, `Yield_Dat@71`, `Pi_Dat@78`, `Yield_L@129`, `Pi_L@138`
- `r.crater/main.c`: `main@24`
- `r.curvenumber/lut.c`: `init_cn_table@168`, `free_cn_table@175`, `init_arc_table@184`, `free_arc_table@191`, `arc_append@226`, `parse_hc@249`, `load_custom_lut@261`, `load_nlcd_lut@324`, `load_esa_lut@338`, `load_builtin_arc@352`, `resolve_dual_hsg@367`, `convert_arc_from_table@408`
- `r.curvenumber/main.c`: `main@27`
- `r.damflood/SWE.c`: `velocita_breccia@25`
- `r.damflood/main.c`: `c_calc@59`, `f_calc@64`, `d_calc@69`, `G_alloc_imatrix@75`, `G_free_imatrix@86`, `G_alloc_fmatrix@94`, `G_free_fmatrix@105`, `G_alloc_vector@113`, `G_alloc_dmatrix@118`, `G_free_dmatrix@131`, `G_free_vector@139`, `main@148`
- `r.dem/r.dem.bias/r.dem.bias.py`: `cleanup@162`, `zscore@181`, `sample_stable_cells@224`, `fit_ols@253`, `quad_expression@297`, `correct_regression@318`, `correct_forest@456`, `correct_spline@510`, `main@600`
- `r.dem/r.dem.bias/tests/conftest.py`: `session@9`
- `r.dem/r.dem.bias/tests/r_dem_bias_test.py`: `_exists@4`, `_univar@8`, `test_forest_bump_removed@15`, `test_forest_leaves_unmasked_cells_unchanged@36`, `test_regression_reduces_variance@60`, `test_regression_output_se@78`, `test_regression_se_pointwise@142`, `test_log_fallback_recorded_as_linear@192`, `test_spline_removes_smooth_bump@224`
- `r.dem/r.dem.change/r.dem.change.py`: `cleanup@110`, `trim_blunders@121`, `remove_speckle@161`, `report_kurtosis@185`, `main@202`
- `r.dem/r.dem.change/tests/conftest.py`: `session@9`
- `r.dem/r.dem.change/tests/r_dem_change_test.py`: `_univar@7`, `test_raw_dod_and_significance@11`, `test_speckle_removal_drops_isolated_cell@31`, `test_volume_csv@50`, `test_trim_percentile_drops_blunder@73`, `test_stable_mask_requires_trim_percentile@92`, `test_dod_input_path_equivalent@119`
- `r.dem/r.dem.coregister/r.dem.coregister.py`: `cleanup@116`, `read_keyval@135`, `write_combined_transform@148`, `pgcp_vertical_correction@164`, `apply_saved_transform@258`, `main@337`
- `r.dem/r.dem.coregister/tests/conftest.py`: `session@9`
- `r.dem/r.dem.coregister/tests/r_dem_coregister_test.py`: `_exists@10`, `test_pgcp_vertical_removes_bias@14`, `test_pgcp_vertical_writes_residual_csv@40`, `test_nk_requires_stable_mask@65`, `test_nk_runs@81`, `test_nk_icp_runs@101`, `test_icp_runs@121`, `test_icp_runs_without_stable_mask@141`, `test_transform_output_and_replay@161`, `test_icp_transform_output_and_replay@249`
- `r.dem/r.dem.dod/r.dem.dod.py`: `cleanup@88`, `grid_offset@100`, `align_input@110`, `nice_ceil@157`, `saturation@163`, `color_rules@175`, `raster_units@187`, `read_timestamp@193`, `main@205`
- `r.dem/r.dem.dod/tests/conftest.py`: `session@13`, `tools@50`
- `r.dem/r.dem.dod/tests/r_dem_dod_test.py`: `_colors@6`, `test_aligned_inputs_difference_exactly@18`, `test_offset_below_tolerance_is_not_resampled@28`, `test_offset_above_tolerance_is_resampled@38`, `test_misaligned_input_is_resampled_with_warning@46`, `test_interp_option_reaches_resampling@60`, `test_finer_input_warns@77`, `test_range_sets_palette@85`, `test_default_range_is_rounded_98th_percentile@98`, `test_invalid_range_fails@108`, `test_metadata_and_history@113`, `test_timestamps_propagate@126`, `test_no_timestamp_without_input_timestamps@135`, `test_unit_mismatch_warns@143`
- `r.dem/r.dem.errprop/r.dem.errprop.py`: `cleanup@110`, `z_from_confidence@121`, `propagate_sigma@128`, `calc_lod@152`, `calc_zscore@166`, `calc_pvalue_normal@182`, `calc_pvalue_student@230`, `calc_categorical@253`, `main@308`
- `r.dem/r.dem.errprop/tests/conftest.py`: `session@9`
- `r.dem/r.dem.errprop/tests/r_dem_errprop_test.py`: `_univar@6`, `test_sigma_quadrature@10`, `test_lod_and_significance_outputs@24`, `test_null_propagates@80`, `test_sigma_const_quadrature@101`, `test_confidence_endpoints_rejected@117`
- `r.dem/r.dem.icp/icp.c`: `cmp_double@115`
- `r.dem/r.dem.icp/linalg.c`: `solve_linear_system@20`
- `r.dem/r.dem.icp/main.c`: `main@23`
- `r.dem/r.dem.icp/normals.c`: `norm3@18`, `compute_normals_from_dem@33`, `free_normals@102`
- `r.dem/r.dem.icp/tests/conftest.py`: `icp_session@9`, `dem_icp_dataset@22`, `dem_icp_yaw_dataset@69`
- `r.dem/r.dem.icp/tests/test_r_dem_icp.py`: `_rms_of_difference@12`, `test_icp_reduces_residual_rms@19`, `test_icp_corrects_yaw_rotation@80`
- `r.dem/r.dem.icp/utils.c`: `grid_init@24`, `deg2rad@37`, `rad2deg@41`, `clamp_angles@46`, `write_transform@58`, `read_cell@75`, `read_fcell_as_double@83`, `read_mask_as_bitmap@109`, `free_rasterd@135`
- `r.dem/r.dem.lod/r.dem.lod.py`: `cleanup@143`, `z_from_confidence@149`, `gaussian_weighting_factor@159`, `build_residual@165`, `raster_median@177`, `estimate_nmad@185`, `global_lod@207`, `local_lod@246`, `main@501`
- `r.dem/r.dem.lod/tests/conftest.py`: `session@9`
- `r.dem/r.dem.lod/tests/r_dem_lod_test.py`: `_univar@6`, `_exists@10`, `test_global_lod_uniform_and_positive@14`, `test_global_lod_tracks_injected_noise@32`, `test_global_lod_with_precomputed_nmad@57`, `test_local_lod_spatially_variable@75`, `test_global_paths_identical@96`, `test_coverage_restricted_to_observed@129`, `test_higher_confidence_raises_lod@161`, `test_input_paths_identical@180`, `test_floor_sigma_output_and_z_relation@211`, `test_domain_not_extended@248`, `test_parser_rules_dod_exclusive@282`, `test_window_below_three_rejected@305`
- `r.dem/r.dem.nk/main.c`: `grid_init@39`, `rad2deg@52`, `read_raster_as_double@57`, `read_mask_as_bitmap@88`, `det3@117`, `cubic_weight@268`, `write_history@356`, `check_derived_output@366`, `main@414`
- `r.dem/r.dem.nk/tests/conftest.py`: `session@7`
- `r.dem/r.dem.nk/tests/r_dem_nk_test.py`: `_make_surfaces@8`, `_make_surfaces_ns@19`, `_read_transform@30`, `test_solve_recovers_known_offsets@41`, `test_solve_recovers_north_offset@59`, `test_apply_reproduces_solve@78`, `_make_subpixel_surfaces@103`, `test_residual_improves_subpixel@134`, `test_keep_intermediates@161`
- `r.dem/r.dem.screen/r.dem.screen.py`: `cleanup@89`, `compute_triage@108`, `compute_hazard@164`, `main@226`
- `r.dem/r.dem.screen/tests/conftest.py`: `session@9`
- `r.dem/r.dem.screen/tests/r_dem_screen_test.py`: `_classes@4`, `test_triage_topo_only@12`, `test_triage_topo_and_spectral@25`, `test_hazard_overlay_flags_critical@41`
- `r.dem/r.dem.stats/r.dem.stats.py`: `cleanup@85`, `gaussian_weighting_factor@96`, `log_expr@102`, `metric_slope@110`, `metric_roughness_std@120`, `metric_diversity_geomorphon@134`, `metric_diversity_shannon@159`, `metric_error_sigma_local@231`, `main@270`
- `r.dem/r.dem.stats/tests/conftest.py`: `session@9`
- `r.dem/r.dem.stats/tests/r_dem_stats_test.py`: `_exists@7`, `_univar@11`, `test_slope@15`, `test_roughness_std_nonnegative@28`, `test_error_sigma_local_nonnegative@41`, `test_shannon_with_evenness@54`, `test_even_window_rejected@78`
- `r.dem/testsuite/test_r_dem_nc_workflow.py`: `_signed_volume@117`, `setUpModule@134`, `tearDownModule@307`, `_masked_stat@312`, `_masked_nmad@323`, `_read_transform@329`
- `r.denoise/r.denoise.py`: `cleanup@85`, `check_requirements@97`, `do_proj@108`, `main@142`
- `r.divergence/r.divergence.py`: `cleanup@52`, `main@57`, `temp_maps_exist@118`
- `r.diversity/r.diversity.py`: `main@87`, `calculateM@159`, `calculateE@187`, `checkAlpha@219`, `createConfFile@232`, `checkValues@260`, `removeConfFile@289`
- `r.droka/r.droka.py`: `main@108`
- `r.earthworks/r.earthworks.py`: `quadtree@262`, `subdivision@274`, `quadrant_nw@314`, `quadrant_ne@321`, `quadrant_sw@328`, `quadrant_se@335`, `quadrant@342`, `points_in_region@364`, `prune@386`, `clean@410`, `convert_raster@427`, `convert_coordinates@439`, `convert_points@463`, `convert_lines@501`, `grow_region@549`, `linear@587`, `exponential@605`, `logistic@622`, `gaussian@639`, `lorentz@656`, `quadratic@673`, `cubic@691`, `earthworking@709`, `series@928`, `difference@1043`, `print_difference@1065`, `postprocess@1118`, `main@1130`
- `r.edm.eval/r.edm.eval.py`: `cleanup@168`, `lazy_import_matplotlib@175`, `lazy_import_pandas@188`, `create_unique_name@197`, `create_temporary_name@204`, `subsample_points@211`, `compute_stats@247`, `random_color@361`, `get_valid_color@371`, `main@388`
- `r.estimap.recreation/estimap_recreation/accessibility.py`: `artificial_accessibility_expression@16`, `compute_artificial_accessibility@76`
- `r.estimap.recreation/estimap_recreation/components.py`: `append_map_to_component@14`, `smooth_component@40`, `classify_recreation_component@60`
- `r.estimap.recreation/estimap_recreation/demand.py`: `build_unmet_demand_expression@18`, `compute_unmet_demand@120`, `compute_demand@206`
- `r.estimap.recreation/estimap_recreation/distance.py`: `build_distance_function@20`, `compute_attractiveness@92`, `neighborhood_function@196`, `compute_artificial_proximity@258`
- `r.estimap.recreation/estimap_recreation/grassy_utilities.py`: `run@26`, `remove_map@31`, `remove_map_at_exit@42`, `remove_files_at_exit@49`, `temporary_filename@56`, `remove_temporary_maps@82`, `string_to_file@100`, `get_univariate_statistics@151`, `recode_map@183`, `float_to_integer@224`, `update_meta@246`, `export_map@290`, `get_raster_statistics@354`, `smooth_map@429`, `update_vector@457`, `raster_to_vector@496`
- `r.estimap.recreation/estimap_recreation/infrastructure_component.py`: `build_infrastructure_component@5`
- `r.estimap.recreation/estimap_recreation/land_component.py`: `build_land_component@38`
- `r.estimap.recreation/estimap_recreation/main.py`: `main@103`
- `r.estimap.recreation/estimap_recreation/mobility.py`: `mobility_function@13`
- `r.estimap.recreation/estimap_recreation/natural_component.py`: `build_natural_component@15`
- `r.estimap.recreation/estimap_recreation/normalisation.py`: `zerofy_small_values@19`, `normalize_map@49`, `zerofy_and_normalise_component@116`
- `r.estimap.recreation/estimap_recreation/normalise_land.py`: `zerofy_null_cells@29`, `zerofy_component_null_cells@52`, `normalise_land_component@69`
- `r.estimap.recreation/estimap_recreation/spectrum.py`: `recreation_spectrum_expression@18`, `compute_recreation_spectrum@76`
- `r.estimap.recreation/estimap_recreation/supply_and_use.py`: `compile_use_table@39`, `compute_supply@74`
- `r.estimap.recreation/estimap_recreation/utilities.py`: `merge_two_dictionaries@12`, `dictionary_to_csv@20`, `nested_dictionary_to_csv@55`, `get_coefficients@104`
- `r.estimap.recreation/estimap_recreation/water_component.py`: `build_water_component@29`
- `r.estimap.recreation/r.estimap.recreation/r.estimap.recreation.py`: `main@631`
- `r.estimap.recreation/tests/__init__.py`: `check_wget_availability@17`, `download_data@22`, `extract_data@27`, `ensure_data_availability@38`
- `r.estimap.recreation/tests/conftest.py`: `pytest_collect_file@12`
- `r.estimap.recreation/tests/runner.py`: `estimap_test_runner@13`
- `r.estimap.recreation/tests/utilities.py`: `exec_grass@10`, `construct_r_estimap_command@16`, `generate_univar_md5sum@29`, `generate_csv_md5sum@37`
- `r.euro.ecosystem/r.euro.ecosystem.py`: `main@51`
- `r.exdet/r.exdet.py`: `cleanup@126`, `checkmask@133`, `tmpname@140`, `CoVar@151`, `mahal@162`, `main@173`
- `r.extract/r.extract.py`: `cleanup@95`, `parse@100`, `reclass@120`, `main@126`
- `r.fidimo/r.fidimo.py`: `cleanup@212`, `main@230`
- `r.fill.category/r.fill.category.py`: `main@87`
- `r.findtheriver/main.c`: `main@26`
- `r.findtheriver/point_list.c`: `create_list@22`, `append_point@32`, `destroy_list@45`, `find_nearest_point@60`, `print_list@78`
- `r.flexure/r.flexure.py`: `main@207`
- `r.flexure/testsuite/test_r_flexure.py`: `_gflex_ok@94`
- `r.flip/main.c`: `main@27`
- `r.flowaccumulation/accumulate.c`: `nullify_zero@114`
- `r.flowaccumulation/accumulate_funcs.h`: `NULLIFY_ZERO@192`, `sum_up@298`
- `r.flowaccumulation/gettimeofday.c`: `gettimeofday@6`
- `r.flowaccumulation/main.c`: `main@39`
- `r.flowfill/r.flowfill.py`: `main@114`
- `r.forcircular/r.forcircular.py`: `remove_map@403`, `indicator2@469`, `indicator4@477`, `indicator5@514`, `main@585`
- `r.forestfrag/r.forestfrag.py`: `cleanup@139`, `raster_exists@146`, `tmpname@153`, `pairs_expression@165`, `main@190`
- `r.fusion/r.fusion.py`: `cleanup@70`, `main@80`
- `r.futures/r.futures.calib/r.futures.calib.py`: `cleanup@335`, `check_addon_installed@345`, `run_one_combination@355`, `run_simulation@455`, `diff_development@503`, `new_development@516`, `analyse_subregion@526`, `patch_analysis_per_subregion_parallel@558`, `patch_analysis@582`, `create_histograms@604`, `write_patches_file@631`, `compare_histograms@668`, `compactness@682`, `process_calibration@686`, `main@720`
- `r.futures/r.futures.demand/r.futures.demand.py`: `exp_approach@110`, `logarithmic2@114`, `logarithmic@118`, `magnitude@122`, `export_observed_development@126`, `export_debug@144`, `main@154`
- `r.futures/r.futures.devpressure/r.futures.devpressure.py`: `cleanup@87`, `module_has_parameter@93`, `main@98`, `distance_matrix@191`, `write_filter@203`
- `r.futures/r.futures.gridvalidation/r.futures.gridvalidation.py`: `compute@76`, `main@126`
- `r.futures/r.futures.parallelpga/r.futures.parallelpga.py`: `cleanup@475`, `futures_process@482`, `split_subregions@501`, `main@508`
- `r.futures/r.futures.pga/devpressure.c`: `initialize_devpressure_matrix@121`
- `r.futures/r.futures.pga/inputs.c`: `estimate_undev_size@32`, `initialize_incentive@67`
- `r.futures/r.futures.pga/keyvalue.c`: `KeyValueIntInt_create@27`, `KeyValueIntInt_set@43`, `KeyValueIntInt_find@84`, `KeyValueIntInt_free@105`
- `r.futures/r.futures.pga/main.c`: `main@136`
- `r.futures/r.futures.pga/output.c`: `create_timestamp@27`, `name_for_step@59`
- `r.futures/r.futures.pga/patch.c`: `sort_neighbours@29`, `get_alpha@50`, `get_patch_size@66`
- `r.futures/r.futures.pga/r.futures.pga.py`: `main@281`
- `r.futures/r.futures.pga/simulation.c`: `find_probable_seed@42`
- `r.futures/r.futures.pga/utils.c`: `get_distance@25`, `get_idx_from_xy@36`, `get_xy_from_idx@48`
- `r.futures/r.futures.potential/r.futures.potential.py`: `cleanup@223`, `main@230`
- `r.futures/r.futures.potsurface/r.futures.potsurface.py`: `main@47`
- `r.futures/r.futures.simulation/climate.c`: `initialize_flood_log@41`, `adapt@95`, `is_adapted@117`, `stay@133`, `get_depth_flood_level@277`
- `r.futures/r.futures.simulation/devpressure.c`: `initialize_devpressure_matrix@122`
- `r.futures/r.futures.simulation/inputs.c`: `get_developed_val_from_step@35`, `estimate_undev_size@48`, `initialize_incentive@83`, `read_demand_file@700`, `read_DDF_file@1039`, `create_bboxes@1125`, `read_flood_file@1239`, `initialize_zoning_effects@1452`
- `r.futures/r.futures.simulation/main.c`: `main@156`
- `r.futures/r.futures.simulation/map.c`: `map_hash@33`, `map_newnode@42`, `map_bucketidx@57`, `map_addnode@64`, `map_resize@71`, `map_getref@108`, `map_deinit_@124`, `map_get_@140`, `map_get_int_@146`, `map_set_int_@153`, `map_set_@160`, `map_remove_@189`, `map_iter_@201`, `map_next_@209`
- `r.futures/r.futures.simulation/output.c`: `create_timestamp@27`, `name_for_step@59`
- `r.futures/r.futures.simulation/patch.c`: `can_develop@30`, `sort_neighbours@87`, `get_alpha@108`, `get_patch_size@124`
- `r.futures/r.futures.simulation/r.futures.simulation.py`: `main@281`
- `r.futures/r.futures.simulation/random.c`: `gauss_xy@30`, `gauss_generator_next@64`
- `r.futures/r.futures.simulation/redistribute.c`: `pick_region@37`, `read_redistribution_matrix@131`, `free_redistribution_matrix@302`
- `r.futures/r.futures.simulation/simulation.c`: `find_probable_seed@45`
- `r.futures/r.futures.simulation/utils.c`: `get_distance@25`, `get_idx_from_xy@36`, `get_xy_from_idx@48`, `downheap_float@61`, `heapsort_float@85`, `get_percentile@108`, `float_cmp@119`, `int_cmp@128`
- `r.futures/r.futures.validation/r.futures.validation.py`: `print_results@58`, `compute@202`, `main@349`
- `r.fuzzy.logic/logic.c`: `f_and@5`, `f_or@37`, `f_imp@70`, `f_not@98`
- `r.fuzzy.logic/main.c`: `main@20`
- `r.fuzzy.set/fuzzy.c`: `fuzzy@5`
- `r.fuzzy.set/main.c`: `main@27`
- `r.fuzzy.system/fuzzylogic.c`: `fuzzy@3`, `f_and@56`, `f_or@87`, `f_not@119`
- `r.fuzzy.system/helpers.c`: `get_nsets@3`, `char_strip@30`, `char_copy@44`, `get_universe@56`, `process_coors@93`, `show_membership@161`, `set_cats@219`
- `r.fuzzy.system/io.c`: `open_maps@3`, `get_rows@29`, `get_cells@42`, `create_output_maps@85`
- `r.fuzzy.system/main.c`: `main@38`
- `r.fuzzy.system/map_parser.c`: `parse_map_file@3`, `parse_sets@100`
- `r.fuzzy.system/rule_parser.c`: `parse_rule_file@3`, `parse_rules@60`
- `r.fuzzy.system/system.c`: `implicate@3`, `parse_expression@58`, `defuzzify@153`
- `r.gdd/main.c`: `main@42`
- `r.gradient/r.gradient.py`: `calculateOblique@59`, `createRast@86`, `checkPercentile@104`, `main@112`
- `r.gravity.terrain/r.gravity.terrain.py`: `clean@64`, `correction@70`, `main@95`
- `r.green/libgreen/checkparameter.py`: `check_required_columns@8`, `check_range@21`, `check_float_or_raster@28`, `exception2error@48`
- `r.green/libgreen/utils.py`: `cleanup@23`, `rast_or_numb@40`, `check_overlay_rv@45`, `check_overlay_rr@63`, `perc_of_overlay@89`, `raster2compressM@105`, `raster2numpy@114`, `numpy2raster@120`, `remove_pixel_from_raster@133`, `dissolve_lines@145`, `get_coo@163`, `sel_columns@183`
- `r.green/r.green.biomassfor/libforest/financial.py`: `revenues@21`, `productivity@62`, `costs@356`, `net_revenues@446`
- `r.green/r.green.biomassfor/libforest/harvesting.py`: `combination@25`, `slope_computation@69`, `yield_pix_process@85`
- `r.green/r.green.biomassfor/r.green.biomassfor.co2/r.green.biomassfor.co2.py`: `yield_pix_process@266`, `avoided_CO2_emission@287`, `main@875`
- `r.green/r.green.biomassfor/r.green.biomassfor.financial/r.green.biomassfor.financial.py`: `main@372`
- `r.green/r.green.biomassfor/r.green.biomassfor.impact/r.green.biomassfor.impact.py`: `remove_map@389`, `yield_pix_process@439`, `fertility_maintenance@474`, `soil_water_protection@541`, `biodiversity_maintenance@750`, `sustainable_bioenergy@760`, `avoided_CO2_emission@769`, `fire_risk_reduction@1357`, `recreational_improvement@1373`, `tev@1393`, `main@1475`
- `r.green/r.green.biomassfor/r.green.biomassfor.legal/r.green.biomassfor.legal.py`: `main@102`
- `r.green/r.green.biomassfor/r.green.biomassfor.recommended/r.green.biomassfor.recommended.py`: `main@115`
- `r.green/r.green.biomassfor/r.green.biomassfor.technical/biomasfor.technical.py`: `main@123`
- `r.green/r.green.biomassfor/r.green.biomassfor.technical/r.green.biomassfor.technical.py`: `remove_map@197`, `main@212`
- `r.green/r.green.biomassfor/r.green.biomassfor.theoretical/r.green.biomassfor.theoretical.py`: `main@102`
- `r.green/r.green.gshp/libgshp/ashrae.py`: `exists@143`, `rename@149`, `ground_resistence@156`, `_log@215`, `r_ground_resistence@238`, `fluid_temperature_hp_outlet@388`, `r_fluid_temperature_hp_outlet@415`, `fluid_temperature_borehole@450`, `r_fluid_temperature_borehole@474`, `bh_resistence_convetive@506`, `bh_resistence_pipe@525`, `bh_resistence_grout@551`, `r_bh_resistence_grout@591`, `bh_resistence@633`, `r_bh_resistence@662`, `bhe_length@700`, `get_vars@753`, `r_bhe_length@794`, `distance_depth_ratio@838`, `r_distance_depth_ratio@852`, `log_dimless_time@871`, `r_log_dimless_time@894`, `_temperature_penality@924`, `_r_temperature_penality@984`, `_get_length@1103`, `_r_get_length@1139`, `temperature_penality@1196`, `r_temperature_penality@1233`, `field_length@1276`, `abs_diff_gt_tol@1349`, `r_field_length@1360`
- `r.green/r.green.gshp/libgshp/gpot.py`: `get_borehole_resistence@49`, `norm_time@69`, `r_norm_time@88`, `r_tc@125`, `norm_thermal_alteration@139`, `r_norm_thermal_alteration@155`, `power@180`, `r_power@208`, `r_energy@253`
- `r.green/r.green.gshp/libgshp/testsuite/test_gpot.py`: `assert_raster_no_difference@94`
- `r.green/r.green.gshp/r.green.gshp.technical/r.green.gshp.technical.py`: `main@336`
- `r.green/r.green.gshp/r.green.gshp.theoretical/r.green.gshp.theoretical.py`: `main@244`
- `r.green/r.green.hydro/libhydro/basin.py`: `discharge_sum@46`, `E_hydro@61`, `check_new@75`, `write_results2newvec@326`, `add_results2shp@427`, `init_basins@453`, `check_compute_drain_stream@468`, `check_compute_basin_stream@508`, `build_network@548`, `area_of_basins@588`, `area_of_watershed@598`, `fill_energyown@607`, `fill_discharge_tot@618`, `fill_discharge_own@642`, `fill_Eup@654`, `fill_basins@676`, `compute_river_discharge@707`, `dtm_corr@753`
- `r.green/r.green.hydro/libhydro/optimal.py`: `f@45`, `find_s_z@58`, `min_len_plant_z@67`, `find_s@101`, `min_len_plant@113`, `check_multilines@159`, `build_array@176`, `find_optimal@210`, `recursive_plant@217`, `check_plant@257`, `check_segments@357`, `find_segments@411`, `write_plants@452`, `write_points@495`, `conv_segpoints@540`
- `r.green/r.green.hydro/libhydro/plant.py`: `power2energy@41`, `closest@59`, `isinverted@91`, `not_overlaped@96`, `sort_by_elev@106`, `sort_by_west2east@115`, `splitline@124`, `read_plants@143`, `write_plants@189`, `write_structures@208`
- `r.green/r.green.hydro/r.green.hydro.closest/r.green.hydro.closest.py`: `get_new_points@58`, `main@89`
- `r.green/r.green.hydro/r.green.hydro.delplants/r.green.hydro.delplants.py`: `main@128`
- `r.green/r.green.hydro/r.green.hydro.discharge/r.green.hydro.discharge.py`: `compute_a@202`, `compute_q@233`, `regione_veneto@251`, `main@263`
- `r.green/r.green.hydro/r.green.hydro.financial/r.green.hydro.financial.py`: `rname@534`, `check_raster_or_landuse@538`, `upper_value@562`, `compensation_cost@571`, `excavation_cost@595`, `vmapcalc2@617`, `get_cnames@626`, `vcolcalc@643`, `electromechanical_cost@701`, `col_exist@732`, `linear_cost@744`, `get_electro_length@766`, `get_gamma_NPV@824`, `group_by@835`, `max_NPV@929`, `economic2segment@933`, `write2struct@1003`, `main@1037`
- `r.green/r.green.hydro/r.green.hydro.optimal/r.green.hydro.optimal.py`: `main@147`
- `r.green/r.green.hydro/r.green.hydro.planning/r.green.hydro.planning.py`: `set_new_region@232`, `set_old_region@237`, `main@252`
- `r.green/r.green.hydro/r.green.hydro.recommended/r.green.hydro.recommended.py`: `set_new_region@230`, `set_old_region@235`, `main@250`
- `r.green/r.green.hydro/r.green.hydro.structure/r.green.hydro.structure.py`: `main@160`
- `r.green/r.green.hydro/r.green.hydro.technical/r.green.hydro.technical.py`: `add_columns@270`, `diam_pen@278`, `losses_Colebrooke@294`, `losses_Strickler@344`, `singular_losses@389`, `compute_losses@411`, `compute_power@560`, `load_turbines@649`, `turb_char@700`, `main@720`
- `r.green/r.green.hydro/r.green.hydro.theoretical/r.green.hydro.theoretical.py`: `main@138`
- `r.green/r.green.install/r.green.install.py`: `value_not_none@164`, `get_vals@179`, `get_settings_path@249`, `download@260`, `get_decripted_url@280`, `get_url@325`, `get_pip_win_env@376`, `pip_install@398`, `check_install_pip@415`, `win_install@443`, `fix_missing_libraries@460`, `add_rgreen_menu@493`
- `r.gsflow.hydrodem/r.gsflow.hydrodem.py`: `main@88`
- `r.gwr/bufs.c`: `allocate_bufs@13`, `release_bufs@37`, `rotate_bufs@54`, `readrast@69`
- `r.gwr/estimate_bw.c`: `make_rand@20`, `init_rand@25`, `labs@32`, `make_rand@37`, `init_rand@42`
- `r.gwr/flag.c`: `flag_create@5`, `flag_destroy@39`, `flag_clear_all@48`
- `r.gwr/gwr.c`: `solvemat@14`
- `r.gwr/gwra.c`: `cmp_rc@20`, `cmp_pnts@30`, `avl_free_item@41`
- `r.gwr/main.c`: `main@32`
- `r.gwr/pavl.c`: `pavl_find@61`, `pavl_probe@84`, `pavl_insert@231`, `pavl_replace@242`, `pavl_delete@259`, `pavl_t_init@451`, `pavl_t_first@460`, `pavl_t_last@479`, `pavl_t_copy@556`, `pavl_t_next@569`, `pavl_t_prev@599`, `pavl_t_cur@627`, `pavl_t_replace@637`, `pavl_destroy@772`, `pavl_malloc@799`, `pavl_free@807`
- `r.gwr/rclist.c`: `rclist_init@5`, `rclist_add@12`, `rclist_drop@37`, `rclist_destroy@55`
- `r.gwr/weights.c`: `epanechnikov@15`, `bisquare@31`, `tricubic@48`, `gauss@67`, `set_wfn@85`, `calc_weights@101`
- `r.hand/r.hand.py`: `cleanup@134`, `check_addon_installed@147`, `run_r_watershed@158`, `set_hand_colors@204`, `set_hand_categories@220`, `run_stream_distance@233`, `run_r_lake@273`, `run_r_lake_series@304`, `generate_temp_raster_name@358`, `check_raster_exists@367`, `main@374`
- `r.hants/main.c`: `solvemat@41`, `main@114`
- `r.hazard.flood/r.hazard.flood.py`: `main@62`
- `r.histogram/r.histogram.py`: `create_temporary_raster@216`, `cleanup@223`, `lazy_import_py_modules@232`, `apply_style@245`, `strip_mapset@262`, `get_valid_color@267`, `check_region_raster_match@279`, `mask_is_active@291`, `prepare_histogram_raster@300`, `histogram_data@322`, `raster_colors@375`, `parse_dimensions@416`, `parse_axis_limits@429`, `scale_frequencies@442`, `get_background_color@450`, `draw_histogram@459`, `main@557`
- `r.houghtransform/hough.cpp`: `apply_hough_colors_to_map@61`
- `r.houghtransform/linesegmentsextractor.cpp`: `segmentLenght@20`, `checkBounds@27`
- `r.houghtransform/main.cpp`: `main@36`
- `r.hydro.flatten/r.hydro.flatten.py`: `cleanup@84`, `get_tmp_name@89`, `main@95`
- `r.hydrobasin/delineate_funcs.h`: `DELINEATE@62`, `init_up_stack@184`, `free_up_stack@190`, `push_up@197`, `pop_up@207`
- `r.hydrobasin/gettimeofday.c`: `gettimeofday@6`
- `r.hydrobasin/main.c`: `main@31`
- `r.hydrobasin/outlet_list.c`: `init_outlet_list@9`, `reset_outlet_list@18`, `free_outlet_list@23`, `add_outlet@35`, `read_outlets@51`
- `r.hydrobasin/raster_map.c`: `read_direction@12`, `write_watersheds@111`, `free_raster_map@134`
- `r.hydrodem/bseg.c`: `bseg_open@7`, `bseg_close@52`, `bseg_put@66`, `bseg_put_row@75`, `bseg_get@84`, `bseg_read_raster@93`, `bseg_write_raster@125`
- `r.hydrodem/close.c`: `close_map@6`
- `r.hydrodem/cseg.c`: `cseg_open@7`, `cseg_close@52`, `cseg_put@66`, `cseg_put_row@75`, `cseg_get@84`, `cseg_read_raster@93`, `cseg_write_raster@125`
- `r.hydrodem/do_astar.c`: `do_astar@19`, `heap_cmp@222`, `sift_up@233`, `heap_add@265`, `heap_drop@294`, `get_slope@345`
- `r.hydrodem/dseg.c`: `dseg_open@7`, `dseg_close@52`, `dseg_put@66`, `dseg_put_row@75`, `dseg_get@84`, `dseg_read_raster@93`, `dseg_write_raster@125`
- `r.hydrodem/hydro_con.c`: `is_flat@108`, `fill_sink@146`, `hydro_con@318`, `one_cell_extrema@765`
- `r.hydrodem/init_search.c`: `init_search@5`
- `r.hydrodem/load.c`: `ele_round@6`, `load_map@15`
- `r.hydrodem/main.c`: `main@52`
- `r.hydrodem/seg.c`: `seg_close@50`, `seg_put@57`, `seg_put_row@66`, `seg_get@75`, `seg_get_row@84`, `seg_flush@93`
- `r.hypso/r.hypso.py`: `main@56`, `findint@132`, `plotImage@145`
- `r.in.ahn.laz/r.in.ahn.laz.py`: `cleanup@127`, `create_unique_name@148`, `create_temporary_name@155`, `get_laz_tile_url@164`, `overlap_with_ahn@191`, `tiles_for_region@245`, `filter_tiles_by_vector@278`, `_download_laz_tile@417`, `patch_in_batches@439`, `extract_suffixes@535`, `run_script_on_tile@615`, `_process_tile_job@698`, `main@768`
- `r.in.ahn/r.in.ahn.py`: `cleanup@102`, `create_unique_name@120`, `create_temporary_name@127`, `get_tile_url@136`, `overlap_with_ahn@186`, `tiles_for_region@240`, `_import_tile@271`, `patch_in_batches@302`, `grass_version_at_least@421`, `import_product@439`, `main@678`
- `r.in.nasadem/r.in.nasadem.py`: `import_local_tile@179`, `download_tile@270`, `cleanup@312`, `createTMPlocation@331`, `main@359`
- `r.in.ogc/r.in.ogc.coverages/r.in.ogc.coverages.py`: `main@49`
- `r.in.srtm.region/r.in.srtm.region.py`: `import_local_tile@136`, `download_tile@181`, `cleanup@257`, `createTMPlocation@276`, `main@305`
- `r.in.ssurgo/r.in.ssurgo.py`: `_horizon_thickness_sql@238`, `_dominant_component_ctes@258`, `_depth_weighted_hz_cte@300`, `_slice_suffix@355`, `_slice_cte_name@365`, `_depth_sliced_hz_ctes@370`, `_horizon_slice_columns@397`, `_parse_depths@413`, `_import_duckdb@438`, `region_to_crs_bbox@450`, `region_to_crs_wkt@528`, `region_to_wgs84_decimal_degrees_bbox@536`, `region_to_wkt_wgs84@546`, `check_if_zipfile@553`, `connect_duckdb@606`, `hydrologic_soil_group_categories@621`, `hydrologic_soil_group_color_scheme@648`, `_ksat_color_scheme@674`, `ksat_color_scheme@703`, `ksat_color_scheme_3d@710`, `update_hydrologic_group@719`, `local_ssurgo_query@771`, `local_ssurgo_sqlite_query@941`, `_rasterize_and_style@1231`, `_ensure_numeric_column@1332`, `_rasterize_3d@1361`, `_parse_wkt_coordinates@1430`, `_wkt_to_geojson_geometry@1445`, `sda_ssurgo_query@1494`, `write_ssurgo_to_grass@1858`, `main@1939`
- `r.in.ssurgo/tests/conftest.py`: `ssurgo_module@43`, `SDAClient@104`, `SoilAggMethod@110`
- `r.in.usgs/r.in.usgs.py`: `get_cache_dir@183`, `get_current_mapset@217`, `map_exists@222`, `run_file_import@254`, `run_lidar_import@285`, `main@300`, `cleanup@1152`
- `r.in.vect/r.in.vect.py`: `cleanup@152`, `get_grass_crs_wkt@172`, `get_vector_crs_wkt@179`, `check_wkt_match@203`, `get_data_type@226`, `raster_labels@274`, `main@329`
- `r.in.wcs/r.in.wcs.py`: `main@502`
- `r.jpdf/main.c`: `findBins@24`, `main@42`
- `r.lake.series/r.lake.series.py`: `format_time@122`, `format_order@126`, `frange@130`, `check_maps_exist@140`, `remove_raster_maps@151`, `run_lake_task@156`, `_resolve_nprocs@177`, `main@194`
- `r.landscape.evol.old/r.landscape.evol.old.py`: `main@293`
- `r.landscape.evol/r.landscape.evol.py`: `main@235`, `landscapeEvol@320`, `climfile@913`, `samplePoints@949`
- `r.learn.ml/r.learn.ml.py`: `model_classifiers@425`, `save_training_data@605`, `load_training_data@627`, `save_model@662`, `load_model@668`, `extract_pixels@676`, `extract_points@790`, `predict@866`, `__predict_parallel2@987`, `specificity_score@1067`, `varimp_permutation@1090`, `__permute@1138`, `__parallel_fit@1175`, `cross_val_scores@1225`, `cleanup@1489`, `warn@1494`, `main@1503`
- `r.learn.ml2/r.learn.assembly/r.learn.assembly.py`: `cleanup@285`, `json_safe@291`, `restore_param_types@300`, `template_params@310`, `write_template@321`, `load_config@378`, `parse_final_entry@445`, `build_base_estimator@463`, `final_estimator_classes@496`, `resolve_final_estimator@517`, `final_estimator_defaults@533`, `build_final_estimator@539`, `build_ensemble@568`, `build_preprocessor@634`, `unsupported_sample_weight@680`, `unsupported_predict_proba@695`, `sklearn_version@710`, `cv_fit_params@719`, `main@731`
- `r.learn.ml2/r.learn.predict/r.learn.predict.py`: `string_to_rules@80`, `main@89`
- `r.learn.ml2/r.learn.report/r.learn.report.py`: `md_table@192`, `table_caption@215`, `info_callout@220`, `unwrap_estimator@234`, `_join_types@248`, `model_overview@259`, `infer_mode_from_preds@386`, `cv_performance@396`, `_cv_figure@517`, `_confusion_cmap@532`, `_build_cv_figure@542`, `classification_table@583`, `feature_importances@667`, `_importance_figure@712`, `_build_importance_figure@727`, `_feature_order@745`, `_categorical_columns@769`, `response_curves@788`, `_compute_pd@1035`, `_render_response_figure@1063`, `hyperparameter_search@1213`, `main@1256`
- `r.learn.ml2/r.learn.train/r.learn.train.py`: `cleanup@354`, `warn@360`, `wrap_named_step@368`, `process_hidden@383`, `process_param_grid@391`, `main@433`
- `r.learn.ml2/rlearnlib/raster.py`: `import_pandas@27`
- `r.learn.ml2/rlearnlib/utils.py`: `get_fullname@33`, `option_to_list@55`, `predefined_estimators@91`, `estimator_classes@274`, `estimator_family@340`, `check_class_weights@357`, `scoring_metrics@377`, `save_training_data@422`, `load_training_data@483`
- `r.lfp/direction.c`: `read_direction@19`, `free_raster_map@114`, `recode_encoding@120`
- `r.lfp/gettimeofday.c`: `gettimeofday@6`
- `r.lfp/lfp_funcs.h`: `init_up_stack@578`, `free_up_stack@584`, `push_up@591`, `pop_up@601`
- `r.lfp/main.c`: `main@38`
- `r.lfp/outlet_list.c`: `init_outlet_list@5`, `reset_outlet_list@20`, `free_outlet_list@25`, `add_outlet@52`
- `r.lfp/point_list.c`: `init_point_list@5`, `reset_point_list@12`, `free_point_list@17`, `add_point@30`, `add_point_xy@44`
- `r.local.relief/r.local.relief.py`: `cleanup@101`, `create_tmp_map_name@110`, `create_persistent_map_name@116`, `check_map_name@120`, `main@131`
- `r.manning/r.manning.py`: `get_lookup_table@143`, `parse_custom_rules@158`, `generate_recode_rules@184`, `recode_map@200`, `main@212`
- `r.manning/tests/r_manning_test.py`: `setup_nlcd@7`, `setup_worldcover@44`, `get_cell_value@80`, `test_nlcd_kalyanapu_medium@92`, `test_nlcd_kalyanapu_low@114`, `test_nlcd_kalyanapu_high@136`, `test_nlcd_hecras_medium@158`, `test_worldcover_medium@180`, `test_nlcd_kalyanapu_random@201`, `test_custom_rules_single_value@228`, `test_custom_rules_three_values@251`
- `r.mapcalc.tiled/r.mapcalc.tiled.py`: `main@144`
- `r.massmov/filters.c`: `gradx3@11`, `grady3@45`, `gradx2@78`, `grady2@122`, `lax@171`
- `r.massmov/general_f.c`: `G_alloc_matrix@15`, `G_alloc_imatrix@26`, `G_free_matrix@37`, `G_free_imatrix@45`, `check_rheol_par@53`, `t_frict@70`, `out_print@163`, `pearson@221`
- `r.massmov/main.c`: `main@70`
- `r.maxent.lambdas/r.maxent.lambdas.py`: `tiled_mapcalc@156`, `parse_alias@167`, `clamp_if_needed@200`, `parse_lambdas_row@209`, `main@278`
- `r.maxent.predict/r.maxent.predict.py`: `find_index_case_insensitive@149`, `cleanup@159`, `check_layers@167`, `create_temp_name@192`, `strip_mapset@197`, `java_functional@210`, `check_java_txtfile@230`, `main@269`
- `r.maxent.setup/r.maxent.setup.py`: `install_maxent@74`, `set_path_to_java@131`, `java_functional@173`, `check_java_txtfile@193`, `main@232`
- `r.maxent.train/r.maxent.train.py`: `find_index_case_insensitive@458`, `create_temporary_name@468`, `cleanup@474`, `repl_char@495`, `java_functional@505`, `check_java_txtfile@525`, `main@564`
- `r.mblend/r.mblend.py`: `getTemporaryIdentifier@76`, `cleanup@85`, `compute_d_max@92`, `main@104`
- `r.mcda.ahp/r.mcda.ahp.py`: `calculateWeight@55`, `calculateMap@71`, `Consistency@81`, `ReportLog@99`, `main@110`
- `r.mcda.electre/main.c`: `main@29`
- `r.mcda.input/r.mcda.input.py`: `parser_4eMka2_rule@57`, `parser_JAMM_rule@93`, `parser_mapcalc@97`, `clean_rules@106`, `patch_georules@121`, `main@153`
- `r.mcda.output/r.mcda.output.py`: `main@63`
- `r.mcda.promethee/main.c`: `main@32`
- `r.mcda.roughset/r.mcda.roughset.py`: `BuildFileISF@79`, `collect_attributes@142`, `collect_examples@162`, `FileToInfoSystem@181`, `UnionOfClasses@206`, `DownwardUnionsOfClasses@221`, `UpwardUnionsOfClasses@238`, `is_better@256`, `is_worst@264`, `DominatingSet@275`, `DominatedSet@294`, `LowerApproximation@313`, `UpperApproximation@332`, `Boundaries@351`, `AccuracyOfApproximation@368`, `QualityOfQpproximation@373`, `FindObjectCovered@382`, `Evaluate@399`, `FindBestCondition@416`, `Type_one_rule@430`, `Type_three_rule@449`, `Find_rules@468`, `Domlem@550`, `Print_rules@591`, `Parser_mapcalc@609`, `main@677`
- `r.mcda.topsis/r.mcda.topsis.py`: `standardizedNormalizedMatrix@59`, `idealPoints@77`, `worstPoints@92`, `idealPointDistance@107`, `worstPointDistance@127`, `relativeCloseness@146`, `main@154`
- `r.meb/r.meb.py`: `cleanup@141`, `create_unique_name@149`, `create_temporary_name@154`, `raster_exists@164`, `EB@173`, `main@213`
- `r.mess/r.mess.py`: `cleanup@163`, `raster_exists@170`, `create_unique_name@178`, `create_temporary_name@190`, `compute_ies@202`, `check_layer_type@230`, `create_reference_layer@259`, `recode_reference_vector@270`, `recode_reference_rasters@402`, `main@515`
- `r.mregression.series/r.mregression.series.py`: `get_val_or_null@72`, `fit@82`, `get_sample_names@118`, `main@255`
- `r.mwprecip/r.mwprecip.py`: `intrpolatePoints@263`, `destinationPointWGS@404`, `bearing@470`, `isTimeValid@488`, `print_message@493`, `randomWord@498`, `st@502`, `getFilesInFoldr@512`, `removeTemp@526`, `printTime@534`, `firstRun@556`, `dbConnGrass@632`, `dbConnPy@675`, `isAttributExist@706`, `isTableExist@717`, `removeLines@729`, `readRaingauge@736`, `isCurrSetT@836`, `isCurrSetP@869`, `getBaselDict@904`, `computeBaselinFromMode@926`, `computeBaselineFromTime@965`, `computeBaselineFromQuentile@1157`, `readBaselineFromText@1197`, `grassWork@1208`, `precipInterpolationCustom@1317`, `precipInterpolationDefault@1327`, `computePrecip@1371`, `makeTimeWin@1455`, `computeAlphaK@1685`, `main@1766`
- `r.neighborhoodmatrix/main.c`: `cmp_nbp@32`, `free_pavl_item@45`, `cmp_cells@52`, `main@57`
- `r.neighborhoodmatrix/pavl.c`: `pavl_find@61`, `pavl_probe@84`, `pavl_insert@230`, `pavl_replace@241`, `pavl_delete@258`, `pavl_t_init@450`, `pavl_t_first@459`, `pavl_t_last@478`, `pavl_t_copy@557`, `pavl_t_next@570`, `pavl_t_prev@600`, `pavl_t_cur@628`, `pavl_t_replace@638`, `pavl_destroy@773`, `pavl_malloc@800`, `pavl_free@809`
- `r.niche.similarity/r.niche.similarity.py`: `cleanup@85`, `create_unique_name@92`, `create_temporary_name@100`, `D_index@106`, `I_index@127`, `C_index@150`, `main@158`
- `r.noaa.atlas14/r.noaa.atlas14.py`: `http_get_text@329`, `http_download@335`, `parse_pfds_response@341`, `fetch_pfds_point@430`, `pfds_to_csv_text@459`, `_single_point_json_payload@492`, `_pfds_to_csv_rows_with_coords@503`, `_multi_point_csv_text@531`, `write_point_output@550`, `_reproject_lonlat_to_project@584`, `create_point_vector@622`, `discover_grid_archives@690`, `parse_grid_filename@717`, `filter_candidates@751`, `duration_to_hours@793`, `rescale_noaa_raster@801`, `_safe_extract_zip@852`, `import_zip_archive@866`, `build_raster_name@1002`, `write_manifest@1023`, `normalize_duration@1045`, `sanitize_name@1050`, `_parse_numeric_label@1056`, `_format_rp@1065`, `parse_coordinates@1073`, `region_center_lonlat@1087`, `run_point_mode@1121`, `resolve_archive_candidates@1165`, `run_grid_mode@1194`, `main@1290`
- `r.noaa.atlas14/testsuite/test_r_noaa_atlas14.py`: `_load_module@24`
- `r.northerness.easterness/r.northerness.easterness.py`: `main@38`
- `r.null.all/r.null.all.py`: `main@110`
- `r.object.activelearning/r.object.activelearning.py`: `load_data@107`, `write_result_file@147`, `update@168`, `write_update@201`, `write_updated_file@268`, `linear_scale@281`, `train@301`, `active_diversity_sample_selection@326`, `uncertainty_filter@356`, `diversity_filter@402`, `distance_to_closest@439`, `average_distance@462`, `learning@482`, `SVM_parameters@536`, `main@579`
- `r.object.activelearning/tests.py`: `silent_remove@15`
- `r.object.spatialautocor/r.object.spatialautocor.py`: `check_progs@65`, `get_nb_matrix@78`, `get_autocorrelation@107`, `main@165`
- `r.object.thickness/r.object.thickness.py`: `cleanup@151`, `create_unique_name@162`, `create_temporary_name@170`, `main@176`
- `r.out.3mf/r.out.3mf.py`: `_make_palette@148`, `_elev_color_idx@153`, `_colorgroup_xml@179`, `_vertices_xml@190`, `_triangles_xml@198`, `_model_xml@213`, `write_3mf@245`, `write_stl@256`, `_perim_indices@310`, `_inset_xy@331`, `build_mesh@340`, `_add_solid@464`, `_add_hollow@494`, `assign_colors@560`, `read_raster@577`, `main@614`
- `r.out.3mf/tests/conftest.py`: `dem_session@11`
- `r.out.3mf/tests/r_out_3mf_test.py`: `_max_vertex_z@12`, `test_export_creates_valid_3mf_package@18`, `test_normalize_flag_changes_z_scale@47`, `test_full_raster_flag@74`, `test_overwrite_protection@95`, `test_stl_output_is_binary_geometry@122`
- `r.out.kde/r.out.kde.py`: `cleanup@59`, `main@66`, `scale@137`
- `r.out.legend/r.out.legend.py`: `main@196`
- `r.out.maxent_swd/r.out.maxent_swd.py`: `cleanup@152`, `parse_bgr_input@163`, `parse_species_input@213`, `main@251`
- `r.out.ntv2/r.out.ntv2.py`: `cleanup@110`, `main@114`
- `r.patch.smooth/r.patch.smooth.py`: `cleanup@105`, `main@111`
- `r.pi/r.pi.corearea/func.c`: `valmap_output@3`, `find_borders_patch@110`, `find_borders@269`, `normal@288`, `get_cost_value@336`, `get_neighbors@464`
- `r.pi/r.pi.corearea/main.c`: `main@45`
- `r.pi/r.pi.corr.mw/bufs.c`: `allocate_bufs@13`, `rotate_bufs@32`
- `r.pi/r.pi.corr.mw/divr_cats.c`: `divr_cats@5`
- `r.pi/r.pi.corr.mw/gather.c`: `gather@11`
- `r.pi/r.pi.corr.mw/intr_cats.c`: `intr_cats@5`
- `r.pi/r.pi.corr.mw/main.c`: `main@32`
- `r.pi/r.pi.corr.mw/null_cats.c`: `null_cats@5`
- `r.pi/r.pi.corr.mw/readcell.c`: `readcell@7`
- `r.pi/r.pi.csr.mw/analysis.c`: `get_dist_matrix@57`, `get_n_smallest@78`, `perform_test@107`, `clark_evans@128`, `donnelly@194`
- `r.pi/r.pi.csr.mw/main.c`: `main@33`
- `r.pi/r.pi.energy.pr/main.c`: `main@39`
- `r.pi/r.pi.energy.pr/search.c`: `test_output@16`, `sort_frag@77`, `pick_dir@110`, `init_individuals@149`, `set_back@189`, `set_pixels@210`, `calculate_displacement@255`
- `r.pi/r.pi.energy/main.c`: `main@22`
- `r.pi/r.pi.energy/search.c`: `test_output@16`, `sort_frag@77`, `pick_dir@110`, `init_individuals@149`, `set_back@189`, `set_pixels@210`, `calculate_displacement@255`
- `r.pi/r.pi.enn.pr/func.c`: `dist@10`, `min_dist@22`, `get_dist_matrix@48`, `get_area@110`, `f_distance@115`, `f_area@161`
- `r.pi/r.pi.enn.pr/main.c`: `main@42`
- `r.pi/r.pi.enn/func.c`: `value@3`, `dist@11`, `min_dist@23`, `get_dist_matrix@48`, `get_max_index@114`, `get_nearest_indices@130`
- `r.pi/r.pi.enn/main.c`: `main@51`
- `r.pi/r.pi.enn/matrix.c`: `writeDistMatrixAndID@3`
- `r.pi/r.pi.enn/parser.c`: `parseToken@3`, `parseInput@44`
- `r.pi/r.pi.export/frag.c`: `writeFragments_DCELL@153`
- `r.pi/r.pi.export/main.c`: `main@36`
- `r.pi/r.pi.fnn/func.c`: `value@3`, `euclid_dist@11`, `dist@19`, `min_dist@123`, `get_dist_matrix@148`, `get_max_index@213`, `get_nearest_indices@228`
- `r.pi/r.pi.fnn/heap.c`: `exchange@6`, `upheap@14`, `downheap@24`, `heap_alloc@42`, `heap_free@47`, `heap_delete@52`, `heap_insert@64`, `heap_search@76`
- `r.pi/r.pi.fnn/main.c`: `main@51`
- `r.pi/r.pi.fnn/matrix.c`: `writeDistMatrixAndID@3`
- `r.pi/r.pi.fnn/parser.c`: `parseToken@3`, `parseInput@44`
- `r.pi/r.pi.graph.dec/func.c`: `dist@3`, `min_dist@15`, `nearest_points@45`, `min_dist_to_location@77`, `get_dist_matrix@101`, `get_nearest_neighbor@118`, `find_clusters@175`, `get_diameter@640`
- `r.pi/r.pi.graph.dec/main.c`: `main@79`
- `r.pi/r.pi.graph.pr/func.c`: `dist@3`, `min_dist@15`, `nearest_points@45`, `min_dist_to_location@77`, `get_dist_matrix@101`, `get_nearest_neighbor@118`, `find_clusters@175`, `get_diameter@634`
- `r.pi/r.pi.graph.pr/main.c`: `main@67`
- `r.pi/r.pi.graph.red/func.c`: `dist@3`, `min_dist@15`, `nearest_points@45`, `min_dist_to_location@77`, `get_dist_matrix@101`, `get_nearest_neighbor@118`, `find_clusters@175`, `get_diameter@634`
- `r.pi/r.pi.graph.red/main.c`: `main@81`
- `r.pi/r.pi.graph/draw.c`: `flood_fill@3`
- `r.pi/r.pi.graph/func.c`: `dist@3`, `min_dist@15`, `nearest_points@41`, `get_dist_matrix@92`, `get_nearest_neighbor@111`, `FindCluster@128`, `FindClusters@171`, `f_nearest_neighbor@194`, `f_relative_neighbor@208`, `f_gabriel@249`, `f_spanning_tree@290`, `f_connectance_index@368`, `f_gyration_radius@397`, `f_cohesion_index@432`, `f_percent_patches@469`, `f_percent_area@481`, `f_number_patches@501`, `f_number_links@511`, `f_mean_patch_size@534`, `f_largest_patch_size@553`, `get_diameter@575`, `f_largest_patch_diameter@600`, `f_graph_diameter_max@623`
- `r.pi/r.pi.graph/hull.c`: `is_less@3`, `concave@16`, `sort_vertices@28`, `convex_hull_cluster@86`, `convex_hull@219`
- `r.pi/r.pi.graph/main.c`: `main@64`
- `r.pi/r.pi.grow/func.c`: `find@59`
- `r.pi/r.pi.grow/main.c`: `main@33`
- `r.pi/r.pi.import/main.c`: `main@22`
- `r.pi/r.pi.import/parse.c`: `parse_line@3`
- `r.pi/r.pi.index/func.c`: `f_area@10`, `f_perim@25`, `f_shapeindex@47`, `f_borderindex@70`, `f_compactness@103`, `f_asymmetry@136`, `f_area_perim_ratio@185`, `f_frac_dim@208`, `dist@231`, `min_dist@243`, `f_nearest_dist@268`, `f_proximity@294`
- `r.pi/r.pi.index/main.c`: `main@48`
- `r.pi/r.pi.library/draw.c`: `swap@3`, `draw_point@11`
- `r.pi/r.pi.library/helpers.c`: `Round@3`, `Random@8`, `Randomf@15`, `print_buffer@20`, `print_d_buffer@45`, `print_array@58`, `print_fragments@68`, `print_map@83`
- `r.pi/r.pi.library/stat_method.c`: `average@3`, `variance@17`, `std_deviat@39`, `median@47`, `quicksort@86`, `mode@122`, `min@159`, `max@175`, `sum@191`, `linear@205`, `exponential@212`
- `r.pi/r.pi.lm/main.c`: `main@18`
- `r.pi/r.pi.neigh/func.c`: `dist@10`, `min_dist@22`, `get_dist_matrix@48`
- `r.pi/r.pi.neigh/main.c`: `main@34`
- `r.pi/r.pi.nlm.circ/list.c`: `list_init@5`, `list_count@19`, `list_patch@24`, `list_add@29`, `list_get@39`, `list_set@55`, `list_insert@66`, `list_remove@82`, `list_indexOf@94`
- `r.pi/r.pi.nlm.circ/main.c`: `print_buffer@19`, `print_list@42`, `plant@65`, `main@191`
- `r.pi/r.pi.nlm.stats/fractal.c`: `create_map@3`
- `r.pi/r.pi.nlm.stats/func.c`: `GetCell@3`, `SetCell@18`, `UpSample@52`, `MinMax@85`, `CutValues@105`, `FractalIter@194`
- `r.pi/r.pi.nlm.stats/main.c`: `main@51`
- `r.pi/r.pi.nlm.stats/method.c`: `f_area@3`, `f_perim@15`, `f_shapeindex@34`, `f_borderindex@54`, `f_compactness@84`, `f_asymmetry@114`, `f_area_perim_ratio@159`, `f_frac_dim@179`, `dist@199`, `min_dist@211`, `f_nearest_dist@237`
- `r.pi/r.pi.nlm/func.c`: `GetCell@3`, `SetCell@18`, `UpSample@52`, `MinMax@85`, `CutValues@105`, `FractalIter@194`
- `r.pi/r.pi.nlm/list.c`: `list_init@5`, `list_count@19`, `list_patch@24`, `list_add@29`, `list_get@39`, `list_set@55`, `list_insert@66`, `list_remove@82`, `list_remove_range@94`, `list_indexOf@111`, `list_shuffle@126`
- `r.pi/r.pi.nlm/main.c`: `main@19`
- `r.pi/r.pi.odc/compensation.c`: `none@3`, `odd_area@8`, `area_odd@15`, `odd_perim@22`, `perim_odd@37`
- `r.pi/r.pi.odc/main.c`: `main@49`
- `r.pi/r.pi.odc/voronoi.c`: `init_voronoi@13`, `delete_stride@40`, `delete_point@54`, `add_point@67`, `grow_step@153`, `expand_patch@224`, `expand_matrix@300`, `getNeighborCount@401`
- `r.pi/r.pi.prob.mw/analysis.c`: `perform_test@24`
- `r.pi/r.pi.prob.mw/frag.c`: `writeFragments_dist@121`
- `r.pi/r.pi.prob.mw/main.c`: `main@29`
- `r.pi/r.pi.prox/func.c`: `dist@10`, `min_dist@22`, `get_dist_matrix@48`, `f_proximity@68`, `f_modified_prox@93`, `f_neighborhood@121`
- `r.pi/r.pi.prox/main.c`: `main@46`
- `r.pi/r.pi.rectangle/main.c`: `main@33`
- `r.pi/r.pi.searchtime.mw/main.c`: `main@37`
- `r.pi/r.pi.searchtime.mw/search.c`: `init_individuals@19`, `set_back@60`, `set_pixels@78`, `calculate_displacement@123`, `indi_step@217`, `window_run@314`
- `r.pi/r.pi.searchtime.pr/main.c`: `main@38`
- `r.pi/r.pi.searchtime.pr/search.c`: `test_output@15`, `sort_frag@76`, `pick_dir@109`, `init_individuals@148`, `set_back@184`, `set_pixels@204`, `calculate_displacement@249`, `indi_step@344`
- `r.pi/r.pi.searchtime/main.c`: `main@37`
- `r.pi/r.pi.searchtime/search.c`: `test_output@15`, `sort_frag@76`, `pick_dir@109`, `init_individuals@148`, `set_back@184`, `set_pixels@204`, `calculate_displacement@249`
- `r.popgrowth/r.popgrowth.py`: `cleanup@137`, `main@156`
- `r.pops.spread/main.cpp`: `file_exists@72`, `file_exists_or_fatal_error@78`, `generate_name@85`, `treatment_date_from_string@111`, `seasonality_from_option@121`, `get_num_answers@126`, `read_names@135`, `all_infected@180`, `main@224`
- `r.pops.spread/pops-core/tests/test_date.cpp`: `test_years_by_month@43`, `test_last_day_of_step@57`, `test_from_string@95`, `test_add_days@122`, `test_subtract_days@140`, `main@158`
- `r.pops.spread/pops-core/tests/test_deterministic.cpp`: `test_with_cauchy_deterministic_kernel@34`, `test_with_exponential_deterministic_kernel@100`, `test_cauchy_distribution_functions@169`, `test_exponential_distribution_functions@206`, `main@243`
- `r.pops.spread/pops-core/tests/test_model.cpp`: `test_with_reduced_stochasticity@31`, `test_deterministic@135`, `test_deterministic_exponential@241`, `test_model_sei_deterministic@348`, `test_model_sei_deterministic_with_treatments@452`, `main@573`
- `r.pops.spread/pops-core/tests/test_mortality.cpp`: `main@45`
- `r.pops.spread/pops-core/tests/test_quarantine.cpp`: `test_quarantine@32`, `main@145`
- `r.pops.spread/pops-core/tests/test_raster.cpp`: `test_constructor_by_type@45`, `test_constructor_dimensions@52`, `test_initializer_and_output@68`, `test_equal_operator@77`, `test_not_equal_operator@87`, `test_plus_operator@97`, `test_multiply_in_place_operator@112`, `test_sqrt@129`, `test_diff_types_const@142`, `test_diff_types_modify@153`, `test_op_int@164`, `test_op_double@174`, `test_op_order@184`, `test_op_plus@198`, `test_op_times@228`, `test_op_minus@258`, `test_op_divide@290`, `test_times_scalar@322`, `test_index@346`, `test_non_owner@371`, `test_return_from_function@438`, `test_return_from_function_non_owner@455`, `main@479`
- `r.pops.spread/pops-core/tests/test_scheduling.cpp`: `test_schedule_spread_month@34`, `test_schedule_spread_days@87`, `test_schedule_action_yearly@135`, `test_schedule_action_end_of_year@153`, `test_schedule_action_nsteps@184`, `test_schedule_action_monthly@212`, `test_schedule_action_date@229`, `test_schedule_end_of_simulation@247`, `test_simulation_step_to_action_step@267`, `test_get_number_of_scheduled_actions@286`, `test_unit_enum_from_string@304`, `test_schedule_from_string@326`, `test_get_step_length@382`, `main@398`
- `r.pops.spread/pops-core/tests/test_simulation.cpp`: `print_vector@47`, `test_rotate_left_by_one@55`, `test_with_neighbor_kernel@67`, `test_with_reduced_stochasticity@120`, `test_with_sei@237`, `test_SI_versus_SEI0@363`, `test_calling_all_functions@450`, `main@489`
- `r.pops.spread/pops-core/tests/test_spread_rate.cpp`: `test_spread_rate@36`, `main@87`
- `r.pops.spread/pops-core/tests/test_statistics.cpp`: `test_sum@31`, `test_area@50`, `main@69`
- `r.pops.spread/pops-core/tests/test_treatments.cpp`: `test_application_ratio@34`, `test_application_all_inf@60`, `test_application_ratio_pesticide@87`, `test_application_all_inf_pesticide@141`, `test_combination@198`, `test_pesticide_temporal_overlap@266`, `test_steering@343`, `test_clear@412`, `test_treat_app_from_string@471`, `main@493`
- `r.prominence/main.c`: `main@27`
- `r.quantile.ref/main.c`: `cmp_dcell@33`, `bsearch_refidx@44`, `main@91`
- `r.random.walk/r.random.walk.py`: `cleanup@107`, `take_step@123`, `cell_visited@179`, `walker_is_stuck@191`, `find_new_path@201`, `avoid_boundary@227`, `random_walk@255`, `starting_position@334`, `out_of_bounds@346`, `run_parallel@356`, `get_chunks@382`, `open_file_limit@388`, `series_settings@402`, `main@421`
- `r.random.weight/r.random.weight.py`: `cleanup@105`, `tmpname@113`, `main@125`
- `r.recode.attr/r.recode.attr.py`: `get_delimiter@73`, `main@90`
- `r.regression.series/main.c`: `reg@48`, `build_method_list@109`, `find_method@128`, `main@141`
- `r.resamp.tps/cache.c`: `cache_get_r@6`, `cache_put_r@11`, `cache_get_s@16`, `cache_put_s@23`, `cache_destroy@64`, `cache_get@76`, `cache_put@81`
- `r.resamp.tps/flag.c`: `flag_create@5`, `flag_destroy@39`, `flag_clear_all@48`
- `r.resamp.tps/main.c`: `main@27`
- `r.resamp.tps/pavlrc.c`: `pavlrc_create@40`, `pavlrc_probe@84`, `pavlrc_insert@230`, `pavlrc_replace@241`, `pavlrc_delete@258`, `pavlrc_t_init@451`, `pavlrc_t_next@574`, `pavlrc_t_prev@604`, `pavlrc_t_cur@632`, `copy_error_recovery@657`, `pavlrc_destroy@778`, `pavlrc_malloc@803`, `pavlrc_free@811`
- `r.resamp.tps/rclist.c`: `rclist_init@5`, `rclist_add@12`, `rclist_drop@37`, `rclist_destroy@55`
- `r.resamp.tps/tps.c`: `solvemat@15`, `row_src2dst@88`, `col_src2dst@93`, `cmp_pnts@98`
- `r.richdem/librichdem/raster.py`: `rdarray_from_grass@13`, `rdarray_to_grass@52`
- `r.richdem/librichdem/vector.py`: `_flat_to_xy@25`, `_null_int@32`, `_null_float@37`, `_dep_row@42`, `depressions_to_grass@63`, `depressions_from_grass@203`, `update_water_vol@286`
- `r.richdem/r.richdem.breachdepressions/r.richdem.breachdepressions.py`: `main@32`
- `r.richdem/r.richdem.dephier/r.richdem.dephier.py`: `main@37`
- `r.richdem/r.richdem.filldepressions/r.richdem.filldepressions.py`: `main@32`
- `r.richdem/r.richdem.flowaccumulation/r.richdem.flowaccumulation.py`: `main@40`
- `r.richdem/r.richdem.fsm/r.richdem.fsm.py`: `main@43`
- `r.richdem/r.richdem.py`: `main@13`
- `r.richdem/r.richdem.resolveflats/r.richdem.resolveflats.py`: `main@21`
- `r.richdem/r.richdem.terrainattribute/r.richdem.terrainattribute.py`: `main@33`
- `r.rock.stability/r.rock.stability.py`: `main@104`
- `r.roughness.vector/r.roughness.vector.py`: `cleanup@129`, `main@143`
- `r.runoff/r.runoff.py`: `remove@131`, `mktemp@142`, `require_raster@149`, `want_upstream@154`, `main@167`
- `r.sample.category/r.sample.category.py`: `cleanup@78`, `escape_sql_column@85`, `strip_mapset@95`, `main@106`
- `r.scatterplot/main.c`: `open_raster@207`, `main@215`
- `r.scatterplot/vector_mask.c`: `VectorMask_destroy@57`, `VectorMask_point_in@72`
- `r.seasons/main.c`: `cmp_dbl_lo@33`, `cmp_dbl_hi@41`, `main@167`
- `r.series.boxplot/r.series.boxplot.py`: `create_unique_name@231`, `create_temporary_name@238`, `cleanup@245`, `strip_mapset@273`, `lazy_import_py_modules@283`, `apply_style@298`, `main@313`
- `r.series.decompose/r.series.decompose.py`: `get_time@80`, `_freq_to_name@92`, `_time_to_name@96`, `_generate_time@100`, `_generate_harmonics@123`, `_generate_const@164`, `generate_vars@170`, `_generate_sample_descr@179`, `regression@202`, `inverse_transform@211`, `main@227`
- `r.series.diversity/r.series.diversity.py`: `mapcalc@145`, `cleanup@156`, `CheckLayer@164`, `tmpname@172`, `main@182`
- `r.series.filter/r.series.filter.py`: `init_rasters@131`, `open_rasters@142`, `close_rasters@156`, `_filter_up@162`, `_filter@208`, `_non_zero@231`, `_fill_nulls@235`, `fitting_quality@246`, `optimize_params@259`, `_optimize_savgol@309`, `_optimize_median@333`, `filter@352`, `get_val_or_nan@378`, `_get_row_or_nan@388`, `main@398`
- `r.series.lwr/main.c`: `uniform@39`, `triangular@49`, `epanechnikov@62`, `quartic@75`, `tricube@91`, `cosine@107`, `solvemat@120`, `term@193`, `main@209`
- `r.shaded.pca/r.shaded.pca.py`: `cleanup@103`, `is_grass_7@114`, `create_tmp_map_name@120`, `run_r_shaded_relief@127`, `set_color_table@154`, `check_map_names@162`, `frange@175`, `main@182`
- `r.shalstab/r.shalstab.py`: `main@112`
- `r.sim.terrain/r.sim.terrain.py`: `main@420`, `cleanup@1937`
- `r.skyline/file.c`: `Create_file@23`
- `r.skyline/find_edges.c`: `find_edges@59`
- `r.skyline/find_horizon.c`: `Find_horizon@34`
- `r.skyline/list.c`: `List_first_horizon_quad1@43`, `List_first_horizon_quad2@66`, `List_first_horizon_quad3@84`, `List_first_horizon_quad4@102`, `List_delete_smallest_after@120`, `List_get_length@135`, `List_init@150`, `List_next_horizon@213`, `List_next_largest@220`, `List_next_smallest@227`, `List_prev_largest@234`, `List_prev_smallest@241`, `List_print_entry@248`, `List_print_entry_all@257`, `List_print_entry_no_elev@270`, `List_return_diff_from_azimuth@297`, `List_return_horizon_type@336`, `List_return_inclination@343`, `List_return_quad@350`
- `r.skyline/main.c`: `main@126`
- `r.skyline/raster_file.c`: `Allocate_raster_buf_with_null@23`, `Check_raster_outfile@50`, `Close_raster_file@67`, `Print_raster_buf@313`
- `r.skyview/r.skyview.py`: `cleanup@116`, `main@124`, `_get_horizon_maps@289`, `check_map_name@293`
- `r.slope.direction/r.slope.direction.py`: `cleanup@81`, `check_directions@94`, `main@158`
- `r.slopeunits/r.slopeunits.clean/r.slopeunits.clean.py`: `cleanup@89`, `clean_method_3@105`, `clean_small_areas@557`, `main@812`
- `r.slopeunits/r.slopeunits.create/r.slopeunits.create.py`: `cleanup@148`, `slope_units@164`, `export_as_vect@713`, `main@727`
- `r.slopeunits/r.slopeunits.metrics/r.slopeunits.metrics.py`: `cleanup@88`, `calculate_metrics@104`, `main@442`
- `r.slopeunits/r.slopeunits.optimize/r.slopeunits.optimize.py`: `cleanup@161`, `run_batch@185`, `calcola_loop@299`, `calcola_current@379`, `calculate_new_limits_caso_1@462`, `calculate_new_limits_caso_2@523`, `calculate_new_limits_caso_3@561`, `calculate_new_limits_caso_4@599`, `main@617`
- `r.smooth.seg/main.c`: `main@36`
- `r.soillossbare/r.soillossbare.py`: `main@480`
- `r.soils.rosetta/r.soils.rosetta.py`: `_load_backend@151`, `_make_api_backend@187`, `_ordered_inputs@233`, `_read_inputs@249`, `_write_output@273`, `main@286`
- `r.soils.rosetta/tests/conftest.py`: `session_for_module@11`, `session@23`
- `r.soils.rosetta/tests/test_r_soils_rosetta.py`: `_make_loam@22`, `_mean@29`, `test_ksat_mm_per_hour@33`, `test_ksat_cm_per_day_units@44`, `test_water_content_outputs@61`, `test_model_code_3_uses_bulk_density@79`, `test_null_propagates@98`, `test_no_output_is_fatal@114`, `test_water_content_requires_bulk_density@122`
- `r.soils.texture/main.c`: `main@71`, `ReadTriangle@260`, `reclassTexture@360`
- `r.stone/main.c`: `main@43`
- `r.stone/mmath.c`: `init_mmath_system@25`, `push@43`, `pop@48`, `mzero@53`, `mident@61`, `minit@71`, `vinit@76`, `mmul@86`, `mprint@105`, `pprint@121`, `mget@126`, `mput@134`, `translate@142`, `x_rotate@159`, `y_rotate@181`, `z_rotate@203`, `vmmul@225`, `rt@237`, `MulVectMat@255`
- `r.stone/random2.c`: `Uniform@22`, `SimpleUniform@33`, `Cauchy@39`, `Gaussian@45`, `Init_RNG@71`, `random_irpi@82`, `srandom_irpi@87`
- `r.stone/stone.c`: `runStone@23`, `DumpMatrixToRaster@348`, `RoundP3d@638`, `P3dDist2@645`, `Filter@661`, `MarkPath@723`, `WriteP3dToLog@778`, `RoundDouble@783`, `Pivot@989`
- `r.stone/utils.c`: `QUOTA@7`, `DEC_X@12`, `DEC_Y@17`, `POS_X@22`, `POS_Y@28`, `START_STOP@35`, `START_VEL@40`, `VELO@45`, `setVELO@50`, `COUNT@55`, `setCOUNT@61`, `MAX_QUOTA@66`, `setMAX_QUOTA@72`, `V_ELAS@77`, `H_ELAS@82`, `FRICT@87`, `pivIsValid@97`, `print_double_array@106`, `print_long_matrix@127`, `print_typeGeometry@143`, `print_typeParams@156`, `print_globalParams@212`, `print_runtimeParams@224`, `print_uniData@248`
- `r.stream.basins/basins_fill.c`: `fifo_insert@28`, `fifo_return_del@43`, `ram_add_outlets@71`, `seg_add_outlets@81`, `ram_fill_basins@98`, `seg_fill_basins@145`
- `r.stream.basins/basins_inputs.c`: `process_coors@6`, `process_vector@45`
- `r.stream.basins/io.c`: `ram_create_map@4`, `ram_reset_map@179`, `ram_release_map@289`, `seg_reset_map@509`, `seg_release_map@628`
- `r.stream.basins/main.c`: `main@30`
- `r.stream.channel/io.c`: `ram_create_map@4`, `ram_reset_map@179`, `ram_release_map@289`, `seg_reset_map@509`, `seg_release_map@628`
- `r.stream.channel/main.c`: `main@27`
- `r.stream.channel/stream_topology.c`: `get_distance@3`, `ram_trib_nums@18`, `ram_number_of_streams@61`, `seg_trib_nums@206`, `seg_number_of_streams@252`, `ram_find_contributing_cell@415`, `seg_find_contributing_cell@437`, `free_attributes@462`
- `r.stream.channel/stream_write.c`: `ram_calculate_cell@111`, `seg_calculate_cell@132`, `ram_calculate_drop@205`, `seg_calculate_drop@237`
- `r.stream.distance/distance_calc.c`: `fifo_insert@5`, `fifo_return_del@19`, `ram_fill_basins@242`, `seg_fill_basins@287`
- `r.stream.distance/distance_init.c`: `ram_prep_null_elevation@182`, `seg_prep_null_elevation@196`
- `r.stream.distance/io.c`: `ram_create_map@4`, `ram_reset_map@179`, `ram_release_map@289`, `seg_reset_map@509`, `seg_release_map@628`
- `r.stream.distance/main.c`: `main@30`
- `r.stream.order/io.c`: `ram_create_map@4`, `ram_reset_map@179`, `ram_release_map@289`, `seg_reset_map@509`, `seg_release_map@628`
- `r.stream.order/main.c`: `main@28`
- `r.stream.order/stream_init.c`: `stream_init@3`, `compare_inits@47`, `compare_outlets@52`, `stream_sample_map@57`
- `r.stream.order/stream_order.c`: `strahler@11`, `shreve@65`, `horton@118`, `hack@205`
- `r.stream.order/stream_raster_close.c`: `ram_close_raster_order@3`
- `r.stream.order/stream_topology.c`: `ram_number_of_tribs@3`, `ram_stream_topology@26`, `ram_stream_geometry@111`, `seg_number_of_tribs@202`, `seg_stream_topology@232`, `seg_stream_geometry@332`
- `r.stream.order/stream_vector.c`: `stream_add_table@182`
- `r.stream.segment/io.c`: `ram_create_map@4`, `ram_reset_map@179`, `ram_release_map@289`, `seg_reset_map@509`, `seg_release_map@628`
- `r.stream.segment/main.c`: `main@29`
- `r.stream.segment/stream_segment.c`: `calc_dir@5`, `calc_length@12`, `calc_drop@22`, `calc_stright@30`
- `r.stream.segment/stream_topology.c`: `get_distance@3`, `ram_trib_nums@18`, `seg_trib_nums@59`, `ram_number_of_streams@103`, `seg_number_of_streams@129`, `ram_find_contributing_cell@408`, `seg_find_contributing_cell@429`, `ram_fill_streams@453`, `seg_fill_streams@471`, `ram_identify_next_stream@489`, `seg_identify_next_stream@522`, `free_attributes@555`, `convert_border_dir@576`
- `r.stream.segment/stream_vector.c`: `create_sector_vector@3`, `create_segment_vector@221`
- `r.stream.slope/main.c`: `main@47`, `calculate_difference@267`, `calculate_gradient@285`, `calculate_max_curvature@312`, `calculate_min_curvature@368`
- `r.stream.snap/io.c`: `ram_create_map@4`, `ram_reset_map@179`, `ram_release_map@289`, `seg_reset_map@509`, `seg_release_map@628`
- `r.stream.snap/main.c`: `main@27`
- `r.stream.snap/points_io.c`: `read_points@3`, `write_points@65`
- `r.stream.snap/snap.c`: `create_distance_mask@5`
- `r.stream.stats/io.c`: `ram_create_map@4`, `ram_reset_map@179`, `ram_release_map@289`, `seg_reset_map@509`, `seg_release_map@628`
- `r.stream.stats/main.c`: `main@30`
- `r.stream.stats/stats_calculate.c`: `stats_linear_reg@3`, `stats@30`
- `r.stream.stats/stats_prepare.c`: `fifo_insert@5`, `fifo_return_del@20`, `ram_init_streams@31`, `seg_init_streams@100`, `ram_calculate_streams@176`, `seg_calculate_streams@251`, `ram_calculate_basins_area@337`, `ram_calculate_basins@375`, `seg_calculate_basins_area@398`, `seg_calculate_basins@439`
- `r.stream.stats/stats_print.c`: `print_stats@3`, `print_stats_total@91`, `print_stats_orders@115`
- `r.stream.variables/tests/conftest.py`: `variables@13`
- `r.stream.variables/tests/r_stream_variables_test.py`: `test_user_mapset_is_not_deleted@18`
- `r.subdayprecip.design/r.subdayprecip.design.py`: `coeff@58`, `main@124`
- `r.suitability.regions/r.suitability.regions.py`: `create_unique_name@188`, `create_temporary_name@196`, `cleanup@202`, `main@211`
- `r.sun.daily/r.sun.daily.py`: `cleanup@297`, `module_has_parameter@315`, `create_tmp_map_name@322`, `run_r_sun@329`, `set_color_table@410`, `set_time_stamp@417`, `format_order@424`, `check_daily_map_names@431`, `maps_sum@448`, `maps_avg@456`, `main@468`
- `r.sun.hourly/r.sun.hourly.py`: `cleanup@295`, `create_tmp_map_name@310`, `run_r_sun@315`, `set_color_table@430`, `set_time_stamp@437`, `format_time@441`, `check_time_map_names@445`, `frange1@478`, `frange2@485`, `format_grass_time@493`, `sum_maps@523`, `get_raster_from_strds@531`, `main@558`
- `r.sun.mp/dalloc.c`: `G_alloc_vector@39`, `G_alloc_matrix@57`, `G_alloc_fvector@81`, `G_alloc_fmatrix@99`, `G_free_vector@123`, `G_free_fvector@142`, `G_free_matrix@161`, `G_free_fmatrix@181`
- `r.sun.mp/main.c`: `printTimeDiff@133`, `distance@224`, `main@235`, `INPUT_part@867`, `OUTGR@1272`, `cube@1752`, `com_declin@2258`, `test@2273`
- `r.sun.mp/rsunlib.c`: `useCivilTime@42`, `setUseCivilTime@46`, `setAngularLossDenominator@53`, `useShadow@59`, `setUseShadow@63`, `useHorizonData@69`, `setUseHorizonData@73`, `getTimeOffset@79`, `setTimeOffset@83`, `getHorizonInterval@89`, `setHorizonInterval@93`, `com_sol_const@105`
- `r.surf.idw2/main.c`: `main@41`, `newpoint@203`
- `r.surf.idw2/read_cell.c`: `read_cell@8`
- `r.surf.nnbathy/r.surf.nnbathy.py`: `main@64`
- `r.surf.volcano/r.surf.volcano.py`: `remove_rast@97`, `main@102`
- `r.surf.volcano/tests/conftest.py`: `volcano_session@14`, `volcano@27`
- `r.surf.volcano/tests/r_surf_volcano_test.py`: `parse_key_value@15`, `test_gaussian_method_statistics@28`, `test_crater_depth_math@46`, `test_all_mathematical_methods@75`, `test_surface_roughness_flag@91`, `test_metadata_generation@111`, `test_overwrite_protection@126`
- `r.survey/r.survey.py`: `cleanup@168`, `general@216`, `iterate@423`, `init@469`, `compute@476`, `collectresults@997`, `main@1120`
- `r.terrain.texture/r.terrain.texture.py`: `cleanup@120`, `temp_map@132`, `parse_tiles@141`, `laplacian_matrix@155`, `categories@175`, `colors@218`, `string_to_rules@273`, `classification@284`, `main@315`
- `r.texture.tiled/r.texture.tiled.py`: `main@136`
- `r.threshold/r.threshold.py`: `main@49`
- `r.timeofconcentration/r.timeofconcentration.py`: `cleanup@128`, `tmp_rast@141`, `main@148`
- `r.to.vect.lines/r.to.vect.lines.py`: `main@71`
- `r.to.vect.tiled/r.to.vect.tiled.py`: `main@111`
- `r.tpi/r.tpi.py`: `cleanup@67`, `main@72`
- `r.traveltime/main.c`: `inflow@56`, `traveltime@117`, `ttime@155`, `main@248`
- `r.tri/r.tri.py`: `focal_expr@77`, `distance_from_centre@124`, `idw_weights@149`, `tile_shape@197`, `main@220`
- `r.univar2/r.univar_main.c`: `set_params@29`, `init_zones@94`, `main@136`, `open_raster@263`, `univar_stat_with_percentiles@278`
- `r.univar2/sort.c`: `downheap_int@21`, `downheap_float@44`, `downheap_double@68`, `heapsort_int@92`, `heapsort_float@113`, `heapsort_double@135`
- `r.univar2/stats.c`: `create_univar_stat_struct@24`, `free_univar_stat_struct@85`, `factorial@97`, `num_combinations@106`, `index_combinations@111`, `stats_extend@172`, `stats_general@203`, `compute_stats@238`, `print_cols_table@271`, `print_row@330`, `print_stats_table@388`
- `r.upflowlength/gettimeofday.c`: `gettimeofday@6`
- `r.upflowlength/main.c`: `main@35`
- `r.upflowlength/raster_io.c`: `read_direction@30`, `recode_encoding@135`, `nullify_raster_map@149`, `write_raster_map@161`, `free_raster_map@177`
- `r.valley.bottom/r.valley.bottom.py`: `cleanup@127`, `rand_id@138`, `cell_padding@158`, `focal_expr@182`, `elevation_percentile@228`, `calc_slope@270`, `flatness@292`, `prelim_flatness_valleys@324`, `prelim_flatness_ridges@368`, `valley_flatness@382`, `calc_mrvbf@415`, `combined_flatness@460`, `smooth_dem@485`, `refine@502`, `step_message@527`, `main@547`
- `r.vect.stats/r.vect.stats.py`: `main@49`
- `r.vector.ruggedness/r.vector.ruggedness.py`: `distance_from_centre@98`, `idw_weights@123`, `cleanup@143`, `create_tempname@148`, `main@157`
- `r.viewshed.cva/r.viewshed.cva.py`: `main@120`
- `r.viewshed.exposure/r.viewshed.exposure.py`: `cleanup@209`, `unset_mask@229`, `reset_mask@250`, `clean_temp@272`, `do_it_all@288`, `binary@472`, `solid_angle_reverse@501`, `distance_decay_reverse@647`, `fuzzy_viewshed_reverse@708`, `visual_magnitude_reverse@770`, `sample_raster_with_points@877`, `txt2numpy@970`, `main@1033`
- `r.viewshed.exposure/validation/validate_r_viewshed_exposure.py`: `run_test_A@23`, `run_test_A_no_viewshed@198`, `run_test_B@372`, `run_test_C@562`, `main@720`
- `r.vif/r.vif.py`: `prRed@133`, `prGreen@137`, `restore_mask_backup@146`, `cleanup@181`, `create_unique_name@189`, `tmpname@196`, `check_layer@202`, `read_data@210`, `compute_vif@276`, `compute_vif2@294`, `main@311`
- `r.vol.dem/chull.c`: `freeMem@123`, `MakeNullVertex@223`, `ReadVertices@242`, `Dump@268`, `Print@367`, `SubVec@483`, `DoubleTriangle@505`, `ConstructHull@569`, `AddOne@624`, `VolumeSign@679`, `Volumei@713`, `PrintPoint@747`, `MakeConeFace@761`, `MakeCcw@802`, `MakeNullEdge@838`, `MakeNullFace@855`, `MakeFace@874`, `CleanUp@917`, `CleanEdges@929`, `CleanFaces@968`, `CleanVertices@994`, `Collinear@1036`, `Consistency@1054`, `Convexity@1091`, `CheckEuler@1125`, `Checks@1148`, `PrintOut@1185`, `PrintVertices@1194`, `PrintEdges@1214`, `PrintFaces@1236`
- `r.vol.dem/main.c`: `isValue@161`, `isUnset@175`, `isMask@183`, `isNull@191`, `cut@228`, `adjust_zrange@256`, `check_zrange@263`, `check_topologies@348`, `interpolate_up@459`, `interpolate_down@573`, `count_3d_cells@772`, `output_ascii@813`, `output_ascii_points@856`, `output_ascii_hulls@940`, `output_vtk@1115`, `main@1153`
- `r.wateroutlet.lessmem/main.c`: `main@30`
- `r.wateroutlet.lessmem/over_cells.c`: `overland_cells@11`
- `r.width.funct/r.width.funct.py`: `main@49`, `plotImage@120`, `findint@137`
- `r.windfetch/r.windfetch.py`: `check_version@111`, `clean@117`, `point_fetch@121`, `main@181`
- `r.zonal.classes/r.zonal.classes.py`: `cleanup@115`, `main@127`

