# i.dofa.opencl

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/i.dofa.opencl`
> **Language**: c, make, python. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Imagery group of the input bands (instead of 

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| wavelengths |  |  |  |  | Basename of the embedding maps (<basename>.<channel>) |
| type |  |  |  | patch | Embedding type |
| channels |  |  |  | all | Embedding channels to write: all, or a  |
| checkpoint |  |  |  | v2_base | Checkpoint file (.pth), instead of model= and weights_dir= |
| weights_dir |  |  |  |  | Folder of the checkpoints (default: $DOFA_MODELS_DIR or  |
| normalization |  |  |  | scene | Per-band standardisation of the input |
| mean |  |  |  |  | Per-band mean for normalization=stats |
| std |  |  |  |  | Per-band standard deviation for  |
| batch |  |  |  | 8 | Tiles of 224 x 224 pixels encoded per call |
| device |  |  |  | auto | OpenCL device type |
| platform |  |  |  |  | Restrict to OpenCL platforms whose name contains this text |
| profile |  |  |  | auto | Device profile |
| precision |  |  |  | fp32 | Storage of the weight matrices (arithmetic is always fp32) |

## Source map

- `dofa_hyper.c`: `layernorm@57`, `gelu@76`
- `dofa_model.c`: `dump_host@35`, `now_ms@64`, `mat@169`, `bmat@176`, `softmax_rows@279`, `block@293`, `dofa_free@689`
- `download.c`: `file_size@27`, `make_parent@36`, `download_file@79`
- `main.c`: `now@65`, `find_variant@73`, `parse_channels@126`, `main@155`
- `ocl_backend.c`: `ocl_errstr@28`, `ocl_check@72`, `contains_nocase@79`, `ocl_arch_name@232`, `pci_removable@250`, `select_arch@284`, `ocl_free@383`, `ocl_alloc@402`, `staging@443`, `f32_to_f16@521`, `ocl_is_half@589`, `ocl_allow_half@599`, `ocl_kernel@622`, `ocl_kernel_h@633`, `ocl_release@648`
- `progress.c`: `now@45`, `measured@57`, `cost@69`, `report@84`, `progress_plan@110`, `progress_begin@116`, `progress_part@134`, `progress_bytes@142`, `progress_end@150`, `progress_finish@160`
- `pth_loader.c`: `rd16@39`, `rd32@44`, `rd64@50`, `read_at@55`, `zip_read_dir@63`, `pv_new@234`, `pv_append@247`, `push@256`, `pop@265`, `top@272`, `pop_mark@280`, `take@291`, `take_line@301`, `memo_put@317`, `memo_get@333`, `make_str@340`, `make_tuple_from@350`, `pv_int@361`, `is_global@369`, `reduce@375`, `persistent_load@416`, `run_pickle@444`, `dict_has_tensors@670`, `find_state_dict@682`, `pth_open@704`, `pth_find@823`, `pth_numel@854`, `half_to_float@864`, `elem_to_float@891`, `pth_read_f32@909`, `pth_bytes@958`, `pth_close@971`
- `tests/compare.py`: `main@25`
- `tests/dofa_reference.py`: `build@76`, `main@97`
- `tests/dofa_test.py`: `session@31`, `test_wavelengths_from_semantic_labels@48`, `test_explicit_wavelengths_win@58`, `test_missing_wavelength_fails@67`, `test_wavelength_count_mismatch_fails@74`, `test_stats_needs_mean_and_std@83`, `test_pooled_grid_and_values@97`, `test_patch_grid@117`, `test_batch_size_does_not_change_result@133`

## Documentation found in the project

<!-- source: i.dofa.opencl.html -->

## DESCRIPTION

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

### Wavelengths

**wavelengths=** gives the centre wavelength of every input band in micrometres, in the order of **input=** (or of the group). Without it, the wavelengths are taken from the bands' semantic labels for Sentinel-2 (*S2_1* to *S2_12*, *S2_8A*) and Landsat 8/9 (*L8_1* to *L8_9*, *L9_1* to *L9_9*); the module stops with an error when a band has neither. **-p** prints the bands and wavelengths that would be used, and exits.

DOFA was pretrained with Sentinel-1 VV/VH given the token wavelength 3.75 (the official README uses 5.405 for inference). Give the value that matches the downstream model when comparing with published results.

### Normalisation

DOFA expects each band standardised to zero mean and unit variance. **normalization=scene** (default) uses the band statistics over the current region; **normalization=stats** uses **mean=** and **std=** (one value per band, e.g. the statistics of a training set); **normalization=none** passes the values through, for bands already standardised.

### Checkpoints

**model=** selects a released checkpoint (CC-BY-4.0, Hugging Face repository *earthflow/DOFA*): *base* and *large* (DOFA, ViT-B/16 and ViT-L/16) or *v2_base* and *v2_large* (DOFA v2, ViT/14 with LayerScale; default *v2_base*). A missing checkpoint is downloaded into **weights_dir=** (default `$DOFA_MODELS_DIR`, else `~/models/dofa`) unless **-d** is given. **checkpoint=** names a checkpoint file directly. The generation (v1 or v2), width, depth and patch size are read from the checkpoint itself.

### Device

**device=**, **platform=** and **profile=** choose the OpenCL device and how it is used. **profile=auto** derives a profile from the device: *cpu* (host-memory device, kernels without local memory), *igpu* (GPU sharing host memory, mapped transfers), *dgpu* (GPU with its own memory) or *egpu* (GPU behind a slow link, pinned staging buffer). A profile can be forced to compare them; the module fails when a forced profile cannot run. **batch=** sets the number of tiles encoded per call: larger batches read the weights fewer times per tile, at the cost of device memory for the activations. With the base models this is about 10 MB per tile (v1) and 13 MB per tile (v2) for four bands; the input and patch-column buffers grow with the number of bands (about 93 MB per tile with 202 bands in v2).

Set the environment variable `I_DOFA_OPENCL_PROFILE=1` to print, at the end of the run, the time of every kernel with its achieved GFLOP/s, GB/s and arithmetic intensity (FLOP per byte). `I_DOFA_OPENCL_DUMP=<dir>` writes the intermediate tensors of the first batch (generated kernel, embedded tokens, first and last block) as raw float32 files, for comparison with the PyTorch reference.

## NOTES

The module was checked against the official PyTorch code (*zhu-xlab/DOFA*, `dofa_v1.py` and `wave_dynamic_layer.py`; for DOFA v2, the `DOFAViT` class of the first author's TerraTorch fork) with the scripts in `tests/`: `dofa_reference.py` runs the reference on synthetic tiles and `compare.py` runs the module on the same tiles in a temporary GRASS project. With FP32 weights the relative L2 difference of the patch tokens and of the pooled embeddings is of the order of 1e-6 (v1) and 1e-5 (v2).

DOFA is a frozen feature extractor. Its embeddings are meant as input to a downstream model (k-nearest neighbours, linear probe, clustering, change detection by cosine distance), not as physical quantities.

## EXAMPLES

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

## REFERENCES

- Xiong, Z., Wang, Y., Zhang, F., Stewart, A. J., Hanna, J., Borth, D., Papoutsis, I., Le Saux, B., Camps-Valls, G., Zhu, X. X. (2024). Neural Plasticity-Inspired Multimodal Foundation Model for Earth Observation. arXiv:2403.15356.
- Official code: <https://github.com/zhu-xlab/DOFA>; checkpoints: <https://huggingface.co/earthflow/DOFA>.

## SEE ALSO

*[i.group](https://grass.osgeo.org/grass-stable/manuals/i.group.html)*, *[i.pca](https://grass.osgeo.org/grass-stable/manuals/i.pca.html)*, *[r.semantic.label](https://grass.osgeo.org/grass-stable/manuals/r.semantic.label.html)*, *[r.univar](https://grass.osgeo.org/grass-stable/manuals/r.univar.html)*

## AUTHORS

Yann Chemin

<!-- source: i.dofa.opencl.md -->

## DESCRIPTION

*i.dofa.opencl* computes embeddings of the DOFA (Dynamic One-For-All)
remote-sensing foundation model on an OpenCL device (GPU or CPU), for
any set of bands whose centre wavelengths are known: multispectral,
hyperspectral or SAR. DOFA conditions its patch embedding on the band
wavelengths through a small hypernetwork, so one set of weights serves
every sensor.

The module reads the released PyTorch checkpoints directly (no Python,
no PyTorch) and runs the whole encoder in C and OpenCL:

- the wavelength hypernetwork is evaluated **once per run** on the host,
  in double precision, and its output (the patch kernel and bias) is
  kept on the device;
- the generated bias, the position embedding and the class token are
  folded into one token table, added in a single pass;
- the Vision Transformer blocks run as batched GEMMs, with optional
  FP16 storage of the weight matrices (**precision=fp16**, arithmetic
  stays FP32);
- in DOFA v2, LayerScale is folded into the projection and second MLP
  weights at load time.

The current region is cut into tiles of 224 x 224 cells. Each tile is
encoded and the embedding is written as one raster map per channel,
named *&lt;basename&gt;.NNN* (768 channels for the base models, 1024 for
the large ones):

- **type=patch** writes one cell per patch: 14 x 14 cells per tile with
  DOFA v1 (patch 16, cell size 16 x region resolution), 16 x 16 cells per
  tile with DOFA v2 (patch 14, cell size 14 x region resolution);
- **type=pooled** writes one cell per tile (cell size 224 x region
  resolution). With DOFA v1 this is *forward_features* of the official
  code (mean of the patch tokens, then *fc_norm*); with DOFA v2 it is the
  class token after the final norm.

Cells that are NULL in an input band, or lie outside the region in the
last row or column of tiles, are encoded as 0 after normalisation, i.e.
as the band mean. DOFA's patch convolution uses a padding of one pixel,
so a patch token sees its cell shifted by one input pixel to the
north-west.

### Wavelengths

**wavelengths=** gives the centre wavelength of every input band in
micrometres, in the order of **input=** (or of the group). Without it,
the wavelengths are taken from the bands' semantic labels for
Sentinel-2 (*S2_1* to *S2_12*, *S2_8A*) and Landsat 8/9 (*L8_1* to
*L8_9*, *L9_1* to *L9_9*); the module stops with an error when a band
has neither. **-p** prints the bands and wavelengths that would be
used, and exits.

DOFA was pretrained with Sentinel-1 VV/VH given the token wavelength
3.75 (the official README uses 5.405 for inference). Give the value
that matches the downstream model when comparing with published
results.

### Normalisation

DOFA expects each band standardised to zero mean and unit variance.
**normalization=scene** (default) uses the band statistics over the
current region; **normalization=stats** uses **mean=** and **std=**
(one value per band, e.g. the statistics of a training set);
**normalization=none** passes the values through, for bands already
standardised.

### Checkpoints

**model=** selects a released checkpoint (CC-BY-4.0, Hugging Face
repository *earthflow/DOFA*): *base* and *large* (DOFA, ViT-B/16 and
ViT-L/16) or *v2_base* and *v2_large* (DOFA v2, ViT/14 with LayerScale;
default *v2_base*). A missing checkpoint is downloaded into
**weights_dir=** (default `$DOFA_MODELS_DIR`, else `~/models/dofa`)
unless **-d** is given. **checkpoint=** names a checkpoint file
directly. The generation (v1 or v2), width, depth and patch size are
read from the checkpoint itself.

### Device

**device=**, **platform=** and **profile=** choose the OpenCL device and
how it is used. **profile=auto** derives a profile from the device:
*cpu* (host-memory device, kernels without local memory), *igpu* (GPU
sharing host memory, mapped transfers), *dgpu* (GPU with its own
memory) or *egpu* (GPU behind a slow link, pinned staging buffer). A
profile can be forced to compare them; the module fails when a forced
profile cannot run. **batch=** sets the number of tiles encoded per
call: larger batches read the weights fewer times per tile, at the cost
of device memory for the activations. With the base models this is
about 10 MB per tile (v1) and 13 MB per tile (v2) for four bands; the
input and patch-column buffers grow with the number of bands (about
93 MB per tile with 202 bands in v2).

Set the environment variable `I_DOFA_OPENCL_PROFILE=1` to print, at the
end of the run, the time of every kernel with its achieved GFLOP/s,
GB/s and arithmetic intensity (FLOP per byte).
`I_DOFA_OPENCL_DUMP=<dir>` writes the intermediate tensors of the first
batch (generated kernel, embedded tokens, first and last block) as raw
float32 files, for comparison with the PyTorch reference.

## NOTES

The module was checked against the official PyTorch code
(*zhu-xlab/DOFA*, `dofa_v1.py` and `wave_dynamic_layer.py`; for DOFA v2,
the `DOFAViT` class of the first author's TerraTorch fork) with the
scripts in `tests/`: `dofa_reference.py` runs the reference on synthetic
tiles and `compare.py` runs the module on the same tiles in a temporary
GRASS project. With FP32 weights the relative L2 difference of the
patch tokens and of the pooled embeddings is of the order of 1e-6 (v1)
and 1e-5 (v2).

DOFA is a frozen feature extractor. Its embeddings are meant as input to
a downstream model (k-nearest neighbours, linear probe, clustering,
change detection by cosine distance), not as physical quantities.

## EXAMPLES

Patch embeddings of four Sentinel-2 bands at 10 m (160 m cells with
DOFA v1, 140 m with DOFA v2), with scene statistics:

```sh
g.region raster=B02 -p
i.dofa.opencl input=B02,B03,B04,B08 wavelengths=0.49,0.56,0.665,0.842 \
    output=dofa model=v2_base type=patch
