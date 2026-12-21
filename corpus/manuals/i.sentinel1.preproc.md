<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.sentinel1.preproc*** - Calibrates Sentinel-1 GRD to sigma0, beta0 or gamma0, removes thermal noise and geocodes it to the current GRASS region.

## KEYWORDS

[imagery](imagery.html), [SAR](topic_SAR.html), [Sentinel-1](keywords.html#Sentinel-1), [calibration](keywords.html#calibration), [radar](keywords.html#radar), [STAC](keywords.html#STAC), [Planetary Computer](keywords.html#Planetary%20Computer)

## SYNOPSIS

<div id="name">

**i.sentinel1.preproc**  

</div>

**i.sentinel1.preproc --help**  

<div id="synopsis">

**i.sentinel1.preproc** \[-**dmk**\] \[**input_dir**=*string*\] \[**item**=*string*\] \[**stac**=*string*\] \[**polarisations**=*string*\[,*string*,...\]\] **output**=*string* \[**calibration**=*string*\] \[**noise**=*string*\] \[**border**=*integer*\] \[**memory**=*integer*\] \[**nprocs**=*integer*\] \[**engine**=*string*\] \[**profile**=*string*\] \[**opencl_device**=*integer*\] \[**resolution**=*float*\] \[**metadata**=*string*\] \[**orbit**=*string*\] \[**orbit_dir**=*string*\] \[**cache**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-d**  
Also write a dB map next to the linear map

**-m**  
Write a validity mask (1 valid, 0 invalid)

**-k**  
Keep temporary warped files

**--help**  
Print usage summary

**--verbose**  
Verbose module output

**--quiet**  
Quiet module output

**--ui**  
Force launching GUI dialog

</div>

<div id="parameters">

### Parameters:

**input_dir**=*string*  
Local Sentinel-1 GRD .SAFE directory

**item**=*string*  
Planetary Computer STAC item id from sentinel-1-grd

**stac**=*string*  
STAC endpoint used with item=

Default: *https://planetarycomputer.microsoft.com/api/stac/v1*

**polarisations**=*string\[,*string*,...\]*  
Polarisation subset of vv,vh,hh,hv

Default: *vv,vh*

**output**=*string* **\[required\]**  
Prefix for output raster names

**calibration**=*string*  
Calibration LUT to apply

Options: *sigma0, beta0, gamma0*

Default: *gamma0*

**noise**=*string*  
Subtract thermal noise

Options: *yes, no*

Default: *yes*

**border**=*integer*  
Set this many region-edge pixels to mask 0

Default: *0*

**memory**=*integer*  
Approximate memory budget for block processing in MB

Default: *2048*

**nprocs**=*integer*  
Threads passed to GDAL warp

Default: *4*

**engine**=*string*  
Calibration engine; auto prefers the C+OpenMP binary and falls back to the Python reference

Options: *auto, c, opencl, python*

Default: *auto*

**profile**=*string*  
OpenCL device profile; auto detects it from the device

Options: *auto, cpu, igpu, dgpu, egpu*

Default: *auto*

**opencl_device**=*integer*  
OpenCL device index as listed by s1calibrate --opencl-list

**resolution**=*float*  
Expected region resolution in metres; must match the current region

**metadata**=*string*  
Directory for the provenance JSON

**orbit**=*string*  
Fetch the ESA orbit state vectors for the scene

auto takes the precise product when it exists, else restituted

Options: *none, auto, precise, restituted*

Default: *none*

**orbit_dir**=*string*  
Directory for the downloaded orbit files

Default: a temporary directory removed at the end of the run

**cache**=*string*  
Directory for the downloaded measurement and annotation files

Default: a temporary directory removed at the end of the run

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#engines" class="toc">ENGINES</a>
- <a href="#orbit-state-vectors" class="toc">ORBIT STATE VECTORS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#output" class="toc">OUTPUT</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.sentinel1.preproc* calibrates a Sentinel-1 GRD product to sigma0, beta0 or gamma0, removes thermal noise, geocodes the result to the current GRASS region and writes a validity mask. The input is either a local Sentinel-1 GRD `.SAFE` directory or a Planetary Computer `sentinel-1-grd` STAC item id. In item mode the module reads the measurement asset and the per-polarisation calibration and noise XML assets. The measurement is raw uint16 digital numbers with WGS84 ground control points and no CRS.

The output is a Float32 linear-power map, an optional dB map and an optional uint8 mask. Pixels outside the swath are nodata: NaN in the Float32 raster, 255 in the mask. A pixel at or below the thermal-noise floor is **not** nodata; it carries a real 0 in the linear map, the dB floor of -40 dB in the dB map, and 0 in the mask. The two cases are kept apart deliberately, because conflating them makes the mask useless: an earlier version wrote 0 for both and warped with `-srcnodata 0`, so every invalid pixel became nodata and the delivered mask contained the value 1 and nothing else.

## <span id="notes">NOTES</span>

The calibration LUT is interpolated bilinearly in source line and pixel coordinates and applied at the source pixel centre. The default `calibration=gamma0` uses the product's gamma LUT, which assumes the ellipsoid incidence angle. This is appropriate for the flat coastal AOIs that motivated the module. `noiseRangeLut` is a power in DN squared, not an amplitude. The module subtracts it directly from the squared digital number. The azimuth LUT is a dimensionless multiplier close to one, applied inside its swath window.

In item mode only the part of the swath the current region needs is read. An IW GRD band is about 250 km square, while a city-scale region is a few tens of kilometres across, so most of the band would otherwise be read, calibrated and discarded by the warp. On a 46 by 57 km area of interest the window came to 12 % of the band and the stage ran 4.8 times faster; the share is larger than the area ratio suggests, because a region is rotated with respect to the swath and its bounding box in source coordinates is wider than its area. The scene has no geotransform, only a grid of ground control points, so the window is found by fitting a second-order polynomial from longitude and latitude to source pixel and line over those points and evaluating it along the region's boundary, with 512 pixels of margin. The fit's own residual on the control points is checked; a scene whose geometry it cannot describe falls back to the whole band with a warning rather than returning a window in the wrong place. The window is reported by **--verbose** and recorded in the provenance JSON, and the calibration and noise LUTs are applied at absolute source coordinates, so a windowed product is identical to the same rectangle of a whole-band one.

By default the band is then read over `/vsicurl/`, which for a window of this size finishes well inside the signed URL's lifetime. **cache=** instead downloads each whole band to a directory of your choosing, which is what repeated runs over one scene, or an unreliable link, want; a file already present at the expected size is reused.

The geometry is the product's own GCP polynomial, warped with `gdalwarp -order 1` to the current region. The module does not use SNAP. It does not perform DEM-based radiometric terrain correction in this version, so it does not produce a layover or shadow mask. The Planetary Computer GRD item does not contain the product annotation or orbit state vectors. Its `schema-product-*` asset is the RFI annotation, not the product annotation. DEM terrain correction therefore requires a local `.SAFE` product or a separate orbit provider. The module writes temporary full-scene Float32 rasters for the exact calibration path. Use **-k** to keep them for inspection; otherwise they are removed.

## <span id="engines">ENGINES</span>

Three engines compute the same calibration. **engine=auto**, the default, prefers the compiled `s1calibrate` binary and falls back to the Python reference when it is absent. **engine=c**, **engine=opencl** and **engine=python** force one; a forced engine that is not available is a fatal error rather than a silent fallback, so a run stays reproducible.

| Engine   | Precision | Role                                                          |
|----------|-----------|---------------------------------------------------------------|
| `c`      | double    | the default: C with OpenMP over the scene blocks              |
| `opencl` | single    | the arithmetic on an OpenCL device, leaving the cores for I/O |
| `python` | double    | the numeric reference, about nine times slower                |

With **engine=opencl**, **profile** selects how data reaches the device: `auto` detects it, `cpu` allocates buffers in host memory, `igpu` maps transfers instead of copying them, and `dgpu` or `egpu` copy explicitly. A profile the device cannot honour is refused. **opencl_device** takes an index from `s1calibrate --opencl-list`, and `S1CAL_OPENCL_PROFILE=1` reports the transfer and kernel time. The OpenCL engine is not a faster engine for a single scene. The stage is bound by GDAL reading the measurement band and writing the Float32 result, so on a 144 million pixel scene both engines take about 0.8 s while the arithmetic is 0.15 s of it. What the OpenCL path changes is CPU occupancy, about 180 % against 720 %, which matters when several scenes are processed concurrently. Because the kernel works in single precision, the two engines agree to about 6e-8 relative over the signal range but not exactly. Gamma0 is `max(DN² - noise, 0) / gamma²`, and at the noise floor that subtraction cancels, so a last-bit difference in the noise term becomes a large relative difference in a very small result. On a 144 million pixel scene one mask pixel differed. The provenance JSON records `engine`, `device` and `precision` so a product can be traced to the engine that produced it.

## <span id="orbit-state-vectors">ORBIT STATE VECTORS</span>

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

## <span id="examples">EXAMPLES</span>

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

## <span id="output">OUTPUT</span>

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

## <span id="requirements">REQUIREMENTS</span>

GRASS GIS 8.4 or later, GDAL with GCP support, Python 3 with `numpy`, `rasterio`, `pystac-client`, `planetary-computer` and `requests` for item mode. The compiled engine needs GDAL, expat and OpenMP development files. **engine=opencl** additionally needs an OpenCL implementation at build time and a device at run time; without them the module still works through the C or Python engines.

## <span id="see-also">SEE ALSO</span>

*[i.group](i.group.html)*, *[r.import](r.import.html)*, *[r.in.gdal](r.in.gdal.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [i.sentinel1.preproc source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/i.sentinel1.preproc) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/i.sentinel1.preproc))

Latest change: Monday Nov 16 15:19:56 2026 in commit: 001a3336e86f8c6e6eb17c9d5569acc47b96794b

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
