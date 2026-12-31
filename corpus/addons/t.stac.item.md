# t.stac.item

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/temporal`
> **Language**: make, python. Entry point: `t.stac/t.stac.item/t.stac.item.py`.
> **Status**: local source; also in grass-addons (online).

Downloads and imports data from a STAC API server.

## Interface (from parser directives / C definitions)

Flags:

- `-m` Collection Search Item Summary
- `-i` Item metadata
- `-a` Asset metadata
- `-d` Dowload and import assets
- `-p` Pretty print the JSON output

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| url | string | yes |  |  | STAC API Client URL |
| collection_id | string | yes | no |  | Collection Id. |
| request_method | string | no | no | POST | The HTTP method to use when making a request to the service. |
| settings |  | no |  |  | '-' for standard input |
| max_items | integer | no | no | 1000 | The maximum number of items to return from the search, even if there are more matching results. |
| limit | integer | no | no | 100 | A recommendation to the service as to the number of items to return per page of results. Defaults to 100. |
| ids | string | no | no |  | List of one or more Item ids to filter on. |
| bbox | double | no | yes |  | The bounding box of the request in WGS84 (example [-72.5,40.5,-72,41]). (default is current region) |
| intersects |  | no |  |  | Results filtered to only those intersecting the geometry. |
| datetime |  | no |  |  | Either a single datetime or datetime range used to filter results. |
| query |  | no |  |  | List or JSON of query parameters as per the STAC API query extension. |
| filter |  | no |  |  | JSON of query parameters as per the STAC API filter extension |
| asset_keys | string | no | yes |  | List of one or more asset keys to filter item downloads. |
| item_roles | string | no | yes |  | List of one or more item roles to filter by. |
| filter_lang | string | no | no |  | Language variant used in the filter body. If filter is a dictionary or not provided, defaults to cql2-json. If filter is a string, defaults to cql2-text. |
| sortby |  | no |  |  | A single field or list of fields to sort the response by |
| format | string | no | no | json | Output format |
| strds_output |  | no |  |  | Spatial Temporal Raster Dataset Registration File |
| items_vector | string | no | no |  | Name of vector containing STAC item boundaries and metadata. |
| method | string | no | no | nearest | Resampling method to use for reprojection (required if location projection not longlat) |
| resolution | string | no | no | estimated | Resolution of output raster map (default: estimated) |
| resolution_value | double | no | no |  | Resolution of output raster map (use with option resolution=value) |
| extent | string | no | no | input | Output raster map extent |

## Source map

- `t.rast.aggregate.seasons/t.rast.aggregate.seasons.py`: `cleanup@95`, `leap_year@111`, `main@136`
- `t.rast.boxplot/t.rast.boxplot.py`: `lazy_import_py_modules@250`, `apply_style@265`, `create_unique_name@280`, `create_temporary_name@292`, `cleanup@304`, `strip_mapset@325`, `get_rast_name_dates@338`, `get_valid_color@370`, `get_output_options@384`, `get_bx_width@414`, `bxp_stats@459`, `compute_notch@510`, `compute_outliers@529`, `set_axis@592`, `main@685`
- `t.rast.climatologies/t.rast.climatologies.py`: `main@95`
- `t.rast.import.netcdf/t.rast.import.netcdf.py`: `align_windows@252`, `legalize_name_string@325`, `get_time_dimensions@330`, `check_semantic_label_support@342`, `parse_semantic_label_conf@376`, `get_metadata@417`, `transform_bounding_box@497`, `check_projection_match@545`, `get_import_type@556`, `setup_temporal_filter@582`, `apply_temporal_filter@605`, `get_cf_time@622`, `get_acdd_time@650`, `get_end_time@661`, `read_data@676`, `create_vrt@741`, `parse_netcdf@829`, `run_modules@1055`, `main@1065`
- `t.rast.kappa/t.rast.kappa.py`: `_load_skll@90`, `_split_maps@100`, `_kappa_pixel@136`, `_kappa_skll@166`, `_kappa_grass@202`, `main@206`
- `t.rast.line/t.rast.line.py`: `create_temporary_name@238`, `cleanup@245`, `lazy_import_py_modules@265`, `apply_style@280`, `checkmask@295`, `get_valid_color@304`, `generate_random_color@318`, `get_rast_name_dates@330`, `check_integer@349`, `get_categories@371`, `line_stats@398`, `get_raster_colors@576`, `main@606`
- `t.rast.null/t.rast.null.py`: `main@65`
- `t.rast.out.xyz/t.rast.out.xyz.py`: `main@51`
- `t.rast.patch/t.rast.patch.py`: `main@78`
- `t.rast.trend/t.rast.stl.zonal/extract.py`: `validate_category_raster@38`, `validate_vector@60`, `shrink_region_to_raster@73`, `shrink_region_to_vector@89`, `vector_category_raster@121`, `discover_categories@241`, `filter_categories@284`, `extract_zonal_series_multi@319`
- `t.rast.trend/t.rast.stl.zonal/interactive.py`: `_rgba_string@172`, `_sen_line_segments@182`, `_format_stat_cell@228`, `_stats_sidebar_html@240`, `plot_interactive@338`
- `t.rast.trend/t.rast.stl.zonal/plot.py`: `category_colors@36`, `raster_category_colors@64`, `draw_sen_line@105`, `plot_result@138`
- `t.rast.trend/t.rast.stl.zonal/stats.py`: `trend_stats_rows@31`, `write_trend_stats_csv@60`, `_trend_stats_row@80`
- `t.rast.trend/t.rast.stl.zonal/t.rast.stl.zonal.py`: `cleanup@543`, `lazy_import_py_modules@558`, `lazy_import_plotly@627`, `validate_options@648`, `resolve_category_raster@762`, `main@805`
- `t.rast.trend/t.rast.stl/plot.py`: `grass_color_to_mpl@38`, `trend_color_family@77`, `lighten_color@104`, `draw_trend_lines@121`, `draw_trend_lines_for_dataset@239`, `plot_result@327`
- `t.rast.trend/t.rast.stl/t.rast.stl.py`: `cleanup@615`, `lazy_import_py_modules@625`, `validate_options@693`, `main@818`
- `t.rast.trend/trendlib/plotstyle.py`: `apply_style@35`, `parse_vlines@56`, `check_plot_numbers@102`, `parse_plot_dimensions@115`, `check_output_format@132`
- `t.rast.trend/trendlib/series.py`: `resolve_nprocs@45`, `coords_from_option@71`, `validate_zone@87`, `make_zone_raster@97`, `zone_bbox_center@137`, `validate_raster@153`, `make_raster_zone@163`, `raster_bbox_center@201`, `sampling_location@217`, `find_column@259`, `parse_zonal_token@275`, `extract_series@294`, `percentile_column_name@386`, `extract_zonal_series@401`, `sample_strds@533`, `build_series@579`, `parse_temporal_outliers@596`, `_find_excursions@622`, `detect_temporal_outliers@704`, `remove_temporal_outliers@747`, `resolve_relative_step@786`, `validate_frequency@819`, `gap_runs@844`, `longest_gap@857`, `_step_name@867`, `regularize@876`
- `t.rast.trend/trendlib/trend.py`: `gs_step@46`, `lazy_import_pygam@63`, `frequency_parts@83`, `infer_period@133`, `run_stl@212`, `effective_trend_window@263`, `effective_low_pass_window@290`, `clean_granularity@322`, `step_length_days@336`, `slope_unit_scale@396`, `resolve_calendar_unit@461`, `unit_label@495`, `step_label@515`, `format_slope@561`, `write_csv@585`, `trend_statistics@653`, `companion_csv_path@683`, `write_segments_csv@697`, `fit_gam@729`, `require_pymannkendall@809`, `mk_name@824`, `mann_kendall@835`, `fit_trend@868`, `write_point_vector@1022`, `validate_odd_window@1067`, `resolve_breakpoints@1091`, `build_segments@1149`, `format_segment_label@1166`, `warn_long_gap@1184`, `decompose_and_fit@1205`
- `t.rast.vi/t.rast.vi.py`: `check_temporal_exist@189`, `check_map_numbers@199`, `main@223`
- `t.rast.what.aggr/t.rast.what.aggr.py`: `return_value@156`, `main@190`
- `t.rast.whatcsv/t.rast.whatcsv.py`: `main@92`
- `t.stac/libstac/staclib.py`: `_import_tqdm@45`, `_import_pystac_mediatype@57`, `read_json_to_dict@69`, `encode_credentials@269`, `set_request_headers@274`, `estimate_download_size@311`, `generate_indentation@339`, `print_summary@344`, `print_json_to_stdout@363`, `print_list_attribute@385`, `print_attribute@395`, `print_basic_collection_info@404`, `collection_metadata@454`, `report_plain_asset_summary@495`, `region_to_wgs84_decimal_degrees_bbox@514`, `check_url_type@524`, `bbox_to_nodes@558`, `wgs84_bbox_to_boundary@573`, `safe_float_cast@617`, `polygon_centroid@625`, `_flatten_dict@649`, `create_vector_from_feature_collection@660`, `format_datetime@690`, `register_strds_from_items@700`, `fetch_items_with_pagination@724`, `create_metadata_vector@762`, `import_grass_raster@850`, `download_assets@877`
- `t.stac/t.stac.catalog/t.stac.catalog.py`: `add_sys_path@81`, `main@91`
- `t.stac/t.stac.collection/t.stac.collection.py`: `add_sys_path@89`, `main@99`
- `t.stac/t.stac.item/t.stac.item.py`: `add_sys_path@279`, `collect_item_assets@289`, `main@325`

