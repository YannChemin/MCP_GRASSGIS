# i.sentinel1.preproc

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/i.sentinel1.preproc`
> **Language**: c, make, python. Entry point: `i.sentinel1.preproc.py`.
> **Status**: local source; not necessarily published online.

Calibrates Sentinel-1 GRD to sigma0, beta0 or gamma0, removes thermal noise and geocodes it to the current GRASS region.

## Interface (from parser directives / C definitions)

Flags:

- `-d` Also write a dB map next to the linear map
- `-m` Write a validity mask (1 valid, 0 invalid)
- `-k` Keep temporary warped files

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input_dir | string | no | no |  | Local Sentinel-1 GRD .SAFE directory |
| item | string | no | no |  | Planetary Computer STAC item id from sentinel-1-grd |
| stac | string | no | no | https://planetarycomputer.microsoft.com/api/stac/v1 | STAC endpoint used with item= |
| polarisations | string | no | yes | vv,vh | Polarisation subset of vv,vh,hh,hv |
| output | string | yes | no |  | Prefix for output raster names |
| calibration | string | no | no | gamma0 | Calibration LUT to apply |
| noise | string | no | no | yes | Subtract thermal noise |
| border | integer | no | no | 0 | Set this many region-edge pixels to mask 0 |
| memory | integer | no | no | 2048 | Approximate memory budget for block processing in MB |
| nprocs | integer | no | no | 4 | Threads passed to GDAL warp |
| engine | string | no | no | auto | Calibration engine; auto prefers the C+OpenMP binary and falls back to the Python reference |
| profile | string | no | no | auto | OpenCL device profile; auto detects it from the device |
| opencl_device | integer | no | no |  | OpenCL device index as listed by s1calibrate --opencl-list |
| resolution | double | no | no |  | Expected region resolution in metres; must match the current region |
| metadata | string | no | no |  | Directory for the provenance JSON |
| orbit | string | no | no | none | auto takes the precise product when it exists, else restituted |
| orbit_dir | string | no | no |  | Default: a temporary directory removed at the end of the run |
| cache | string | no | no |  | Default: a temporary directory removed at the end of the run |

## Source map

- `i.sentinel1.preproc.py`: `_fatal@250`, `_region@254`, `_region_wkt@270`, `_overwrite@274`, `_source_time_from_manifest@281`, `_item_source@297`, `_safe_file@315`, `_safe_source@323`, `_source_window@372`, `_stage_asset@495`, `_mission_of@574`, `_fetch_orbit@591`, `_vsicurl@647`, `_block_side@654`, `_gcp_dataset@660`, `_find_calibrator@683`, `_run_calibrator@698`, `_write_calibrated@758`, `_warp@907`, `_import_raster@967`, `_stats@977`, `_timestamp@989`, `_border_mask@995`, `_metadata_path@1007`, `_process_polarisation@1024`, `main@1147`
- `sentinel1_core.py`: `_local@53`, `_children@57`, `_child@61`, `_child_text@68`, `_ints@75`, `_floats@79`, `_read_source@83`, `_normalise_grid@96`, `_resample_lut@131`, `_parse_calibration_root@139`, `_first_child_text@197`, `_parse_noise_root@210`, `parse_calibration@279`, `parse_noise@284`, `interp_lut@289`, `azimuth_lut@338`, `calibrate_block@364`, `to_db@413`, `validate_gcp_count@424`
- `sentinel1_orbit.py`: `_utc@88`, `parse_orbit_name@93`, `orbit_key_prefix@115`, `covers@126`, `select_orbit@140`, `_list_keys@164`, `_quote@189`, `find_orbit@196`, `_http_get@252`, `fetch_orbit@267`, `parse_state_vectors@299`
- `src/s1calibrate.c`: `die@136`, `xmalloc@142`, `xrealloc@151`, `int_push@160`, `dbl_push@169`, `text_reset@178`, `text_append@183`, `parse_ints@201`, `parse_doubles@222`, `reset_vector@243`, `copy_ints@258`, `copy_doubles@266`, `push_cal_row@274`, `push_range_row@297`, `push_az_row@317`, `all_equal@338`, `validate_increasing@351`, `interp1d@361`, `interp_ints@389`, `build_cal@400`, `build_noise@448`, `start_element@494`, `end_element@518`, `character_data@566`, `read_file@576`, `parse_xml@610`, `load_calibration@635`, `load_noise@643`, `find_interval@651`, `block_side@686`, `select_lut@705`, `fill_azimuth@720`, `cl_die@824`, `cl_check@830`, `now_seconds@837`, `cl_kernel_source@848`, `cl_profile_of@883`, `cl_enumerate@896`, `cl_list_devices@925`, `cl_put@1210`
- `tests/test_core.py`: `test_parse_calibration_shape_and_values@57`, `test_parse_noise_shape_and_values@66`, `test_parse_noise_resamples_different_pixel_grids@79`, `test_interp_lut_nodes_midpoint_and_clamp@89`, `test_azimuth_interpolates_and_defaults_to_one@107`, `test_calibrate_constant_dn_and_lut@117`, `test_noise_clipping_sets_mask_zero_and_floor@131`, `test_to_db_floor_and_positive@146`, `test_calibration_rejects_non_increasing_lines@155`, `test_gcp_count_gate@161`
- `tests/test_engines.py`: `_report_difference@105`, `_join@133`, `_calibration_xml@138`, `_noise_xml@156`, `scene@176`, `_binary@239`, `_has_opencl@253`, `_run@263`, `test_c_engine_matches_python_reference@298`, `test_opencl_engine_matches_c_engine@320`, `test_opencl_without_subtract_noise@349`, `test_forced_profile_is_rejected_when_the_device_cannot_honour_it@372`, `test_profile_requires_opencl@416`, `test_window_matches_the_same_region_of_the_whole_band@443`, `test_window_is_rejected_when_it_misses_the_band@495`, `test_outside_the_swath_is_nodata_and_noise_clipped_is_zero@521`, `test_the_db_expression_keeps_the_map_fcell@569`
- `tests/test_noise_formats.py`: `_noise_xml@46`, `_parse@85`, `test_the_pre_2018_format_is_accepted@89`, `test_both_formats_give_the_same_range_noise@95`, `test_the_real_lut_values_survive_parsing@104`, `test_the_old_format_has_no_azimuth_vectors@115`, `test_a_noise_xml_with_neither_element_is_refused@126`, `test_the_error_names_both_element_names@132`
- `tests/test_orbit.py`: `_listing@36`, `_osv@48`, `_eof@65`, `test_name_parsing_pulls_out_the_validity_window@80`, `test_a_name_that_is_not_an_orbit_file_is_refused@89`, `test_selection_takes_the_covering_file@94`, `test_selection_prefers_the_later_generation_when_both_cover@103`, `test_selection_honours_the_validity_margin@112`, `test_find_orbit_filters_by_mission@120`, `test_find_orbit_follows_a_truncated_listing@146`, `test_auto_prefers_restituted_for_a_recent_acquisition@160`, `test_auto_prefers_precise_for_an_old_acquisition@176`, `test_a_naive_sensing_time_is_refused@188`, `test_unknown_kind_is_refused@193`, `test_fetch_writes_the_file_and_reuses_the_cache@198`, `test_fetch_reports_a_download_failure_as_an_orbit_error@221`, `test_state_vectors_are_parsed@231`, `test_state_vectors_reject_a_file_with_no_records@242`, `test_state_vectors_reject_epochs_out_of_order@251`, `test_state_vectors_reject_an_implausible_orbit@256`, `test_the_public_bucket_is_still_anonymous@264`, `test_key_prefix_is_not_doubled@275`

## Documentation found in the project

<!-- source: i.sentinel1.preproc.html -->

## DESCRIPTION

*i.sentinel1.preproc* calibrates a Sentinel-1 GRD product to sigma0, beta0 or gamma0, removes thermal noise, geocodes the result to the current GRASS region and writes a validity mask. The input is either a local Sentinel-1 GRD `.SAFE` directory or a Planetary Computer `sentinel-1-grd` STAC item id. In item mode the module reads the measurement asset and the per-polarisation calibration and noise XML assets. The measurement is raw uint16 digital numbers with WGS84 ground control points and no CRS.

The output is a Float32 linear-power map, an optional dB map and an optional uint8 mask. Pixels outside the swath are nodata: NaN in the Float32 raster, 255 in the mask. A pixel at or below the thermal-noise floor is **not** nodata; it carries a real 0 in the linear map, the dB floor of -40 dB in the dB map, and 0 in the mask. The two cases are kept apart deliberately, because conflating them makes the mask useless: an earlier version wrote 0 for both and warped with `-srcnodata 0`, so every invalid pixel became nodata and the delivered mask contained the value 1 and nothing else.

## NOTES

The calibration LUT is interpolated bilinearly in source line and pixel coordinates and applied at the source pixel centre. The default `calibration=gamma0` uses the product's gamma LUT, which assumes the ellipsoid incidence angle. This is appropriate for the flat coastal AOIs that motivated the module. `noiseRangeLut` is a power in DN squared, not an amplitude. The module subtracts it directly from the squared digital number. The azimuth LUT is a dimensionless multiplier close to one, applied inside its swath window.

In item mode only the part of the swath the current region needs is read. An IW GRD band is about 250 km square, while a city-scale region is a few tens of kilometres across, so most of the band would otherwise be read, calibrated and discarded by the warp. On a 46 by 57 km area of interest the window came to 12 % of the band and the stage ran 4.8 times faster; the share is larger than the area ratio suggests, because a region is rotated with respect to the swath and its bounding box in source coordinates is wider than its area. The scene has no geotransform, only a grid of ground control points, so the window is found by fitting a second-order polynomial from longitude and latitude to source pixel and line over those points and evaluating it along the region's boundary, with 512 pixels of margin. The fit's own residual on the control points is checked; a scene whose geometry it cannot describe falls back to the whole band with a warning rather than returning a window in the wrong place. The window is reported by **--verbose** and recorded in the provenance JSON, and the calibration and noise LUTs are applied at absolute source coordinates, so a windowed product is identical to the same rectangle of a whole-band one.

By default the band is then read over `/vsicurl/`, which for a window of this size finishes well inside the signed URL's lifetime. **cache=** instead downloads each whole band to a directory of your choosing, which is what repeated runs over one scene, or an unreliable link, want; a file already present at the expected size is reused.

The geometry is the product's own GCP polynomial, warped with `gdalwarp -order 1` to the current region. The module does not use SNAP. It does not perform DEM-based radiometric terrain correction in this version, so it does not produce a layover or shadow mask. The Planetary Computer GRD item does not contain the product annotation or orbit state vectors. Its `schema-product-*` asset is the RFI annotation, not the product annotation. DEM terrain correction therefore requires a local `.SAFE` product or a separate orbit provider. The module writes temporary full-scene Float32 rasters for the exact calibration path. Use **-k** to keep them for inspection; otherwise they are removed.

## ENGINES

Three engines compute the same calibration. **engine=auto**, the default, prefers the compiled `s1calibrate` binary and falls back to the Python reference when it is absent. **engine=c**, **engine=opencl** and **engine=python** force one; a forced engine that is not available is a fatal error rather than a silent fallback, so a run stays reproducible.

| Engine   | Precision | Role                                                          |
|----------|-----------|---------------------------------------------------------------|
| `c`      | double    | the default: C with OpenMP over the scene blocks              |
| `opencl` | single    | the arithmetic on an OpenCL device, leaving the cores for I/O |
| `python` | double    | the numeric reference, about nine times slower                |

With **engine=opencl**, **profile** selects how data reaches the device: `auto` detects it, `cpu` allocates buffers in host memory, `igpu` maps transfers instead of copying them, and `dgpu` or `egpu` copy explicitly. A profile the device cannot honour is refused. **opencl_device** takes an index from `s1calibrate --opencl-list`, and `S1CAL_OPENCL_PROFILE=1` reports the transfer and kernel time. The OpenCL engine is not a faster engine for a single scene. The stage is bound by GDAL reading the measurement band and writing the Float32 result, so on a 144 million pixel scene both engines take about 0.8 s while the arithmetic is 0.15 s of it. What the OpenCL path changes is CPU occupancy, about 180 % against 720 %, which matters when several scenes are processed concurrently. Because the kernel works in single precision, the two engines agree to about 6e-8 relative over the signal range but not exactly. Gamma0 is `max(DN² - noise, 0) / gamma²`, and at the noise floor that subtraction cancels, so a last-bit difference in the noise term becomes a large relative difference in a very small result. On a 144 million pixel scene one mask pixel differed. The provenance JSON records `engine`, `device` and `precision` so a product can be traced to the engine that produced it.

## ORBIT STATE VECTORS

A Planetary Computer `sentinel-1-grd` item carries ground control points but no orbit state vectors: its `schema-product-*` asset is the RFI annotation, not the product annotation. **orbit=** fetches the official ESA auxiliary orbit file for the scene from the public `s1-orbits` bucket, over anonymous HTTPS with no account or token.

**precise**  
`AUX_POEORB`, centimetre accuracy, published about 20 days after acquisition.

**restituted**  
`AUX_RESORB`, decimetre accuracy, published within hours.

**auto**  
the precise product when the acquisition is old enough for one to exist, and the restituted product otherwise.

**none**  
the default; no orbit is fetched.

**orbit_dir=** keeps the files, which are about 4.5 MB each; a file already present is reused. The file name, product type, validity window, state-vector count and absolute orbit number go into the provenance JSON.

The vectors are **recorded, not used**. This module calibrates against the ellipsoid, and the provenance says so. They are fetched so that terrain correction can be built on them: a local incidence angle, and a layover and shadow mask, all need the radar look vector, which needs the state vectors. A fetch that fails is a warning rather than an error, because no output of this module depends on it.

**orbit=** applies to **item=** mode. A local SAFE product carries its own product annotation, with state vectors in it, so ESA's auxiliary file is the wrong source there.

## EXAMPLES

Calibrate one Planetary Computer item over the current region and write dB maps and masks:

<div class="code">

    g.region raster=aoi res=10
    i.sentinel1.preproc item=S1A_IW_GRDH_1SDV_20240427T021605_20240427T021630_053413_067E8F_7C1D \
        output=s1_20240427 calibration=gamma0 -d -m

</div>

Calibrate a local SAFE product:

<div class="code">

    i.sentinel1.preproc input_dir=/data/S1A_IW_GRDH_1SDV_20240427T021605_20240427T021630_053413_067E8F_7C1D.SAFE \
        output=s1_20240427 polarisations=vv,vh -d -m

</div>

Run the arithmetic on an OpenCL device and report the transfer and kernel time:

<div class="code">

    s1calibrate --opencl-list
    S1CAL_OPENCL_PROFILE=1 i.sentinel1.preproc item=S1A_IW_GRDH_1SDV_20240427T021605_20240427T021630_053413_067E8F_7C1D \
        output=s1_20240427 engine=opencl opencl_device=0 -d -m

</div>

## OUTPUT

For `output=s1_20240427`, `polarisations=vv` and `calibration=gamma0`:

`s1_20240427_vv_gamma0_linear`  
linear gamma0 power

`s1_20240427_vv_gamma0_dB`  
dB gamma0, written with **-d**

`s1_20240427_vv_gamma0_mask`  
1 valid, 0 at or below the noise floor, 255 (nodata) outside the swath; written with **-m**

`s1_20240427_group`  
group containing all polarisation maps

A JSON provenance record is written under `cell_misc/` or under the directory given with `metadata=`.

## REQUIREMENTS

GRASS GIS 8.4 or later, GDAL with GCP support, Python 3 with `numpy`, `rasterio`, `pystac-client`, `planetary-computer` and `requests` for item mode. The compiled engine needs GDAL, expat and OpenMP development files. **engine=opencl** additionally needs an OpenCL implementation at build time and a device at run time; without them the module still works through the C or Python engines.

## SEE ALSO

*[i.group](i.group.html)*, *[r.import](r.import.html)*, *[r.in.gdal](r.in.gdal.html)*

## AUTHOR

Yann Chemin

<!-- source: i.sentinel1.preproc.md -->

## DESCRIPTION

*i.sentinel1.preproc* calibrates a Sentinel-1 GRD product to sigma0, beta0 or
gamma0, removes thermal noise, geocodes the result to the current GRASS region
and writes a validity mask.

The input is either a local Sentinel-1 GRD `.SAFE` directory or a Planetary
Computer `sentinel-1-grd` STAC item id. In item mode the module reads the
measurement asset and the per-polarisation calibration and noise XML assets.
The measurement is raw uint16 digital numbers with WGS84 ground control points
and no CRS.

The output is a Float32 linear-power map, an optional dB map and an optional
uint8 mask. Pixels outside the swath are nodata: NaN in the Float32 raster, 255
in the mask. A pixel at or below the thermal-noise floor is **not** nodata; it
carries a real 0 in the linear map, the dB floor of -40 dB in the dB map, and 0
in the mask. The two cases are kept apart deliberately, because conflating them
makes the mask useless: an earlier version wrote 0 for both and warped with
`-srcnodata 0`, so every invalid pixel became nodata and the delivered mask
contained the value 1 and nothing else.

## NOTES

The calibration LUT is interpolated bilinearly in source line and pixel
coordinates and applied at the source pixel centre. The default
**calibration=gamma0** uses the product's gamma LUT, which assumes the
ellipsoid incidence angle. This is appropriate for the flat coastal AOIs that
motivated the module.

`noiseRangeLut` is a power in DN squared, not an amplitude. The module
subtracts it directly from the squared digital number. The azimuth LUT is a
dimensionless multiplier close to one, applied inside its swath window.

In item mode only the part of the swath the current region needs is read. An
IW GRD band is about 250 km square, while a city-scale region is a few tens of
kilometres across, so most of the band would otherwise be read, calibrated and
discarded by the warp. On a 46 by 57 km area of interest the window came to
12 % of the band and the stage ran 4.8 times faster; the share is larger than
the area ratio suggests, because a region is rotated with respect to the swath
and its bounding box in source coordinates is wider than its area. The scene has no
geotransform, only a grid of ground control points, so the window is found by
fitting a second-order polynomial from longitude and latitude to source pixel
and line over those points and evaluating it along the region's boundary, with
512 pixels of margin. The fit's own residual on the control points is checked;
a scene whose geometry it cannot describe falls back to the whole band with a
warning rather than returning a window in the wrong place. The window is
reported by **--verbose** and recorded in the provenance JSON, and the
calibration and noise LUTs are applied at absolute source coordinates, so a
windowed product is identical to the same rectangle of a whole-band one.

By default the band is then read over `/vsicurl/`, which for a window of this
size finishes well inside the signed URL's lifetime. **cache=** instead
downloads each whole band to a directory of your choosing, which is what
repeated runs over one scene, or an unreliable link, want; a file already
present at the expected size is reused.

The geometry is the product's own GCP polynomial, warped with
`gdalwarp -order 1` to the current region. The module does not use SNAP. It
does not perform DEM-based radiometric terrain correction in this version, so
it does not produce a layover or shadow mask.

The Planetary Computer GRD item does not contain the product annotation or
orbit state vectors. Its `schema-product-*` asset is the RFI annotation, not
the product annotation. DEM terrain correction therefore requires a local
`.SAFE` product or a separate orbit provider.

The module writes temporary full-scene Float32 rasters for the exact
calibration path. Use **-k** to keep them for inspection; otherwise they are
removed.

## ENGINES

Three engines compute the same calibration. **engine=auto**, the default,
prefers the compiled `s1calibrate` binary and falls back to the Python
reference when it is absent. **engine=c**, **engine=opencl** and
**engine=python** force one; a forced engine that is not available is a fatal
error rather than a silent fallback, so a run stays reproducible.

Engine | Precision | Role
--- | --- | ---
`c` | double | the default: C with OpenMP over the scene blocks
`opencl` | single | the arithmetic on an OpenCL device, leaving the cores for I/O
`python` | double | the numeric reference, about nine times slower

With **engine=opencl**, **profile** selects how data reaches the device:
`auto` detects it, `cpu` allocates buffers in host memory, `igpu` maps
transfers instead of copying them, and `dgpu` or `egpu` copy explicitly. A
profile the device cannot honour is refused. **opencl_device** takes an index
from `s1calibrate --opencl-list`, and `S1CAL_OPENCL_PROFILE=1` reports the
transfer and kernel time.

The OpenCL engine is not a faster engine for a single scene. The stage is
bound by GDAL reading the measurement band and writing the Float32 result, so
on a 144 million pixel scene both engines take about 0.8 s while the arithmetic
is 0.15 s of it. What the OpenCL path changes is CPU occupancy, about 180 %
against 720 %, which matters when several scenes are processed concurrently.

Because the kernel works in single precision, the two engines agree to about
6e-8 relative over the signal range but not exactly. Gamma0 is
`max(DN^2 - noise, 0) / gamma^2`, and at the noise floor that subtraction
cancels, so a last-bit difference in the noise term becomes a large relative
difference in a very small result. On a 144 million pixel scene one mask pixel
differed. The provenance JSON records `engine`, `device` and `precision`, so a
product can be traced to the engine that produced it.

## ORBIT STATE VECTORS

A Planetary Computer `sentinel-1-grd` item carries ground control points but no
orbit state vectors: its `schema-product-*` asset is the RFI annotation, not the
product annotation. **orbit=** fetches the official ESA auxiliary orbit file for
the scene from the public `s1-orbits` bucket, over anonymous HTTPS with no
account or token.

`precise`
: `AUX_POEORB`, centimetre accuracy, published about 20 days after acquisition.

`restituted`
: `AUX_RESORB`, decimetre accuracy, published within hours.

`auto`
: the precise product when the acquisition is old enough for one to exist, and
  the restituted product otherwise.

`none`
: the default; no orbit is fetched.

**orbit_dir=** keeps the files, which are about 4.5 MB each; a file already
present is reused. The file name, product type, validity window, state-vector
count and absolute orbit number go into the provenance JSON.

The vectors are **recorded, not used**. This module calibrates against the
ellipsoid, and the provenance says so. They are fetched so that terrain
correction can be built on them: a local incidence angle, and a layover and
shadow mask, all need the radar look vector, which needs the state vectors. A
fetch that fails is a warning rather than an error, because no output of this
module depends on it.

**orbit=** applies to **item=** mode. A local SAFE product carries its own
product annotation, with state vectors in it, so ESA's auxiliary file is the
wrong source there.

## EXAMPLES

Calibrate one Planetary Computer item over the current region and write dB maps
and masks:

```sh
g.region raster=aoi res=10
i.sentinel1.preproc item=S1A_IW_GRDH_1SDV_20240427T021605_20240427T021630_053413_067E8F_7C1D \
    output=s1_20240427 calibration=gamma0 -d -m
