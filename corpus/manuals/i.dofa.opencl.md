<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.dofa.opencl*** - Computes DOFA (Dynamic One-For-All) foundation-model embeddings of any set of bands of known wavelength on an OpenCL device.

## KEYWORDS

[imagery](imagery.html), [foundation model](topic_foundation_model.html), [embedding](keywords.html#embedding), [deep learning](keywords.html#deep%20learning), [multispectral](keywords.html#multispectral), [hyperspectral](keywords.html#hyperspectral), [SAR](keywords.html#SAR), [OpenCL](keywords.html#OpenCL), [GPU](keywords.html#GPU)

## SYNOPSIS

<div id="name">

**i.dofa.opencl**  

</div>

**i.dofa.opencl --help**  

<div id="synopsis">

**i.dofa.opencl** \[-**dp**\] \[**input**=*name*\[,*name*,...\]\] \[**group**=*name*\] \[**wavelengths**=*float*\[,*float*,...\]\] **output**=*basename* \[**type**=*string*\] \[**channels**=*string*\] \[**model**=*string*\] \[**checkpoint**=*name*\] \[**weights_dir**=*string*\] \[**normalization**=*string*\] \[**mean**=*float*\[,*float*,...\]\] \[**std**=*float*\[,*float*,...\]\] \[**batch**=*integer*\] \[**device**=*string*\] \[**platform**=*string*\] \[**profile**=*string*\] \[**precision**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-d**  
Do not download a missing checkpoint

**-p**  
Print the bands and wavelengths that would be used and exit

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

**input**=*name\[,*name*,...\]*  
Input band raster maps, in wavelength order of wavelengths=

**group**=*name*  
Imagery group of the input bands (instead of input=)

**wavelengths**=*float\[,*float*,...\]*  
Centre wavelength of each band (micrometres)

One per input band; default: from the bands' semantic labels (Sentinel-2, Landsat 8/9)

**output**=*basename* **\[required\]**  
Basename of the embedding maps (\<basename\>.\<channel\>)

**type**=*string*  
Embedding type

Options: *patch, pooled*

Default: *patch*

**patch**: one cell per patch of 16 x 16 (v1) or 14 x 14 (v2) pixels (patch tokens)

**pooled**: one cell per 224 x 224 tile (v1: mean of the patch tokens and fc_norm

**channels**=*string*  
Embedding channels to write: all, or a list of numbers and ranges (1-8,100)

Default: *all*

**model**=*string*  
Released DOFA checkpoint

Options: *base, large, v2_base, v2_large*

Default: *v2_base*

**checkpoint**=*name*  
Checkpoint file (.pth), instead of model= and weights_dir=

**weights_dir**=*string*  
Folder of the checkpoints (default: \$DOFA_MODELS_DIR or ~/models/dofa)

**normalization**=*string*  
Per-band standardisation of the input

Options: *scene, stats, none*

Default: *scene*

**scene**: (x - mean) / std with the band statistics over the current region

**stats**: (x - mean) / std with mean= and std=

**none**: bands are already standardised

**mean**=*float\[,*float*,...\]*  
Per-band mean for normalization=stats

**std**=*float\[,*float*,...\]*  
Per-band standard deviation for normalization=stats

**batch**=*integer*  
Tiles of 224 x 224 pixels encoded per call

Options: *1-256*

Default: *8*

**device**=*string*  
OpenCL device type

Options: *auto, gpu, cpu*

Default: *auto*

**platform**=*string*  
Restrict to OpenCL platforms whose name contains this text

**profile**=*string*  
Device profile

Options: *auto, cpu, igpu, dgpu, egpu*

Default: *auto*

**auto**: detected from the device

**cpu**: host-memory device, kernels without local memory

**igpu**: GPU sharing host memory, mapped transfers

**dgpu**: GPU with its own memory

**egpu**: GPU behind a slow link, pinned staging buffer

**precision**=*string*  
Storage of the weight matrices (arithmetic is always fp32)

Options: *fp32, fp16*

Default: *fp32*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#wavelengths" class="toc">Wavelengths</a>
  - <a href="#normalisation" class="toc">Normalisation</a>
  - <a href="#checkpoints" class="toc">Checkpoints</a>
  - <a href="#device" class="toc">Device</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.dofa.opencl* computes embeddings of the DOFA (Dynamic One-For-All) remote-sensing foundation model on an OpenCL device (GPU or CPU), for any set of bands whose centre wavelengths are known: multispectral, hyperspectral or SAR. DOFA conditions its patch embedding on the band wavelengths through a small hypernetwork, so one set of weights serves every sensor.

The module reads the released PyTorch checkpoints directly (no Python, no PyTorch) and runs the whole encoder in C and OpenCL:

- the wavelength hypernetwork is evaluated **once per run** on the host, in double precision, and its output (the patch kernel and bias) is kept on the device;
- the generated bias, the position embedding and the class token are folded into one token table, added in a single pass;
- the Vision Transformer blocks run as batched GEMMs, with optional FP16 storage of the weight matrices (**precision=fp16**, arithmetic stays FP32);
- in DOFA v2, LayerScale is folded into the projection and second MLP weights at load time.

The current region is cut into tiles of 224 x 224 cells. Each tile is encoded and the embedding is written as one raster map per channel, named *\<basename\>.NNN* (768 channels for the base models, 1024 for the large ones):

- **type=patch** writes one cell per patch: 14 x 14 cells per tile with DOFA v1 (patch 16, cell size 16 x region resolution), 16 x 16 cells per tile with DOFA v2 (patch 14, cell size 14 x region resolution);
- **type=pooled** writes one cell per tile (cell size 224 x region resolution). With DOFA v1 this is *forward_features* of the official code (mean of the patch tokens, then *fc_norm*); with DOFA v2 it is the class token after the final norm.

Cells that are NULL in an input band, or lie outside the region in the last row or column of tiles, are encoded as 0 after normalisation, i.e. as the band mean. DOFA's patch convolution uses a padding of one pixel, so a patch token sees its cell shifted by one input pixel to the north-west.

### <span id="wavelengths">Wavelengths</span>

**wavelengths=** gives the centre wavelength of every input band in micrometres, in the order of **input=** (or of the group). Without it, the wavelengths are taken from the bands' semantic labels for Sentinel-2 (*S2_1* to *S2_12*, *S2_8A*) and Landsat 8/9 (*L8_1* to *L8_9*, *L9_1* to *L9_9*); the module stops with an error when a band has neither. **-p** prints the bands and wavelengths that would be used, and exits.

DOFA was pretrained with Sentinel-1 VV/VH given the token wavelength 3.75 (the official README uses 5.405 for inference). Give the value that matches the downstream model when comparing with published results.

### <span id="normalisation">Normalisation</span>

DOFA expects each band standardised to zero mean and unit variance. **normalization=scene** (default) uses the band statistics over the current region; **normalization=stats** uses **mean=** and **std=** (one value per band, e.g. the statistics of a training set); **normalization=none** passes the values through, for bands already standardised.

### <span id="checkpoints">Checkpoints</span>

**model=** selects a released checkpoint (CC-BY-4.0, Hugging Face repository *earthflow/DOFA*): *base* and *large* (DOFA, ViT-B/16 and ViT-L/16) or *v2_base* and *v2_large* (DOFA v2, ViT/14 with LayerScale; default *v2_base*). A missing checkpoint is downloaded into **weights_dir=** (default `$DOFA_MODELS_DIR`, else `~/models/dofa`) unless **-d** is given. **checkpoint=** names a checkpoint file directly. The generation (v1 or v2), width, depth and patch size are read from the checkpoint itself.

### <span id="device">Device</span>

**device=**, **platform=** and **profile=** choose the OpenCL device and how it is used. **profile=auto** derives a profile from the device: *cpu* (host-memory device, kernels without local memory), *igpu* (GPU sharing host memory, mapped transfers), *dgpu* (GPU with its own memory) or *egpu* (GPU behind a slow link, pinned staging buffer). A profile can be forced to compare them; the module fails when a forced profile cannot run. **batch=** sets the number of tiles encoded per call: larger batches read the weights fewer times per tile, at the cost of device memory for the activations. With the base models this is about 10 MB per tile (v1) and 13 MB per tile (v2) for four bands; the input and patch-column buffers grow with the number of bands (about 93 MB per tile with 202 bands in v2).

Set the environment variable `I_DOFA_OPENCL_PROFILE=1` to print, at the end of the run, the time of every kernel with its achieved GFLOP/s, GB/s and arithmetic intensity (FLOP per byte). `I_DOFA_OPENCL_DUMP=<dir>` writes the intermediate tensors of the first batch (generated kernel, embedded tokens, first and last block) as raw float32 files, for comparison with the PyTorch reference.

## <span id="notes">NOTES</span>

The module was checked against the official PyTorch code (*zhu-xlab/DOFA*, `dofa_v1.py` and `wave_dynamic_layer.py`; for DOFA v2, the `DOFAViT` class of the first author's TerraTorch fork) with the scripts in `tests/`: `dofa_reference.py` runs the reference on synthetic tiles and `compare.py` runs the module on the same tiles in a temporary GRASS project. With FP32 weights the relative L2 difference of the patch tokens and of the pooled embeddings is of the order of 1e-6 (v1) and 1e-5 (v2).

DOFA is a frozen feature extractor. Its embeddings are meant as input to a downstream model (k-nearest neighbours, linear probe, clustering, change detection by cosine distance), not as physical quantities.

## <span id="examples">EXAMPLES</span>

Patch embeddings of four Sentinel-2 bands at 10 m (160 m cells with DOFA v1, 140 m with DOFA v2), with scene statistics:

``` sh
g.region raster=B02 -p
i.dofa.opencl input=B02,B03,B04,B08 wavelengths=0.49,0.56,0.665,0.842 \
    output=dofa model=v2_base type=patch
```

One embedding per 224 x 224 tile, first eight channels only, FP16 weights on the GPU:

``` sh
i.dofa.opencl group=s2 output=dofa_tile type=pooled channels=1-8 \
    precision=fp16 device=gpu
```

Per-kernel profile on a CPU through PoCL:

``` sh
I_DOFA_OPENCL_PROFILE=1 i.dofa.opencl input=B02,B03,B04,B08 \
    wavelengths=0.49,0.56,0.665,0.842 output=dofa platform=Portable
```

## <span id="references">REFERENCES</span>

- Xiong, Z., Wang, Y., Zhang, F., Stewart, A. J., Hanna, J., Borth, D., Papoutsis, I., Le Saux, B., Camps-Valls, G., Zhu, X. X. (2024). Neural Plasticity-Inspired Multimodal Foundation Model for Earth Observation. arXiv:2403.15356.
- Official code: <https://github.com/zhu-xlab/DOFA>; checkpoints: <https://huggingface.co/earthflow/DOFA>.

## <span id="see-also">SEE ALSO</span>

*[i.group](https://grass.osgeo.org/grass-stable/manuals/i.group.html)*, *[i.pca](https://grass.osgeo.org/grass-stable/manuals/i.pca.html)*, *[r.semantic.label](https://grass.osgeo.org/grass-stable/manuals/r.semantic.label.html)*, *[r.univar](https://grass.osgeo.org/grass-stable/manuals/r.univar.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.dofa.opencl source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/i.dofa.opencl) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/i.dofa.opencl))

Accessed: Tuesday Dec 08 13:18:06 2026

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
