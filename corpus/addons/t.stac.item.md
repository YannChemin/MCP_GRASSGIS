# t.stac.item

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/temporal`
> **Language**: make, python. Entry point: `t.stac/t.stac.item/t.stac.item.py`.
> **Status**: local source; not necessarily published online.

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

- `t.rast.aggregate.seasons/t.rast.aggregate.seasons.py`: `cleanup@96`, `leap_year@112`, `main@137`
- `t.rast.boxplot/t.rast.boxplot.py`: `lazy_import_py_modules@250`, `apply_style@265`, `create_unique_name@280`, `create_temporary_name@292`, `cleanup@304`, `strip_mapset@325`, `get_rast_name_dates@338`, `get_valid_color@370`, `get_output_options@384`, `get_bx_width@414`, `bxp_stats@459`, `compute_notch@510`, `compute_outliers@529`, `set_axis@592`, `main@685`
- `t.rast.climatologies/t.rast.climatologies.py`: `main@96`
- `t.rast.import.netcdf/t.rast.import.netcdf.py`: `align_windows@252`, `legalize_name_string@325`, `get_time_dimensions@330`, `check_semantic_label_support@342`, `parse_semantic_label_conf@376`, `get_metadata@417`, `transform_bounding_box@497`, `check_projection_match@545`, `get_import_type@556`, `setup_temporal_filter@582`, `apply_temporal_filter@605`, `get_cf_time@622`, `get_acdd_time@650`, `get_end_time@661`, `read_data@676`, `create_vrt@741`, `parse_netcdf@829`, `run_modules@1055`, `main@1065`
- `t.rast.kappa/t.rast.kappa.py`: `_load_skll@90`, `_split_maps@100`, `_kappa_pixel@136`, `_kappa_skll@166`, `_kappa_grass@202`, `main@206`
- `t.rast.line/t.rast.line.py`: `create_temporary_name@238`, `cleanup@245`, `lazy_import_py_modules@265`, `apply_style@280`, `checkmask@295`, `get_valid_color@304`, `generate_random_color@318`, `get_rast_name_dates@330`, `check_integer@349`, `get_categories@371`, `line_stats@398`, `get_raster_colors@576`, `main@606`
- `t.rast.null/t.rast.null.py`: `main@65`
- `t.rast.out.xyz/t.rast.out.xyz.py`: `main@51`
- `t.rast.patch/t.rast.patch.py`: `main@78`
- `t.rast.stl/t.rast.stl.py`: `cleanup@408`, `lazy_import_py_modules@414`, `apply_style@480`, `lazy_import_pygam@495`, `coords_from_option@515`, `extract_series@531`, `build_series@624`, `resolve_relative_step@641`, `regularize@674`, `infer_period@776`, `run_stl@864`, `effective_trend_window@915`, `clean_granularity@954`, `step_length_days@968`, `slope_unit_scale@1025`, `resolve_calendar_unit@1090`, `unit_label@1124`, `step_label@1144`, `format_slope@1190`, `write_csv@1214`, `fit_gam@1229`, `fit_trend@1288`, `write_point_vector@1411`, `grass_color_to_mpl@1486`, `trend_color_family@1525`, `draw_trend_lines@1552`, `plot_result@1658`, `validate_odd_window@1872`, `validate_options@1888`, `decompose_and_fit@1984`, `main@2168`
- `t.rast.vi/t.rast.vi.py`: `check_temporal_exist@189`, `check_map_numbers@199`, `main@223`
- `t.rast.what.aggr/t.rast.what.aggr.py`: `return_value@156`, `main@190`
- `t.rast.whatcsv/t.rast.whatcsv.py`: `main@92`
- `t.stac/libstac/staclib.py`: `_import_tqdm@45`, `_import_pystac_mediatype@57`, `read_json_to_dict@69`, `encode_credentials@269`, `set_request_headers@274`, `estimate_download_size@311`, `generate_indentation@339`, `print_summary@344`, `print_json_to_stdout@363`, `print_list_attribute@385`, `print_attribute@395`, `print_basic_collection_info@404`, `collection_metadata@454`, `report_plain_asset_summary@495`, `region_to_wgs84_decimal_degrees_bbox@514`, `check_url_type@524`, `bbox_to_nodes@558`, `wgs84_bbox_to_boundary@573`, `safe_float_cast@617`, `polygon_centroid@625`, `_flatten_dict@649`, `create_vector_from_feature_collection@660`, `format_datetime@690`, `register_strds_from_items@700`, `fetch_items_with_pagination@724`, `create_metadata_vector@762`, `import_grass_raster@850`, `download_assets@877`
- `t.stac/t.stac.catalog/t.stac.catalog.py`: `add_sys_path@81`, `main@91`
- `t.stac/t.stac.collection/t.stac.collection.py`: `add_sys_path@89`, `main@99`
- `t.stac/t.stac.item/t.stac.item.py`: `add_sys_path@279`, `collect_item_assets@289`, `main@325`