```

Calibrate a local SAFE product:

```sh
i.sentinel1.preproc input_dir=/data/S1A_IW_GRDH_1SDV_20240427T021605_20240427T021630_053413_067E8F_7C1D.SAFE \
    output=s1_20240427 polarisations=vv,vh -d -m
```

Run the arithmetic on an OpenCL device and report the transfer and kernel time:

```sh
s1calibrate --opencl-list
S1CAL_OPENCL_PROFILE=1 i.sentinel1.preproc item=S1A_IW_GRDH_1SDV_20240427T021605_20240427T021630_053413_067E8F_7C1D \
    output=s1_20240427 engine=opencl opencl_device=0 -d -m
```

## OUTPUT

For **output=s1_20240427**, **polarisations=vv** and **calibration=gamma0**:

`s1_20240427_vv_gamma0_linear`
: linear gamma0 power

`s1_20240427_vv_gamma0_dB`
: dB gamma0, written with **-d**

`s1_20240427_vv_gamma0_mask`
: 1 valid, 0 at or below the noise floor, 255 (nodata) outside the swath;
  written with **-m**

`s1_20240427_group`
: group containing all polarisation maps

A JSON provenance record is written under `cell_misc/` or under the directory
given with **metadata=**.

## REQUIREMENTS

GRASS GIS 8.4 or later, GDAL with GCP support, Python 3 with `numpy`,
`rasterio`, `pystac-client`, `planetary-computer` and `requests` for item mode.

The compiled engine needs GDAL, expat and OpenMP development files.
**engine=opencl** additionally needs an OpenCL implementation at build time and
a device at run time; without them the module still works through the C or
Python engines.

## SEE ALSO

*[i.group](i.group.md)*,
*[r.import](r.import.md)*,
*[r.in.gdal](r.in.gdal.md)*

## AUTHOR

Yann Chemin

