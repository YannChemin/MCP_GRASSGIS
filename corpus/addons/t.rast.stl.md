# t.rast.stl

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/temporal`
> **Language**: make, python. Entry point: `t.rast.stl/t.rast.stl.py`.
> **Status**: local source; not necessarily published online.

STL decomposition (seasonal/trend/remainder) of time series of selected point

## Interface (from parser directives / C definitions)

Flags:

- `-r` Use robust (data-dependent) weighting in the STL fit (statsmodels STL robust=True).
- `-o` Add the ordinary least-squares (OLS) regression line (slope and R^2) to the trend panel.
- `-s` Add the robust Theil-Sen regression line (slope and Mann-Kendall p-value) to the trend panel.
- `-g` Add a shape-constrained (monotone) Generalized Additive Model trend curve (pyGAM) to the trend panel. Requires the 'pygam' package.
- `-b` Shade the 95% confidence band of the monotone GAM curve (only used together with -g).
- `-t` Show the trend-line statistics (slope, R^2, Mann-Kendall p-value, GAM net change) in the plot legend. They are always printed to the terminal regardless of this flag.
- `-y` When two datasets are plotted, force both to share the same y-axis range on each panel instead of giving 'strds2' its own (right) axis. Only meaningful with strds2; most useful when the two datasets are in comparable units.

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| strds |  |  |  |  |  |
| strds2 |  | no |  |  | Optional second strds. When given, it is decomposed and trend-fitted like 'strds', and both are drawn on the same panels with 'strds2' on a twin right y-axis (its scale may differ). Both datasets must share the same temporal type. |
| frequency | string | no |  |  | Pandas offset alias for the regular time axis the series is resampled onto, e.g. D (day), W (week), MS (month start), 16D (16 days). Required for absolute-time strds. |
| step | integer | no |  |  | Integer spacing of the regular axis for relative-time STRDS, in the dataset's own time unit. If omitted, the dataset granularity (from t.info) is used and the extent is taken from the data. Ignored for absolute-time STRDS (use 'frequency' instead). |
| interpolation | string | no |  | linear | Method passed to pandas Series.interpolate() to fill gaps after resampling. |
| order | integer | no |  |  | Order for the spline/polynomial interpolation methods (ignored otherwise). |
| period | integer | no |  |  | Number of observations per seasonal cycle (statsmodels STL 'period'). If not set, inferred from the resampled DatetimeIndex frequency. |
| seasonal | integer | no |  |  | Length of the seasonal LOESS smoother (statsmodels STL 'seasonal'). Must be an odd integer >= 7. If not set, inferred from data. |
| trend | integer | no |  |  | Length of the trend LOESS smoother (statsmodels STL 'trend'). Must be an odd integer. If not set, inferred from data. |
| low_pass | integer | no |  |  | Length of the low-pass LOESS smoother (statsmodels STL 'low_pass'). Must be an odd integer >= 3. Defaults to the smallest odd integer > period. |
| seasonal_degree | integer | no |  | 1 | Degree of the seasonal LOESS polynomial (statsmodels STL 'seasonal_deg'). Default is 1. |
| trend_degree | integer | no |  | 1 | Degree of the trend LOESS polynomial (statsmodels STL 'trend_deg'). Default is 1. |
| low_pass_degree | integer | no |  | 1 | Degree of the low-pass LOESS polynomial (statsmodels STL 'low_pass_deg'). Default is 1. |
| seasonal_jump | integer | no |  | 1 | Positive integer step the seasonal LOESS is evaluated at, interpolating in between (statsmodels STL 'seasonal_jump'). Higher is faster, less exact. Default is 1. |
| trend_jump | integer | no |  | 1 | Positive integer step the trend LOESS is evaluated at (statsmodels STL 'trend_jump'). Default is 1. |
| low_pass_jump | integer | no |  | 1 | Positive integer step the low-pass LOESS is evaluated at (statsmodels STL 'low_pass_jump'). Default is 1. |
| gam_direction | string | no |  | auto | Direction of the monotonicity constraint for the GAM trend curve. 'auto' picks increasing or decreasing from the sign of the Theil-Sen slope. |
| slope_unit | string | no |  | auto | Time unit the reported OLS/Theil-Sen slopes and the GAM net change are expressed per (value change per unit). 'auto' picks a readable calendar unit (day/week/month/year) from the series span for absolute-time data; 'step' keeps the value change per observation step (per frequency/step). For relative-time data only 'auto' and 'step' apply. |
| trend_trim | string | no |  | none | How much of each end of the trend component to drop before fitting the trend regression, expressed as a fraction of the STL trend-smoother window. See below for more details. |
| output |  | no |  |  | Output image file. The format is taken from the extension (e.g. .png, .pdf, .svg). If omitted, the plot is shown in an interactive window. |
| backend | string | no |  |  | Matplotlib rendering backend. WXAgg (default) opens an interactive window. Agg is non-interactive and used automatically when saving to a file. |
| csv |  | no |  |  | Optional CSV file with the observed, trend, seasonal and residual components per date. |
| vector |  | no |  |  | Optional name of a point vector layer to create at the selected location. |
| dpi | integer | no |  | 300 | Plot resolution in DPI. |
| plot_dimensions | string | no |  |  | Dimensions (width,height) of the figure in inches. |
| style | string | no |  |  | Matplotlib style sheet, see https://matplotlib.org/stable/gallery/style_sheets/style_sheets_reference.html |
| fontsize | double | no |  |  | Base font size of plot text. Defaults to the Matplotlib/style default. |
| line_width | double | no |  |  | Width of the series lines. Defaults to the Matplotlib default. |
| title | string | no |  |  | The title of the plot. If left empty, no title is drawn. |
| color | string | no |  |  | Color of the 'strds' series lines. Accepts a GRASS color name (e.g. 'blue'), an R:G:B triplet (e.g. '0:0:255'), or any matplotlib color such as a hex code ('#1f77b4') or 'tab:' name. The trend-regression lines for this dataset are drawn in a matching darker/lighter family. Defaults to the Matplotlib default. |
| color2 | string | no |  |  | Color of the 'strds2' series lines. Accepts a GRASS color name, an R:G:B triplet, or any matplotlib color (hex code or 'tab:' name). Used only when strds2 is given. Its trend-regression lines use a matching family. Defaults to the Matplotlib default. |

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

