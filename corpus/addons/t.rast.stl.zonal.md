# t.rast.stl.zonal

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/temporal`
> **Language**: make, python. Entry point: `t.rast.trend/t.rast.stl.zonal/t.rast.stl.zonal.py`.
> **Status**: local source; also in grass-addons (online).

STL decomposition (seasonal/trend/remainder) of a strds for every category of a classification raster or vector

## Interface (from parser directives / C definitions)

Flags:

- `-r` Use robust (data-dependent) weighting in the STL fit (statsmodels STL robust=True).
- `-s` Draw the robust Theil-Sen regression line on the Trend panel, in each category's own color. Its slope/Mann-Kendall p-value are always available via 'stats_output' regardless of this flag.
- `-d` Shade a band around each category's Observed series showing the spread of pixel values within it at each timestep: +/-1 standard deviation for the 'mean' statistic, or the interquartile range (25th-75th percentile) for the 'median' statistic. Only valid with 'statistic=mean'/'statistic=median'.
- `-i` Write an interactive Plotly HTML plot instead of a static image. 'output' must then end in '.html' (or be omitted, opening the plot in a browser tab instead). 'backend', 'dpi', 'plot_dimensions' and 'style' do not apply here and are ignored. Click a category's legend entry to highlight it (click more entries to highlight several; click them again to go back to all categories shown normally); drag across any panel to zoom into a time range (all panels zoom together, since 'plots' still chooses which ones are drawn).

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| strds |  |  |  |  |  |
| raster |  | no |  |  | CELL raster whose distinct cell values define the categories; each is sampled as its own zone. Mutually exclusive with 'map'. |
| map |  | no |  |  | Vector map whose features define the categories, grouped by 'column'. Mutually exclusive with 'raster'. |
| layer |  |  |  |  |  |
| column |  |  |  |  | Attribute column (of 'map', given 'layer') grouping features into categories; features sharing a value become one category, labelled with that value. Defaults to 'cat', i.e. one category per feature. Ignored when 'raster' is used. |
| categories | string | no | yes |  | Category value(s) or label(s) to restrict processing to (comma separated). Unset processes every distinct category found. |
| statistic | string | no |  | mean | Statistic used to summarize the pixels within each category at each timestep. 'mean', 'min' and 'max' use a single, cheap t.rast.univar call. 'median' and 'percentile' are more robust to outlier/contaminated pixels but require t.rast.univar's extended-statistics mode, which sorts all cell values in memory for each map; this is a real memory cost on very large rasters. |
| percentile_value | double | no |  |  | Percentile (0-100) summarizing the pixels within each category at each timestep. Only used when 'statistic' is 'percentile'. |
| frequency | string | no |  |  | Pandas offset alias for the regular time axis the series is resampled onto, e.g. D (day), W (week), MS (month start), 16D (16 days). Required for absolute-time strds. |
| step | integer | no |  |  | Integer spacing of the regular axis for relative-time STRDS, in the dataset's own time unit. If omitted, the dataset granularity (from t.info) is used and the extent is taken from the data. Ignored for absolute-time STRDS (use 'frequency' instead). |
| interpolation | string | no |  | linear | Method passed to pandas Series.interpolate() to fill gaps after resampling. |
| order | integer | no |  |  | Order for the spline/polynomial interpolation methods (ignored otherwise). |
| max_gap | integer | no |  |  | Longest run of consecutive missing steps on the regularized time axis that may be interpolated. A longer gap stops the module. Unset for no limit. |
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
| slope_unit | string | no |  | auto | Time unit the slopes reported in 'stats_output' are expressed per (value change per unit). 'auto' picks the largest of day/week/month/year that the series spans at least three times; 'step' keeps the value change per observation step (per frequency/step). For relative-time data, the calendar units apply only when the dataset's time unit is days, weeks, months or years; otherwise slopes are reported per step. |
| mk_test | string | no |  | kendall | Test used for the monotonic-trend p-value reported with the Theil-Sen slope in 'stats_output'. All options except 'kendall' correct for serial autocorrelation and require the 'pymannkendall' package. |
| trend_trim | string | no |  | none | How much of each end of the trend component to drop before fitting the trend regression, expressed as a fraction of the STL trend-smoother window. See below for more details. |
| breakpoints | string | no | yes |  | Date(s) (absolute-time strds) or time step(s) (relative-time strds) splitting the trend regression into separate segments, e.g. to report the slope before and after a known change rather than one slope that averages over it. Each value starts a new segment; the series' own start and end always count as the outer segment boundaries. Comma separated for multiple breakpoints. 'trend_trim' only trims the series' true start/end, not an interior breakpoint (which is not a LOESS edge). Combine with 'vlines' (same dates/steps) to also mark the breakpoints on the plot. |
| plots | string | no | yes | observed,trend,seasonal,residual | Which decomposition panels to draw, as a comma separated subset of observed, trend, seasonal and residual. Omitted panels are left out of the figure; at least one panel is required. The Theil-Sen trend line is only drawn when the trend panel is included. |
| colormap | string | no |  | tab10 | Matplotlib colormap assigning each category its own color. Falls back to sampling the continuous 'viridis' colormap once there are more categories than the chosen colormap has distinct colors. The reserved value 'raster' instead colors each category from the 'raster' option's own GRASS color table (read via r.what.color); only valid with 'raster' (not 'map'), and a category value with no color rule falls back to black. |
| style | string | no |  |  | Name of a built-in Matplotlib style (see https://matplotlib.org/stable/gallery/style_sheets/style_sheets_reference.html), or the path to a custom .mplstyle file (see https://matplotlib.org/stable/tutorials/introductory/customizing.html#defining-your-own-style). |
| fontsize | double | no |  |  | Base font size of plot text. Defaults to the Matplotlib/style default. |
| line_width | double | no |  |  | Width of the series lines. Defaults to the Matplotlib default. |
| title | string | no |  |  | The title of the plot. If left empty, no title is drawn. |
| min_pixels | integer | no |  |  | At timesteps where fewer than this many non-null pixels contributed to a category's statistic, the spread band (-d) is left out and interpolated like any other gap, instead of plotting it. A standard deviation or interquartile range estimated from very few pixels is unreliable and can spike far beyond the genuine spread, most visibly on near-total-cloud timesteps where only a handful of pixels survive. Only meaningful with -d. |
| seasonal_envelope | string | no |  |  | Draw a rolling envelope of the seasonal component (a centered window one seasonal period wide) on the Seasonal panel, showing how the seasonal amplitude changes over time. The value is the fraction trimmed from each end of the window before taking the envelope, e.g. '0.1' uses the 10th/90th percentile instead of the min/max, to avoid outliers dominating the envelope; '0' uses the plain min/max. Unset disables the envelope. |
| vlines | string | no | yes |  | Date(s) (absolute-time strds, e.g. '2019-08-15') or time step(s) (relative-time strds, integer) at which to draw a dashed vertical reference line across all panels, e.g. to mark a known event. Comma separated for multiple lines. |
| vlines_labels | string | no | yes |  | Optional label(s) for the 'vlines' dates, in the same order. When given, the number of labels must match the number of 'vlines' values. Shown rotated above the top panel. |
| output |  | no |  |  | Output image file. The format is taken from the extension (e.g. .png, .pdf, .svg; .html with '-i'). If omitted, the plot is shown in an interactive window (a browser tab with '-i'). |
| backend | string | no |  |  | Matplotlib rendering backend. WXAgg (default) opens an interactive window. Agg is non-interactive and used automatically when saving to a file. |
| dpi | integer | no |  | 300 | Plot resolution in DPI. |
| plot_dimensions | string | no |  |  | Dimensions (width,height) of the figure in inches. |
| stats_output |  | no |  |  | Writes the Theil-Sen/Mann-Kendall trend statistics (slope, tau, p-value) to this CSV file, one row per category (one row per 'breakpoints' segment too, when given). If omitted, these statistics are not written anywhere. |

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