```

One embedding per 224 x 224 tile, first eight channels only, FP16
weights on the GPU:

```sh
i.dofa.opencl group=s2 output=dofa_tile type=pooled channels=1-8 \
    precision=fp16 device=gpu
```

Per-kernel profile on a CPU through PoCL:

```sh
I_DOFA_OPENCL_PROFILE=1 i.dofa.opencl input=B02,B03,B04,B08 \
    wavelengths=0.49,0.56,0.665,0.842 output=dofa platform=Portable
```

## REFERENCES

- Xiong, Z., Wang, Y., Zhang, F., Stewart, A. J., Hanna, J., Borth, D.,
  Papoutsis, I., Le Saux, B., Camps-Valls, G., Zhu, X. X. (2024).
  Neural Plasticity-Inspired Multimodal Foundation Model for Earth
  Observation. arXiv:2403.15356.
- Official code: <https://github.com/zhu-xlab/DOFA>; checkpoints:
  <https://huggingface.co/earthflow/DOFA>.

## SEE ALSO

*[i.group](https://grass.osgeo.org/grass-stable/manuals/i.group.html)*,
*[i.pca](https://grass.osgeo.org/grass-stable/manuals/i.pca.html)*,
*[r.semantic.label](https://grass.osgeo.org/grass-stable/manuals/r.semantic.label.html)*,
*[r.univar](https://grass.osgeo.org/grass-stable/manuals/r.univar.html)*

## AUTHORS

Yann Chemin

