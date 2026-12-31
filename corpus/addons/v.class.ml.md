# v.class.ml

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/vector`
> **Language**: c, c++, make, python, shell. Entry point: `v.class.ml/v.class.ml.py`.
> **Status**: local source; also in grass-addons (online).

Classification of a vector maps based on the values in attribute tables

## Interface (from parser directives / C definitions)

Flags:

- `-e` Extract the training set from the vtraining map
- `-n` Export to numpy files
- `-f` Feature importances using extra trees algorithm
- `-b` Balance the training using the class with the minor number of data
- `-o` Optimize the training samples
- `-c` Classify the whole dataset
- `-r` Export the classify results to raster maps
- `-t` Test different classification methods
- `-v` add to test to compute the Bias variance
- `-x` add to test to compute extra parameters like: confusion matrix, ROC, PR
- `-d` Explore the SVC domain
- `-a` append the classification results

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| vector |  | yes |  |  | Name of input vector map |
| vtraining |  | no |  |  | Name of training vector map |
| vlayer | string | no | no |  | layer name or number to use for data |
| tlayer | string | no | no |  | layer number/name for the training layer |
| rlayer | string | no | no |  | layer number/name for the ML results |
| npy_data | string | no | no | data.npy | Data with statistics in npy format. |
| npy_cats | string | no | no | cats.npy | Numpy array with vector cats. |
| npy_cols | string | no | no | cols.npy | Numpy array with columns names. |
| npy_index | string | no | no | indx.npy | Boolean numpy array with training indexes. |
| npy_tdata | string | no | no | training_data.npy | training npy file with training set, default: training_data.npy |
| npy_tclasses | string | no | no | training_classes.npy | training npy file with the classes, default: training_classes.npy |
| npy_btdata | string | no | no | Xbt.npy | training npy file with training set, default: training_data.npy |
| npy_btclasses | string | no | no | Ybt.npy | training npy file with the classes, default: training_classes.npy |
| imp_csv | string | no | no | features_importances.csv | CSV file name with the feature importances rank using extra tree algorithms |
| imp_fig | string | no | no | features_importances.png | Figure file name with feature importances rank using extra tree algorithms |
| scalar | string | no | yes | with_mean,with_std | scaler method, center the data before scaling, if no, not scale at all |
| decomposition | string | no | no |  | choose a decomposition method (PCA, KernelPCA, ProbabilisticPCA, RandomizedPCA, FastICA, TruncatedSVD) and set the parameters using the / to separate the decomposition method from the parameters like: PCA/n_components=98 |
| n_training | integer | no | no |  | Number of random training per class to training the machine learning algorithms |
| pyclassifiers | string | no | no |  | a python file with classifiers |
| pyvar | string | no | no |  | name of the python variable that must be a list of dictionary |
| pyindx | string | no | no |  | specify the index or range of index of the classifiers that you want to use |
| pyindx_optimize | string | no | no |  | Index of the classifiers to optimize the training set |
| nan | string | no | yes | *_skewness:nanmean,*_kurtosis:nanmean | Column pattern:Value or Numpy funtion to use to substitute NaN values |
| inf | string | no | yes | *_skewness:nanmean,*_kurtosis:nanmean | Key:Value or Numpy funtion to use to substitute Inf values |
| neginf | string | no | yes |  | Key:Value or Numpy funtion to use to substitute neginf values |
| posinf | string | no | yes |  | Key:Value or Numpy funtion to use to substitute posinf values |
| csv_test_cls | string | no | no | test_classifiers.csv | csv file name with results of different machine learning scores |
| report_class | string | no | no | classification_report.txt | text file name with the report of different machine learning algorithms |
| svc_c_range | double | no | yes | 1e-2,1e-1,1e0,1e1,1e2,1e3,1e4,1e5,1e6,1e7,1e8 | C value range list to explore SVC domain |
| svc_gamma_range | double | no | yes | 1e-6,1e-5,1e-4,1e-3,1e-2,1e-1,1e0,1e1,1e2,1e3,1e4 | gamma value range list to explore SVC domain |
| svc_kernel_range | string | no | yes | linear,poly,rbf,sigmoid | kernel value range list to explore SVC domain |
| svc_poly_range | string | no | yes |  | polynomial order list to explore SVC domain |
| svc_n_jobs | integer | no | no | 1 | number of jobs to use during the domain exploration |
| svc_c | double | no | no |  | definitive C value |
| svc_gamma | double | no | no |  | definitive gamma value |
| svc_kernel | string | no | no | rbf | definitive kernel value. Available kernel are: 'linear', 'poly', 'rbf', 'sigmoid', 'precomputed' |
| svc_img | string | no | no | domain_%s.svg | filename pattern with the image of SVC parameter |
| rst_names | string | no | no | %s | filename pattern for raster |

## Source map

- `v.area.stats/areas.c`: `init_vals@8`, `read_areas@36`
- `v.area.stats/export.c`: `join@9`, `get_str_length@26`, `get_vals@38`, `export2csv@62`
- `v.area.stats/main.c`: `main@21`
- `v.area.stats/parse.c`: `parse_command_line@11`
- `v.area.weigh/v.area.weigh.py`: `cleanup@44`, `main@59`
- `v.boxplot/v.boxplot.py`: `lazy_import_py_modules@273`, `apply_style@289`, `get_valid_color@304`, `build_where@321`, `read_records@333`, `as_float@351`, `draw_boxplot@361`, `group_ranges@381`, `classify_outliers@405`, `outlier_rgb@454`, `write_map_outliers@469`, `main@567`
- `v.build.pg/v.build.pg.py`: `execute@57`, `main@76`
- `v.centerline/v.centerline.py`: `cleanup@64`, `main@85`
- `v.centerpoint/main.c`: `main@25`
- `v.centerpoint/points.c`: `d_ulp@9`
- `v.civil/road_base.py`: `azimut@20`, `aprox_coord@58`, `aprox_coord2@79`, `cloth_local@104`, `clotoide_get_a@122`, `bisecc@145`, `format_pk@173`, `write_objs@191`
- `v.civil/road_crosstools.py`: `write_objs@22`, `generate_ptsround@38`
- `v.civil/road_displ.py`: `write_objs@27`
- `v.civil/road_plant.py`: `time_func@19`
- `v.civil/road_road.py`: `time_func@29`
- `v.civil/road_tables.py`: `time_func@21`
- `v.civil/road_terr.py`: `get_rgb@24`, `get_side@32`
- `v.civil/road_topotools.py`: `time_func@30`
- `v.civil/v.civil.py`: `main@542`
- `v.class.ml/features.py`: `tocsv@21`, `importances@25`
- `v.class.ml/ml_functions.py`: `print_cols@56`, `print_test@66`, `accuracy@79`, `test_classifier@100`, `run_classifier@114`, `reduce_cls@125`, `balance_cls@133`, `balance@138`, `optimize_training@150`, `plot_bias_variance@192`, `plot_confusion_matrix@252`, `plot_pr@270`, `plot_ROC@283`, `bias_variance_analysis@300`, `extra_analysis@333`, `plot_extra@384`, `explorer_clsfiers@413`, `explorer_clsfiers_old@472`, `plot_grid@487`, `explore_SVC@523`
- `v.class.ml/npy2table.py`: `export2sqlite@22`, `export2onesqlite@40`, `create_tab@54`, `export_results@74`
- `v.class.ml/sqlite2npy.py`: `cpdata@21`, `save2npy@37`, `load_from_npy@121`
- `v.class.ml/test_rpc.py`: `add_points@13`
- `v.class.ml/training_extraction.py`: `update_lines@30`, `update_areas@46`, `find_lines@70`, `find_area@84`, `make_new_table@103`, `check_balance@125`, `extract_training_array@146`, `get_layer_num_name@152`, `extract_training@165`
- `v.class.ml/v.class.ml.py`: `load_decompositions@388`, `get_indexes@413`, `get_colors@428`, `convert@435`, `get_rules@446`, `find_special_cols@454`, `substitute@479`, `extract_classes@499`, `main@506`
- `v.class.mlR/v.class.mlR.py`: `cleanup@291`, `main@309`
- `v.class.mlpy/v.class.mlpy.py`: `addColumn@72`, `hasColumn@78`, `updateColumn@89`, `fromDbTableToSimpleTable@144`, `extractColumnWithClass@157`, `extractNthColumn@168`, `extractColumnWithCats@178`, `fatal_noAttributeTable@190`, `fatal_noEnoughColumns@194`, `fatal_noClassColumn@204`, `fatal_noRows@211`, `checkNcols@215`, `checkNrows@221`, `checkDbConnection@226`, `main@236`
- `v.clean.ogr/v.clean.ogr.py`: `cleanup@170`, `main@178`
- `v.colors2/v.colors2.py`: `cleanup@91`, `main@100`
- `v.concave.hull/v.concave.hull.py`: `cleanup@44`, `sortfile@52`, `main@72`
- `v.convert.all/v.convert.all.py`: `main@29`
- `v.convert/att.c`: `attributes@14`
- `v.convert/dist.c`: `ldist@7`
- `v.convert/main.c`: `main@27`
- `v.convert/old2new.c`: `old2new@10`
- `v.convert/read.c`: `read_line@211`, `read_att@236`
- `v.convert/type.c`: `dig_old_to_new_type@11`, `dig_new_to_old_type@37`
- `v.db.pyupdate/v.db.pyupdate.py`: `python_to_transaction@116`, `csv_loads@193`, `main@220`
- `v.delaunay3d/main.cpp`: `main@32`
- `v.delaunay3d/read.cpp`: `read_points@13`
- `v.delaunay3d/write.cpp`: `write_lines@13`
- `v.ellipse/ellipse.c`: `fitting_ellipse@51`
- `v.ellipse/main.c`: `main@27`
- `v.explode/v.explode.py`: `cleanup@66`, `main@78`
- `v.external.all/v.external.all.py`: `list_layers@39`, `make_links@47`, `main@62`
- `v.faultdirections/v.faultdirections.py`: `main@53`
- `v.feature.algebra/any.c`: `mkstring@38`, `init_any@55`, `setany@69`, `mkanyvar@92`, `anyfunc@105`
- `v.feature.algebra/list.c`: `listitem@49`, `listadd@69`, `listaddnth@110`, `listprep@141`, `listapp@160`, `listunlink@184`, `listunlinknth@213`, `listdel@244`, `listdelnth@263`, `listcnt@295`, `listdup@311`, `listsplit@334`, `listsplitnth@356`, `listjoin@378`, `listsort@399`, `listrev@431`, `listshuffle@447`, `listdelall@478`, `list2array@498`, `array2list@523`, `listforeach@544`, `listidx@560`, `listlast@582`, `listnth@596`, `listfind@615`, `listfinddatum@630`, `_listbsearch@641`, `listbsearch@675`, `listbsearchdatum@735`
- `v.feature.algebra/main.c`: `freesym@27`, `delsym@72`, `cmpsymname@77`, `cmpsymsym@88`, `symcpy@98`, `getsym@125`, `putsym@130`, `argapp@148`, `main@153`
- `v.feature.algebra/map.c`: `testmap@56`, `test2map@72`, `map_op_func_plus@84`, `find_maps@99`, `init_map@168`, `printmap@184`, `showmap@193`, `freemap@204`, `setmap@218`, `mkmapvar@239`, `mapfunc@254`, `mapop@289`
- `v.feature.algebra/number.c`: `init_num@61`, `shownum@84`, `setnum@94`, `mknumvar@108`, `numfunc@127`, `numop@172`, `mknum@207`
- `v.feature.algebra/plugin.c`: `register_function@15`, `init_plug@50`
- `v.feature.algebra/plugins/testmod.c`: `fname@11`, `proto@26`, `dltest@35`
- `v.feature.algebra/vector.c`: `init_vec@85`, `printvec@128`, `showvec@158`, `setpnt@171`, `mkpnt@198`, `mkpntvar@216`, `pntfunc@231`, `pntop@290`, `pntapp@316`, `v_copy@326`, `v_add@339`, `v_sub@359`, `v_abs@374`, `v_neg@389`, `_is_zero@405`, `v_eq@415`, `v_eq_epsilon@434`, `v_mul@452`, `v_div@467`, `v_val@486`, `v_unit@496`, `v_dot@516`, `v_cross@530`, `v_isortho@552`, `v_ispara@561`, `v_isacute@583`, `v_area@592`
- `v.feature.algebra/yylex.c`: `yylex@21`, `yyerror@106`
- `v.fixed.segmentpoints/v.fixed.segmentpoints.py`: `main@64`
- `v.flexure/testsuite/test_v_flexure.py`: `_gflex_ok@34`
- `v.flexure/v.flexure.py`: `get_points_xy@153`, `main@170`
- `v.greedycolors/main.c`: `cmp_an@32`, `cmp_int@64`, `first_available_clr@75`, `main@109`
- `v.greedycolors/prb.c`: `prb_find@62`, `prb_probe@85`, `prb_insert@227`, `prb_replace@238`, `prb_delete@255`, `prb_delete_first@490`, `prb_t_init@719`, `prb_t_first@728`, `prb_t_last@746`, `prb_t_find@766`, `prb_t_copy@821`, `prb_t_next@834`, `prb_t_prev@860`, `prb_t_cur@884`, `prb_t_replace@894`, `prb_destroy@1024`, `prb_malloc@1051`, `prb_free@1059`
- `v.gsflow.export/v.gsflow.export.py`: `get_columns_in_order@134`, `main@148`
- `v.gsflow.gravres/v.gsflow.gravres.py`: `main@79`
- `v.gsflow.grid/v.gsflow.grid.py`: `main@105`
- `v.gsflow.hruparams/v.gsflow.hruparams.py`: `create_iterator@109`, `main@120`
- `v.gsflow.mapdata/v.gsflow.mapdata.py`: `main@123`
- `v.gsflow.reaches/v.gsflow.reaches.py`: `main@191`
- `v.gsflow.segments/v.gsflow.segments.py`: `main@294`
- `v.habitat.dem/v.habitat.dem.py`: `main@120`
- `v.histogram/v.histogram.py`: `lazy_import_py_modules@169`, `apply_style@184`, `get_valid_color@199`, `main@213`
- `v.in.ags/tests/test_v_in_ags.py`: `_load_module@38`, `_network_ok@853`
- `v.in.ags/v.in.ags.py`: `cleanup@221`, `_fetch_raw@232`, `fetch_json@256`, `_read_varint@277`, `_zigzag@296`, `_decode_packed_sint64@305`, `_decode_packed_uint32@320`, `_parse_pbf_message@335`, `_split_by_lengths@387`, `_ring_is_ccw@407`, `_close_ring@421`, `_group_polygon_rings@435`, `_decode_esri_geometry@469`, `_decode_pbf_value@534`, `_pbf_to_geojson@564`, `normalize_url@662`, `get_service_info@678`, `_format_layer_list@696`, `_format_layer_info@722`, `list_layers@769`, `describe_layer@807`, `_apply_bbox@858`, `build_query_url@881`, `get_feature_count@938`, `fetch_features_page@961`, `fetch_all_features@1033`, `write_geojson@1143`, `main@1157`
- `v.in.csv/v.in.csv.py`: `get_current_crs@102`, `get_header_from_csv@111`, `names_to_sql_columns@125`, `get_tmp_file_name@153`, `main@165`
- `v.in.gbif/v.in.gbif.py`: `process_csv@64`, `main@151`
- `v.in.geopaparazzi/v.in.geopaparazzi.py`: `returnClear@62`, `returnAll@72`, `checkEle@78`, `checkForm@84`, `returnFormKeys@102`, `returnFormValues@120`, `importGeom@127`, `main@156`
- `v.in.gns/v.in.gns.py`: `main@45`
- `v.in.gps/v.in.gps.py`: `main@94`
- `v.in.natura2000/v.in.natura2000.py`: `main@122`
- `v.in.ogc/v.in.ogc.features/v.in.ogc.features.py`: `main@50`
- `v.in.osm/tests/conftest.py`: `lambert93_session@18`, `osm_setup@27`
- `v.in.osm/tests/v_in_osm_test.py`: `test_polygon_layer_is_imported_as_areas@8`, `test_line_layer_has_no_boundaries@26`, `test_data_are_reprojected_to_project_crs@41`, `test_override_flag_keeps_source_coordinates@51`, `test_polygon_layer_rejects_line_type@60`
- `v.in.ply/body.c`: `read_ascii_item@12`, `get_element_data_ascii@34`, `get_element_data_bigendian@79`, `get_element_data_littleendian@84`, `get_element_data@89`, `get_element_list_ascii@101`, `get_element_list_bigendian@146`, `get_element_list_littleendian@151`, `get_element_list@156`, `append_vertex@168`
- `v.in.ply/header.c`: `get_ply_datatype@9`, `add_element@31`, `add_property@64`, `add_comment@122`, `read_ply_header@137`
- `v.in.ply/main.c`: `main@29`
- `v.in.pygbif/v.in.pygbif.py`: `set_output_encoding@190`, `main@207`
- `v.in.redlist/v.in.redlist.py`: `main@68`
- `v.in.redwg/entity.c`: `getEntTypeName@54`, `write_line@191`, `is_low_level@310`
- `v.in.redwg/main.c`: `main@59`, `list_layers@232`, `import_object@261`
- `v.in.survey/v.in.survey.py`: `main@1922`
- `v.in.wfs2/v.in.wfs2.py`: `main@110`
- `v.isochrones/v.isochrones.py`: `cleanup@130`, `isocalc@202`, `main@273`
- `v.krige/v.krige.py`: `main@378`, `importR@491`
- `v.kriging/getval.c`: `get_region_pars@330`
- `v.kriging/main.c`: `main@33`
- `v.kriging/quantile.c`: `get_slot@24`, `get_quantile@35`, `get_slot_counts@40`, `initialize_bins@57`, `fill_bins@96`, `compare@120`, `sort_bins@132`, `compute_quantiles@145`, `quantile@185`
- `v.kriging/spatial_index.c`: `insert_rectangle@3`, `find_n_NNs@115`
- `v.kriging/stat.c`: `test_normality@3`
- `v.kriging/utils.c`: `cmpVals@5`, `triple@20`, `coord_diff@34`, `radius_hz_diff@55`, `squared_distance@64`, `zenith_angle@84`, `linear@270`, `exponential@279`, `spherical@288`, `gaussian@303`, `lag_number@316`, `optimize@327`, `geometric_anisotropy@457`, `LSM@495`, `set_function@510`, `set_gnuplot@541`, `plot_experimental_variogram@570`, `plot_var@711`, `new_vertical@1033`
- `v.kriging/utils_kriging.c`: `LMS_variogram@3`, `bivar_sill@106`, `sill@149`, `variogram_fction@220`, `result@564`, `find_center@621`, `adjacent_cell@633`, `compare_NN@832`, `trend@913`
- `v.kriging/utils_raster.c`: `open_layer@4`
- `v.kriging/utils_write.c`: `variogram_type@3`, `write2file_basics@21`, `write2file_vector@53`, `write2file_values@83`, `write2file_varSetsIntro@91`, `write2file_varSets@101`, `write2file_variogram_T@215`, `write_temporary2file@222`, `report_error@349`
- `v.label.sa/annealing.c`: `simulate_annealing@51`, `calc_label_overlap@147`, `do_label_overlap@185`
- `v.label.sa/font.c`: `font_exists@17`, `free_freetypecap@29`, `find_font_from_freetypecap@42`
- `v.label.sa/labels.c`: `labels_init@41`, `label_skyline@228`, `label_candidates@329`, `label_point_candidates@363`, `label_line_candidates@482`, `candidate_compare@760`, `label_avedist@841`, `label_flatness@882`, `label_pointover@981`, `label_candidate_overlap@1134`, `box_overlap@1220`, `box_overlap2@1244`
- `v.label.sa/main.c`: `main@26`, `print_label@183`
- `v.lidar.mcc/v.lidar.mcc.py`: `cleanup@102`, `main@114`
- `v.link.precip/v.link.precip.py`: `print_message@112`, `setFirstRun@117`, `firstConnect@126`, `nextConnect@160`, `setColor@171`, `createVect@182`, `run@227`, `isTimeValid@280`, `main@285`
- `v.mapcalc/v.mapcalc.py`: `main@460`
- `v.maxent.swd/v.maxent.swd.py`: `create_temporary_name@235`, `cleanup@241`, `thin_points@262`, `main@271`
- `v.median/tests/conftest.py`: `module_session@19`, `median@36`
- `v.median/tests/test_v_median.py`: `test_output_to_vector_map_matches_expected_median@15`, `test_stdout_output_prints_median@26`, `test_stdout_output_creates_no_map@32`, `test_overwrite_protection@37`, `test_even_point_count_averages_middle_values@44`
- `v.median/v.median.py`: `point_med@45`, `main@51`
- `v.mgwr/tests/test_v_mgwr.py`: `session@16`, `test_mgwr_results@40`
- `v.mgwr/v.mgwr.py`: `vector_columns@112`, `sql_identifier@125`, `sql_number@130`, `main@138`, `_safe_float@418`
- `v.mrmr/v.mrmr.py`: `cleanup@91`, `main@96`
- `v.multi2singlepart/v.multi2singlepart.py`: `create_temporary_name@52`, `cleanup@58`, `testdbcon@79`, `main@85`
- `v.neighborhoodmatrix/v.neighborhoodmatrix.py`: `cleanup@52`, `main@56`
- `v.net.curvedarcs/v.net.curvedarcs.py`: `cleanup@77`, `write_segmentdefs@89`, `write_segarcdefs@111`, `process_infile@122`, `main@149`
- `v.net.salesman.opt/evolution.c`: `ga_opt@41`, `init_tour@372`, `init_ga_1@386`, `init_ga_2@470`, `ga_rem_dupl_tours@531`, `ga_recombine2@889`, `ga_recombine@966`, `cmp_tour_cost@1002`
- `v.net.salesman.opt/main.c`: `cnode@48`, `tsp_list_append@54`, `main@73`, `cmp@702`
- `v.net.salesman.opt/optimize.c`: `wrap_into@8`, `wrap_towards@19`, `optimize_nbrs@31`, `opt_2opt@90`
- `v.net.salesman.opt/tour.c`: `add_city@8`, `build_tour@34`
- `v.nnstat/getval.c`: `get_col_values@5`
- `v.nnstat/main.c`: `main@23`
- `v.nnstat/mbb.c`: `Block@9`, `freeMem@19`, `make3DHull@65`, `MakeNullVertex@89`, `ReadVertices@108`, `write_coord_faces@134`, `DoubleTriangle@207`, `ConstructHull@262`, `AddOne@308`, `VolumeSign@356`, `MakeConeFace@388`, `MakeCcw@429`, `MakeNullEdge@465`, `MakeNullFace@482`, `MakeFace@501`, `CleanUp@544`, `CleanEdges@558`, `CleanFaces@599`, `CleanVertices@627`, `Collinear@671`, `convexHull3d@684`, `MBB@699`
- `v.nnstat/mbr.c`: `Rectangle@8`, `rightTurn@26`, `cmpPoints@41`, `convexHull@59`, `MBR@159`
- `v.nnstat/nearest_neighbour.c`: `nn_average_distance_expected@53`, `nn_results@68`, `nn_statistics@134`
- `v.nnstat/spatial_index.c`: `create_spatial_index@3`, `insert_rectangle@18`, `find_NNs@80`, `sum_NN@107`
- `v.nnstat/utils.c`: `triple@4`, `bearing@18`, `cmpVals@52`
- `v.out.gps/v.out.gps.py`: `cleanup@91`, `main@120`
- `v.out.ply/main.c`: `main@27`
- `v.out.png/v.out.png.py`: `main@67`
- `v.percolate/distance.c`: `initialiseDistanceMatrix@21`, `freeDistanceMatrix@36`, `computeDistanceMatrix@48`, `printDistanceMatrix@87`
- `v.percolate/edge_array.c`: `initialiseEdgeArray@28`, `copyEdgeArrayItem@76`, `printEdgeArrayWithNodeIndices@86`, `printEdgeArrayWithNodeCats@100`, `printEdgeArrayWithNodeNames@115`, `sortEdgeArray@130`, `shellSortEdgeArray@154`
- `v.percolate/file.c`: `Create_CSV@23`, `Create_file@158`
- `v.percolate/groups.c`: `allocateInitialGroupMembership@24`, `printNodesInAllGroups@65`, `printNodesInGroup@76`, `printNodePositionInGroupList@151`, `allocateInitialGroupSize@172`, `freeGroupSize@193`, `calculateGroupSize@200`, `incrementGroupSize@216`, `decrementGroupSize@225`, `addToGroupSize@234`, `subtractFromGroupSize@244`, `resetGroupSize@254`, `getGroupSize@263`, `printGroupSize@273`, `updateGroupSizes@286`, `allocateInitialGroupInfo@360`, `freeGroupInfo@391`
- `v.percolate/main.c`: `main@115`
- `v.percolate/node.c`: `constructNodeArray@23`, `setNodeMaxConnect@76`, `setNodeLastGroupConnected@86`
- `v.percolate/vector.c`: `read_input_vector@21`
- `v.photo.geometry/tests/conftest.py`: `tool@24`, `cap_records@33`, `raise_on_error@39`, `photo_dir@47`, `session@90`
- `v.photo.geometry/tests/v_photo_geometry_test.py`: `test_get_coords@16`, `test_get_coords_missing_gps@23`, `test_parse_datetime_subsecond@27`, `test_parse_datetime_plain@34`, `test_parse_datetime_missing@39`, `test_get_coords_sea_level_altitude@43`, `test_parse_datetime_mixed_offsets_sortable@48`, `test_compute_gsd_image_width_fallback@57`, `test_compute_gsd_missing_inputs@64`, `test_focal_length_missing@75`, `test_camera_details@79`, `test_camera_details_lens_id_fallback@86`, `test_orientation_dji_string_tags@91`, `test_orientation_unparseable_yaw_stays_missing@104`, `test_orientation_absent_defaults@110`, `test_sensor_size_focal_plane@117`, `test_sensor_size_override@125`, `test_sensor_size_scale_factor@133`, `test_sensor_size_unavailable@142`, `test_camera_serial@146`, `test_camera_serial_model_fallback@151`, `_track_image@155`, `test_headings_dual_camera_rig@167`, `test_headings_split_at_time_gap@180`, `test_headings_keep_recorded_yaw@203`, `_footprint_image@210`, `_flat_region@227`, `test_footprint_nadir_flat_dem@231`, `test_footprint_yaw_rotates@250`, `test_footprint_slope_asymmetry@262`, `test_flat_footprint_matches_raytrace_at_oblique_yaw@277`, `test_footprint_horizon_ray_rejected@300`, `test_catmull_rom_endpoints_and_density@308`, `test_is_grid_flight@316`, `_square@325`, `test_footprint_overlap_half@335`, `test_footprint_overlap_disjoint@339`, `test_footprint_overlap_identical@343`, `test_footprint_overlap_quarter@347`, `test_find_exiftool_missing@351`
- `v.photo.geometry/v.photo.geometry.py`: `find_exiftool@124`, `read_metadata@153`, `as_float@179`, `get_coords@187`, `parse_exif_datetime@201`, `get_camera_serial@230`, `group_by_camera@241`, `split_on_time_gaps@249`, `planar_distance@271`, `bearing@278`, `heading@293`, `circular_mean@302`, `compute_headings_from_gps@309`, `_estimate_segment_headings@324`, `get_focal_length@358`, `compute_sensor_size@370`, `compute_gsd@409`, `_open_ccw@427`, `polygon_area@439`, `_clip_polygon@448`, `footprint_overlap@484`, `_bbox@497`, `_bboxes_intersect@503`, `compute_overlaps@509`, `write_overlap@551`, `get_orientation@590`, `intersect_ray_dem@609`, `rotation_matrix_aircraft@650`, `make_footprint@678`, `make_footprint_basic@741`, `get_camera_details@789`, `get_photo_specs@798`, `build_attrs@882`, `validate_attrs@887`, `write_footprints@919`, `write_stations@949`, `catmull_rom_spline@973`, `is_grid_flight@1017`, `write_flight_path@1054`, `write_overlap_density@1107`
- `v.ply.rectify/v.ply.rectify.py`: `main@46`
- `v.profile.points/tests/conftest.py`: `module_session@35`, `profile@61`
- `v.profile.points/tests/test_v_profile_points.py`: `read_points@7`, `test_profile_from_coordinates@15`, `test_line_input_matches_coordinates@32`, `test_width_limits_selected_points@46`, `test_default_width_is_fraction_of_line_length@55`, `test_z_flag_starts_heights_at_zero@66`, `test_overwrite_protection@79`, `test_no_temporary_maps_left@93`
- `v.profile.points/v.profile.points.py`: `cleanup@95`, `create_tmp_map_name@102`, `main@108`
- `v.rast.bufferstats/v.rast.bufferstats.py`: `cleanup@168`, `unset_mask@190`, `reset_mask@196`, `align_current@202`, `random_name@232`, `is_number@257`, `raster_type@265`, `main@319`
- `v.rast.move/tests/conftest.py`: `line_dataset@54`
- `v.rast.move/tests/test_v_rast_move.py`: `test_displacement_result@9`, `test_null_options_accepted@31`, `test_nulls_as_zeros@44`, `test_nulls_fail@62`, `test_non_lines_ignored@76`
- `v.rast.move/v.rast.move.py`: `move_vector@62`, `main@162`
- `v.scatterplot/v.scatterplot.py`: `lazy_import_matplotlib@412`, `apply_style@431`, `get_valid_color@446`, `lazy_import_scipy@463`, `scatter_plot@479`, `density_scatter@512`, `confidence_ellipse@589`, `random_color@635`, `main@645`
- `v.sort.points/v.sort.points.py`: `num@45`, `main@55`
- `v.stats/imp_csv.py`: `getrow@120`, `getcols@137`, `gettablecols@146`, `update_cols@157`
- `v.stats/v.stats.py`: `main@157`
- `v.stats/vstats.py`: `get_shp_csv@13`, `get_zones@22`, `get_rst_csv@35`
- `v.strds.stats/v.strds.stats.py`: `main@104`
- `v.stream.inbasin/v.stream.inbasin.py`: `find_upstream_segments@110`, `main@117`
- `v.stream.network/v.stream.network.py`: `main@91`
- `v.stream.order/v.stream.order.py`: `traverse_graph_create_stream_order@153`, `traverse_network_create_graph@242`, `graph_to_vector@294`, `detect_compute_networks@393`, `main@582`
- `v.stream.profiler/v.stream.profiler.py`: `moving_average@134`, `lazy_import_matplotlib@156`, `main@171`
- `v.surf.icw/v.surf.icw.py`: `cleanup@135`, `main@144`
- `v.surf.mass/main.c`: `main@31`
- `v.surf.nnbathy/v.surf.nnbathy.py`: `main@83`
- `v.surf.rst.cv/tests/conftest.py`: `session@17`
- `v.surf.rst.cv/tests/v_surf_rst_cv_test.py`: `run_cv@11`, `run_cv_json@30`, `grid_result@36`, `test_json_structure@41`, `test_best_is_minimum@57`, `test_csv_output_file@64`, `test_determinism_across_nprocs@79`, `test_selected_smoothing_increases_with_noise@88`, `test_refine_at_least_as_good_as_grid@103`, `test_refine_boundary_warning@114`, `test_failed_combination_recorded@127`, `test_dmin_sweep_reports_sample_change@138`, `test_subsample_seeded_and_reproducible@145`, `test_scale_dependent_tension_reported@156`, `test_scalex_without_theta_rejected@165`
- `v.surf.rst.cv/v.surf.rst.cv.py`: `cleanup@254`, `tmp_map_name@318`, `parse_number_list@325`, `percentile@343`, `residual_metrics@357`, `extract_residuals@381`, `geometric_midpoint@516`, `refine_axis@520`, `refine_search@534`, `spatial_subsample@601`, `best_rows@696`, `format_value@704`, `result_columns@712`, `plain_output@739`, `csv_output@754`, `json_output@764`, `set_deviations_colors@775`, `compute_deviation_surfaces@812`, `emit_selection_warnings@844`, `main@887`
- `v.surf.tps/flag.c`: `flag_create@5`, `flag_destroy@39`, `flag_clear_all@48`
- `v.surf.tps/main.c`: `cmp_pnts@29`, `main@40`
- `v.surf.tps/rclist.c`: `rclist_init@5`, `rclist_add@12`, `rclist_drop@37`, `rclist_destroy@55`
- `v.surf.tps/tps.c`: `solvemat@15`, `cmp_rc@259`
- `v.tin.to.rast/v.tin.to.rast.py`: `cleanup@60`, `main@69`
- `v.to.rast.multi/v.to.rast.multi.py`: `check_columns@171`, `main@218`
- `v.transects/v.transects.py`: `tempmap@84`, `loadVector@101`, `get_transects_locs@162`, `get_transect_ends@195`, `dist_euclidean@237`, `dist_along_line@242`, `NR@249`, `writeTransects@257`, `writeQuads@290`, `writePoints@339`, `main@360`
- `v.vect.stats.multi/v.vect.stats.multi.py`: `main@140`
- `v.vol.idw/main.c`: `main@35`, `newpoint@293`
- `v.what.rast.label/v.what.rast.label.py`: `tmpname@79`, `cleanup@86`, `main@99`
- `v.what.rast.multi/v.what.rast.multi.py`: `strip_mapset@119`, `main@124`
- `v.what.spoly/v.what.spoly.py`: `cleanup@77`, `main@93`
- `v.what.strds.timestamp/v.what.strds.timestamp.py`: `sample_relative@97`, `sample_absolute@108`, `main@153`

