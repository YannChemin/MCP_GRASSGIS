<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.omnicloudmask*** - Predict cloud and cloud-shadow classes with OmniCloudMask from GRASS rasters or a multiband GeoTIFF.

## KEYWORDS

[imagery](imagery.html), [raster](topic_raster.html), [cloud mask](keywords.html#cloud%20mask), [remote sensing](keywords.html#remote%20sensing), [deep learning](keywords.html#deep%20learning)

## SYNOPSIS

<div id="name">

**i.omnicloudmask**  

</div>

**i.omnicloudmask --help**  

<div id="synopsis">

**i.omnicloudmask** \[-**clnmr**\] \[**red**=*name*\] \[**green**=*name*\] \[**nir**=*name*\] \[**geotiff**=*name*\] \[**geotiff_band_order**=*string*\] **output**=*name* \[**patch_size**=*integer*\] \[**patch_overlap**=*integer*\] \[**batch_size**=*integer*\] \[**inference_device**=*string*\] \[**mosaic_device**=*string*\] \[**inference_dtype**=*string*\] \[**no_data_value**=*float*\] \[**compile_mode**=*string*\] \[**model_version**=*string*\] \[**destination_model_dir**=*name*\] \[**model_download_source**=*string*\] \[**memory**=*integer*\] \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Export confidence rasters

Creates four confidence rasters named from output= with suffixes clear, thick_cloud, thin_cloud, cloud_shadow.

**-l**  
Low-memory mode for confidence output

Computes softmax normalization in GRASS (r.mapcalc) instead of on the inference device. Use this if GPU or system memory is insufficient for the built-in softmax. Only relevant with -c.

**-n**  
Do not apply OmniCloudMask no-data masking

By default, no-data regions are masked in the output.

**-m**  
Compile models with torch.compile

May improve runtime after compilation overhead.

**-r**  
Limit output GeoTIFF import to current region

Passed to r.in.gdal only when importing GeoTIFF outputs from the file-based workflow.

**--overwrite**  
Allow output files to overwrite existing files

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

**red**=*name*  
Red band raster

Name of input raster map

**green**=*name*  
Green band raster

Name of input raster map

**nir**=*name*  
NIR band raster

Name of input raster map

**geotiff**=*name*  
Input GeoTIFF

Optional alternative to red,green,nir input rasters. When used, the whole GeoTIFF is processed with omnicloudmask.predict_from_load_func() and imported into GRASS.

**geotiff_band_order**=*string*  
band order

Comma-separated band numbers for Red,Green,NIR for GeoTIFF input

Default: *1,2,4*

**output**=*name* **\[required\]**  
Output raster or basename

Output class raster name, or basename for confidence rasters when -c is used. Class values are 0=Clear, 1=Thick Cloud, 2=Thin Cloud, 3=Cloud Shadow.

**patch_size**=*integer*  
Patch size for inference

Default: *1000*

**patch_overlap**=*integer*  
Overlap between adjacent patches

Default: *300*

**batch_size**=*integer*  
Number of patches per inference batch

Default: *1*

**inference_device**=*string*  
Device for inference

Options: *auto, cpu, cuda, mps*

Default: *auto*

**mosaic_device**=*string*  
Device for mosaicking patches

Options: *auto, cpu, cuda, mps*

Default: *auto*

**inference_dtype**=*string*  
Inference data type

Options: *fp32, fp16, bf16*

Default: *fp32*

**no_data_value**=*float*  
Value indicating no-data pixels in input

Default: *0*

**compile_mode**=*string*  
torch.compile mode passed to OmniCloudMask

Default: *default*

**model_version**=*string*  
OmniCloudMask model version. Latest is used when omitted.

Options: *1.0, 2.0, 3.0, 4.0*

**destination_model_dir**=*name*  
Directory for cached OmniCloudMask models

Name of input directory

**model_download_source**=*string*  
Model download source

Options: *hugging_face, google_drive*

Default: *hugging_face*

**memory**=*integer*  
Maximum memory in MB for r.in.gdal when importing GeoTIFF outputs into GRASS

Default: *300*

**nprocs**=*integer*  
Number of threads for r.mapcalc parallel computing (used with -l)

Default: *1*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#1:-predict-cloud-classes-from-grass-rasters" class="toc">1: Predict cloud classes from GRASS rasters</a>
  - <a href="#2:-create-confidence-rasters-from-grass-rasters" class="toc">2: Create confidence rasters from GRASS rasters</a>
  - <a href="#3:-predict-cloud-classes-from-a-multiband-geotiff" class="toc">3: Predict cloud classes from a multiband GeoTIFF</a>
  - <a href="#4:-create-confidence-rasters-from-a-multiband-geotiff" class="toc">4: Create confidence rasters from a multiband GeoTIFF</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The *i.omnicloudmask* is a GRASS addon that provides an interface to the OmniCloudMask (OCM) deep learning model for cloud and cloud shadow detection in optical satellite imagery.

OmniCloudMask (OCM) is a sensor-agnostic deep learning model that segments clouds and cloud shadows developed by Nicholas Wright and Jordan A. Caraballo-Vega (2025). It demonstrates robust state-of-the-art performance across various satellite platforms when classifying clear, cloud, and shadow classes. The model was designed to generalise across sensors, spatial resolutions, and processing levels, reducing the need for sensor-specific cloud masking models.

This addon integrates OmniCloudMask into GRASS workflows, allowing users to run cloud masking directly on GRASS raster data or on external multiband GeoTIFF files.

With the GRASS raster workflow, the user provides three input rasters representing the Red, Green, and NIR bands. The cloud detection will be done for the current region.

With the GeoTIFF workflow, the user provides a multiband GeoTIFF. The module will call omnicloudmask direcly to process the scene, and import the resulting rasters into GRASS. This will always be done for the whole GeoTIFF scene.

By default, the module produces a categorical prediction raster with the following class values:

- 0 = Clear
- 1 = Thick Cloud
- 2 = Thin Cloud
- 3 = Cloud Shadow

With the **-c** flag, the module creates confidence rasters instead of the categorical prediction. In that case, four rasters are created using the **output** parameter as basename, with suffixes *\_clear*, *\_thick_cloud*, *\_thin_cloud*, and *\_cloud_shadow*.

## <span id="notes">NOTES</span>

This addon requires the opens-source Python package *omnicloudmask* to be installed in the Python environment used by GRASS GIS. For installation instructions, usage examples, and background information, see the [OmniCloudMask documentation](https://omnicloudmask.readthedocs.io).

By default, softmax normalization of confidence rasters is performed by OmniCloudMask using the GPU, if available. On systems with limited GPU memory, this can cause out-of-memory errors, particularly during the patch mosaicking stage.

Possible strategies are, in order of preference:

- Set **mosaic_device=cpu** to move only the mosaicking step to system RAM while keeping neural network inference on the GPU.
- Use **inference_dtype=fp16** to halve GPU memory usage during inference.
- If RAM is limited, the **-l** flag can be set. If set, the softmax normalization will be done in GRASS, which can handle very large rasters. Use the **nprocs** option to set the number of threads used for this computation.

## <span id="examples">EXAMPLES</span>

### <span id="1:-predict-cloud-classes-from-grass-rasters">1: Predict cloud classes from GRASS rasters</span>

<div class="code">

    i.omnicloudmask \
      red=band_red \
      green=band_green \
      nir=band_nir \
      output=cloudmask

</div>

This creates the categorical raster *cloudmask* in the current mapset, with category labels: Clear, Thick Cloud, Thin Cloud, and Cloud Shadow.

\![\](i_omnicloudmask.png)

### <span id="2:-create-confidence-rasters-from-grass-rasters">2: Create confidence rasters from GRASS rasters</span>

<div class="code">

    i.omnicloudmask -c \
      red=band_red \
      green=band_green \
      nir=band_nir \
      output=cloudconf

</div>

This creates four confidence rasters: *cloudconf_clear*, *cloudconf_thick_cloud*, *cloudconf_thin_cloud*, and *cloudconf_cloud_shadow*.

### <span id="3:-predict-cloud-classes-from-a-multiband-geotiff">3: Predict cloud classes from a multiband GeoTIFF</span>

<div class="code">

    i.omnicloudmask \
      geotiff=/path/to/scene.tif \
      geotiff_band_order=3,2,4 \
      output=cloudmask

</div>

This processes the whole GeoTIFF scene using OmniCloudMask, imports the prediction raster into GRASS GIS, and removes the temporary exported GeoTIFF. The example assumes that the Red, Green, and NIR bands are stored in bands 3, 2, and 4 of the input file.

### <span id="4:-create-confidence-rasters-from-a-multiband-geotiff">4: Create confidence rasters from a multiband GeoTIFF</span>

<div class="code">

    i.omnicloudmask -c \
      geotiff=/path/to/scene.tif \
      output=cloudconf

</div>

This creates four confidence rasters in the current mapset after importing the multiband confidence GeoTIFF produced by OmniCloudMask.

## <span id="references">REFERENCES</span>

- Wright, N., Duncan, J. M. A., Callow, J. N., Thompson, S. E., & George, R. J. (2025). Training sensor-agnostic deep learning models for remote sensing: Achieving state-of-the-art cloud and cloud shadow identification with OmniCloudMask. Remote Sensing of Environment, 322, 114694. <https://doi.org/10.1016/j.rse.2025.114694>.
- [OmniCloudMask documentation](https://omnicloudmask.readthedocs.io/en/latest/index.html)
- [OmniCloudMask repository](https://github.com/DPIRD-DMA/OmniCloudMask)
- OmniCloudMask for cloud detection

## <span id="see-also">SEE ALSO</span>

*[i.sentinel.mask](https://grass.osgeo.org/grass-stable/manuals/addons/i.sentinel.mask.html), [i.sentinel.import](https://grass.osgeo.org/grass-stable/manuals/addons/i.sentinel.import.html), [i.landsat.qa](https://grass.osgeo.org/grass-stable/manuals/addons/i.landsat.qa.html)*

## <span id="author">AUTHOR</span>

[Paulo van Breugel](https://ecodiv.earth), [HAS green academy](https://has.nl), [Innovative Biomonitoring research group](https://www.has.nl/en/research/professorships/innovative-bio-monitoring-professorship/), [Climate-robust Landscapes research group](https://www.has.nl/en/research/professorships/climate-robust-landscapes-professorship/)

## SOURCE CODE

Available at: [i.omnicloudmask source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.omnicloudmask) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.omnicloudmask))

Latest change: Sunday Jun 21 23:37:38 2026 in commit: 52f83de300c08603193f9baeebea5f2f2fa5fab7

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
