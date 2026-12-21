# i.sen2sr.opencl

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/i.sen2sr.opencl`
> **Language**: c, make, python. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Basename for output raster maps, suffixed with the band name 

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| model_dir |  |  |  | auto | Search this directory for the published SEN2SR/SEN2SRLite  |
| scale |  |  |  | 10000 | Reflectance = (value + offset) / scale; use 1 for inputs  |
| offset |  |  |  | 0 | E.g. -1000 for L2A products of processing baseline 04.00 or  |
| overlap |  |  |  | 32 | Overlap between 128 x 128 input tiles in cells (even number) |
| device |  |  |  | auto | OpenCL device type |
| platform |  |  |  |  | Only use OpenCL platforms whose name contains this string  |
| profile |  |  |  | auto | Device profile choosing buffers and kernels |

## Source map

- `main.c`: `find_bundled_model@34`, `named_variant@53`, `default_model_root@66`, `tile_layout@80`, `main@142`
- `mamba_sr.c`: `free_block@51`, `free_scratch@66`, `prepare@84`, `mamba_sr_free@237`
- `nn.c`: `nn_init@49`, `nn_free@95`, `tensor_free@148`, `tensor_read@156`, `tensor_zero@162`, `nn_clamp@459`, `fft2@512`
- `ocl_backend.c`: `ocl_errstr@28`, `ocl_check@72`, `contains_nocase@79`, `ocl_arch_name@205`, `pci_removable@223`, `select_arch@257`, `ocl_free@348`, `ocl_alloc@365`, `staging@405`, `ocl_kernel@483`, `ocl_release@494`
- `pipeline.c`: `path_join@10`, `spec_alloc@15`, `pipeline_load@38`, `pipeline_free@72`, `pipeline_forward@89`
- `resize.c`: `aa_filter@9`, `resize_map_free@81`, `hc_mask_load@89`
- `safetensors.c`: `perr@33`, `skip_ws@40`, `expect@46`, `peek@58`, `parse_string@66`, `parse_int@92`, `parse_int_array@105`, `skip_string_object@130`, `parse_tensor@150`, `st_open@195`, `st_close@271`, `st_find@283`, `half_to_float@293`
- `sen2sr.c`: `spec_for@45`, `have@76`, `is_lite@82`, `bundle_ok@96`, `quote@132`, `run_shell@151`, `download_file@168`, `sen2sr_run@266`, `sen2sr_free@274`, `sen2sr_name@282`
- `sen2sr_full.c`: `have_file@26`, `holds_tensor@32`, `sr_full_detect@43`, `sr_full_load@63`, `sr_full_run@85`, `sr_full_free@92`
- `sen2sr_model.c`: `sr_variant_name@51`, `free_conv@259`, `free_cnn@265`, `aa_filter@308`, `free_resize@369`, `set_bands@389`, `sr_model_free@528`, `now_ms@572`, `report_profile@633`, `feat_half@652`, `fft2@746`, `run_rswir_x2@825`, `run_rgbn_x4@853`, `sr_model_run@869`
- `swin2sr.c`: `free_blk@9`, `free_scratch@78`, `make_maps@93`, `make_mask@131`, `prepare@164`, `swin2sr_free@346`, `swin2sr_forward@369`
- `tests/conftest.py`: `session@37`, `bundled_model@66`, `device_options@81`, `band_options@86`
- `tests/i_sen2sr_opencl_test.py`: `native_univar@15`, `test_overlap_must_be_even@22`, `test_rejects_directory_without_model@32`, `test_rejects_file_that_is_not_safetensors@45`, `test_rgbn_model_refuses_unused_band@59`, `test_main_model_needs_all_bands@72`, `test_auto_with_some_20m_bands_asks_for_all@85`, `test_model_dir_must_hold_requested_model@96`, `rgbn_run@112`, `test_auto_with_10m_bands_uses_rgbn@121`, `test_rgbn_region_is_not_changed@129`, `test_rgbn_output_grid@138`, `test_rgbn_keeps_input_units@153`, `test_rgbn_null_input_cell_gives_null_block@163`, `test_existing_output_needs_overwrite@178`, `test_main_model_all_bands@186`, `test_rswir_model_on_request@203`, `test_custom_model_dir_is_used@226`, `test_rejects_invalid_device_option@240`, `test_profiles_match_default@253`, `full_model_dir@275`, `test_full_model@283`
- `tests/reference_compare.py`: `tile_layout@39`, `main@52`

## Documentation found in the project

<!-- source: i.sen2sr.opencl.html -->

## DESCRIPTION

*i.sen2sr.opencl* increases the spatial resolution of Sentinel-2 bands with the SEN2SR super-resolution models, returning the same bands on a finer grid. It runs both the full SEN2SR network (MambaSR for the 10 m bands and two Swin2SR stages for reference and fusion) and the "Lite" (convolutional) SEN2SRLite networks on an OpenCL device (GPU or CPU), reading the published model weights directly. Neither Python nor PyTorch is needed at run time.

SEN2SR is designed to be radiometrically consistent: after the neural network has added spatial detail, a hard constraint replaces the low spatial frequencies of the output with those of the input. Averaging the output back to the input grid therefore gives the input reflectances again, and the result can be used for quantitative work such as spectral indices.

The three SEN2SRLite models are installed with the module and chosen with the **model** option:

- **main**: all ten 10 m and 20 m bands to 2.5 m. The 20 m bands are first brought to 10 m, the 10 m bands (B02, B03, B04, B08) are super-resolved to 2.5 m, and a fusion network transfers their detail to the 20 m bands.
- **rgbn_x4**: the four 10 m bands (B02, B03, B04, B08) to 2.5 m.
- **rswir_x2**: the six 20 m bands (B05, B06, B07, B8A, B11, B12) to 10 m, guided by the four 10 m bands.

The full SEN2SR model is selected with **model**=*full*. It takes all ten bands to 2.5 m: a reference Swin2SR stage first brings the 20 m bands to 10 m, the MambaSR RGBN stage super-resolves B04, B03, B02 and B08 by a factor of four, and a fusion Swin2SR stage transfers their detail to the upsampled 20 m bands. Three Fourier hard constraints keep the low spatial frequencies of the input.

With **model**=*auto*, the default, a Lite model follows the bands given: **main** if any 20 m band is given, **rgbn_x4** otherwise. **rswir_x2** produces a different result, the 20 m bands on the 10 m grid, and is only used when requested. **full** is only used when explicitly named.

Each band is given through its own option: **blue** (B02), **green** (B03), **red** (B04), **nir** (B08), **rededge1** (B05), **rededge2** (B06), **rededge3** (B07), **nir08** (B8A), **swir16** (B11) and **swir22** (B12), following the STAC common band names. The four 10 m bands are always needed. The six 20 m bands are all needed by **main** and **rswir_x2** and refused by **rgbn_x4**: a band is never silently ignored.

The output maps are named after **output**, suffixed with the band name, e.g. `output_B02`. They cover the current computational region with cells 4 times smaller (2 times for **rswir_x2**, whose output is on the 10 m grid of the region). The computational region itself is not changed. Output values are in the units of the input, as floating point (FCELL) maps with the colour table of the matching input band.

### Models

The weights are those published under the CC0 licence at [huggingface.co/tacofoundation/SEN2SR](https://huggingface.co/tacofoundation/SEN2SR). The three Lite bundles (`SEN2SRLite/main`, `SEN2SRLite/NonReference_RGBN_x4` and `SEN2SRLite/Reference_RSWIR_x2`), about 15 MB in total, are installed with the module in its `etc` directory (`models/main`, `models/rgbn_x4`, `models/rswir_x2`).

**model_dir** is the root directory under which the published bundles are searched. It defaults to `$HOME/models/`, where the known layouts are `SEN2SR/SEN2SR/main` for the full model and `SEN2SR/SEN2SRLite/<variant>` for the Lite models. If the requested bundle is not found there, it is downloaded from Hugging Face into that directory (curl or wget is needed); when no download is possible, the installed Lite weights are used as a fallback. For a directory holding one variant directly, `model.safetensor` and `hard_constraint.safetensor` are needed, plus `sr_model`, `sr_hard_constraint`, `f2_model` and `f2_hard_constraint` for the main and full models. The variant is recognised from the files; if **model** is also set, the directory must hold that variant. The full model needs about 384 MB of weights and runs in single precision.

### Input values

The models work on surface reflectance (Sentinel-2 L2A) in the 0-1 range. Input values are converted with reflectance = (value + **offset**) / **scale** and the outputs are converted back to the input units. The defaults (**scale**=10000, **offset**=0) match L2A digital numbers from processing baselines before 04.00. For baseline 04.00 and later (products from 25 January 2022), set **offset**=-1000. For inputs already in reflectance, set **scale**=1.

Almost all Sentinel-2 L2A data in use today is of baseline 04.00 or later, so **offset**=-1000 is usually needed: with the default, every reflectance is 0.1 too high and the output is wrong. The default is right only for older products and for bands imported with *r.in.sentinel* and its **o** flag, which already removes the offset.

Input NULL cells are passed to the network as zero reflectance, as in the reference implementation. The output cells they cover are set to NULL in all output bands, so that no invented values are returned.

## NOTES

### Region and grid

The models are trained on 10 m Sentinel-2 cells. The current region must therefore be on the 10 m grid of the scene, and the module warns if the region resolution is not 10 m. The 20 m bands are read on that 10 m grid (each 20 m cell covers 2 x 2 region cells). For the **main** and **rswir_x2** models, the region must also be aligned with the 20 m cells: the model rebuilds the 20 m grid from the region origin, and the module warns when a 20 m input map is not aligned with the region. A suitable region is set in two steps: align the extent with a 20 m band, which also sets a 20 m resolution, then refine the resolution to 10 m, which keeps the extent:

<div class="code">

    g.region n=4845000 s=4840000 w=375000 e=380000 align=B11
    g.region res=10

</div>

### Tiling

The networks work on tiles of 128 x 128 region cells, the size they were trained on and the only size their hard-constraint filters are defined for. Larger regions are processed in tiles overlapping by **overlap** cells (32 by default, as in the reference `predict_large()`); the last tile along each axis is moved back to end on the region edge. Neighbouring tiles hand over in the middle of their overlap, so that no output cell comes from within **overlap**/2 cells of an inner tile edge. Regions smaller than a tile, or with an odd number of rows or columns, are padded by repeating the last row and column. The tile origins are kept on even cells so that they stay on the 20 m grid, which is why **overlap** must be even.

### OpenCL device

With **device**=auto, the first GPU is used, or a CPU device if there is no GPU. **device**=gpu or **device**=cpu forces the choice. **platform** restricts the search to OpenCL platforms whose name contains the given text, e.g. `rusticl`, `Clover`, `AMD` or `Portable` (PoCL, CPU). If the kernels do not build on one device, the next candidate is tried. The kernels need OpenCL 1.1 in single precision.

The device memory needed is about 50 MiB for **rgbn_x4**, 15 MiB for **rswir_x2**, 200 MiB for **main** and over 1 GiB for **full**, whose Swin2SR fusion stage works at 2.5 m. On the host, one row of tiles of output is held in memory, about 800 MiB for the ten bands of a full 10980 x 10980 cell Sentinel-2 granule (proportionally less for narrower regions).

### Device profile

The **profile** chooses how buffers are allocated and which convolution kernel runs, to suit the device:

- *cpu*: a device working in host memory, such as PoCL. Buffers are mapped instead of copied, and the convolutions use a kernel that computes 8 neighbouring pixels per work-item with 8-wide vector loads along the row; on a 4-core laptop CPU it runs the convolutions about 6 times faster than the GPU kernel.
- *igpu*: a GPU sharing host memory (integrated graphics, APU). Transfers map the buffers instead of copying them; the driver places the buffers (on Intel, buffers allocated in host memory slowed the kernels by about 15 %).
- *dgpu*: a GPU with its own memory on internal PCI Express. Buffers live in device memory.
- *egpu*: a GPU behind a slow link, such as a Thunderbolt or USB4 enclosure. Buffers live in device memory and large transfers go through a pinned staging buffer.

With **profile**=*auto* the profile is detected: *cpu* for a CPU device, *igpu* for a GPU that reports unified memory, *egpu* for a GPU whose PCI function Linux marks as removable (when the driver reports its PCI address), *dgpu* otherwise. The chosen profile and the reason are printed. Every profile gives the same result to rounding.

Feature maps are stored in single precision. Network arithmetic is single precision in every case.

`I_SEN2SR_OPENCL_PROFILE=1` prints, for each OpenCL kernel, the event time and the wall-clock time (some drivers, such as rusticl on Intel iris, report wrong event times), and for the convolutions the achieved GFLOP/s.

### Performance

With PoCL on a 4-core laptop CPU (Intel i7-1165G7), one 128 x 128 tile takes about 0.35 s with **rgbn_x4**, 0.2 s with **rswir_x2** and 5 s with **main**. With the default overlap, a 10 x 10 km area (1000 x 1000 cells) is about 120 tiles. The work is dominated by convolutions, which a GPU runs much faster than a CPU, especially for **main**.

On an AMD Radeon Pro WX 7100 GPU (Polaris, 16 GiB, Mesa rusticl), the same 10 x 10 km area takes 3.8 s with **rgbn_x4**, 1.9 s with **rswir_x2** and 22 s with **main**, reading and writing the maps included: about 0.03 s, 0.016 s and 0.18 s per tile, 11 to 27 times faster than the laptop CPU.

### Accuracy

The module reproduces the sen2sr PyTorch package: on the example data shipped with each model, tiled into a 256 x 256 cell image, the outputs of all three variants agree with PyTorch to within 2e-6 in reflectance, tile stitching included. The script `tests/reference_compare.py` in the source tree repeats this check.

## EXAMPLES

### All bands to 2.5 m

Super-resolve an L2A scene of processing baseline 04.00 or later, imported with *r.import* (map names are illustrative), on a 5 x 5 km area:

<div class="code">

    g.region n=4845000 s=4840000 w=375000 e=380000 align=T31TCJ_B11
    g.region res=10
    i.sen2sr.opencl blue=T31TCJ_B02 green=T31TCJ_B03 red=T31TCJ_B04 \
        nir=T31TCJ_B08 rededge1=T31TCJ_B05 rededge2=T31TCJ_B06 \
        rededge3=T31TCJ_B07 nir08=T31TCJ_B8A swir16=T31TCJ_B11 \
        swir22=T31TCJ_B12 offset=-1000 output=T31TCJ_sr
    d.rgb red=T31TCJ_sr_B04 green=T31TCJ_sr_B03 blue=T31TCJ_sr_B02

</div>

### Full SEN2SR

With **model**=*full* the Mamba/Swin network is used instead of the bundled Lite `main` network. The full weights are downloaded into `$HOME/models/` on first use; give **model_dir** to use another copy:

<div class="code">

    i.sen2sr.opencl blue=T31TCJ_B02 green=T31TCJ_B03 red=T31TCJ_B04 \
        nir=T31TCJ_B08 rededge1=T31TCJ_B05 rededge2=T31TCJ_B06 \
        rededge3=T31TCJ_B07 nir08=T31TCJ_B8A swir16=T31TCJ_B11 \
        swir22=T31TCJ_B12 offset=-1000 output=T31TCJ_full model=full

</div>

### RGB and NIR only

With the four 10 m bands only, the **rgbn_x4** model is used:

<div class="code">

    i.sen2sr.opencl blue=B02 green=B03 red=B04 nir=B08 offset=-1000 \
        output=rgbn

</div>

### 20 m bands to 10 m

<div class="code">

    i.sen2sr.opencl blue=B02 green=B03 red=B04 nir=B08 rededge1=B05 \
        rededge2=B06 rededge3=B07 nir08=B8A swir16=B11 swir22=B12 \
        model=rswir_x2 offset=-1000 output=s2_10m

</div>

## REFERENCES

Aybar, C., Contreras, J., et al. SEN2SR: a radiometrically and spatially consistent super-resolution framework for Sentinel-2. Preprint, [SSRN 5247739](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5247739).

SEN2SR source code: [github.com/ESAOpenSR/sen2sr](https://github.com/ESAOpenSR/sen2sr)

## SEE ALSO

*[i.fusion.hpf](i.fusion.hpf.html), [i.pansharpen](i.pansharpen.html), [i.sentinel.import](i.sentinel.import.html), [r.in.sentinel](r.in.sentinel.html), [r.resamp.interp](r.resamp.interp.html)*

## AUTHORS

Yann Chemin

<!-- source: i.sen2sr.opencl.md -->

## DESCRIPTION

*i.sen2sr.opencl* increases the spatial resolution of Sentinel-2 bands
with the SEN2SR super-resolution models, returning the same bands on a
finer grid. It runs both the full SEN2SR network (MambaSR for the 10 m
bands and two Swin2SR stages for reference and fusion) and the "Lite"
(convolutional) SEN2SRLite networks on an OpenCL device (GPU or CPU),
reading the published model weights directly. Neither Python nor
PyTorch is needed at run time.

SEN2SR is designed to be radiometrically consistent: after the neural
network has added spatial detail, a hard constraint replaces the low
spatial frequencies of the output with those of the input. Averaging the
output back to the input grid therefore gives the input reflectances
again, and the result can be used for quantitative work such as spectral
indices.

The three SEN2SRLite models are installed with the module and chosen
with the **model** option:

- **main**: all ten 10 m and 20 m bands to 2.5 m. The 20 m bands are
  first brought to 10 m, the 10 m bands (B02, B03, B04, B08) are
  super-resolved to 2.5 m, and a fusion network transfers their detail
  to the 20 m bands.
- **rgbn_x4**: the four 10 m bands (B02, B03, B04, B08) to 2.5 m.
- **rswir_x2**: the six 20 m bands (B05, B06, B07, B8A, B11, B12) to
  10 m, guided by the four 10 m bands.

The full SEN2SR model is selected with **model**=*full*. It takes all
ten bands to 2.5 m: a reference Swin2SR stage first brings the 20 m
bands to 10 m, the MambaSR RGBN stage super-resolves B04, B03, B02 and
B08 by a factor of four, and a fusion Swin2SR stage transfers their
detail to the upsampled 20 m bands. Three Fourier hard constraints keep
the low spatial frequencies of the input.

With **model**=*auto*, the default, a Lite model follows the bands given:
**main** if any 20 m band is given, **rgbn_x4** otherwise. **rswir_x2**
produces a different result, the 20 m bands on the 10 m grid, and is
only used when requested. **full** is only used when explicitly named.

Each band is given through its own option: **blue** (B02), **green**
(B03), **red** (B04), **nir** (B08), **rededge1** (B05), **rededge2**
(B06), **rededge3** (B07), **nir08** (B8A), **swir16** (B11) and
**swir22** (B12), following the STAC common band names. The four 10 m
bands are always needed. The six 20 m bands are all needed by **main**
and **rswir_x2** and refused by **rgbn_x4**: a band is never silently
ignored.

The output maps are named after **output**, suffixed with the band name,
e.g. `output_B02`. They cover the current computational region with cells
4 times smaller (2 times for **rswir_x2**, whose output is on
the 10 m grid of the region). The computational region itself is not
changed. Output values are in the units of the input, as floating point
(FCELL) maps with the colour table of the matching input band.

### Models

The weights are those published under the CC0 licence at
[huggingface.co/tacofoundation/SEN2SR](https://huggingface.co/tacofoundation/SEN2SR).
The three Lite bundles (`SEN2SRLite/main`,
`SEN2SRLite/NonReference_RGBN_x4` and
`SEN2SRLite/Reference_RSWIR_x2`), about 15 MB in total, are installed
with the module in its `etc` directory (`models/main`,
`models/rgbn_x4`, `models/rswir_x2`).

**model_dir** is the root directory under which the published bundles
are searched. It defaults to `$HOME/models/`, where the known layouts
are `SEN2SR/SEN2SR/main` for the full model and
`SEN2SR/SEN2SRLite/<variant>` for the Lite models. If the requested
bundle is not found there, it is downloaded from Hugging Face into that
directory (curl or wget is needed); when no download is possible, the
installed Lite weights are used as a fallback. For a directory holding
one variant directly, `model.safetensor` and
`hard_constraint.safetensor` are needed, plus `sr_model`,
`sr_hard_constraint`, `f2_model` and `f2_hard_constraint` for the main
and full models. The variant is recognised from the files; if **model**
is also set, the directory must hold that variant. The full model needs
about 384 MB of weights and runs in single precision.

### Input values

The models work on surface reflectance (Sentinel-2 L2A) in the 0-1
range. Input values are converted with reflectance = (value +
**offset**) / **scale** and the outputs are converted back to the input
units. The defaults (**scale**=10000, **offset**=0) match L2A digital
numbers from processing baselines before 04.00. For baseline 04.00 and
later (products from 25 January 2022), set **offset**=-1000. For inputs
already in reflectance, set **scale**=1.

Almost all Sentinel-2 L2A data in use today is of baseline 04.00 or
later, so **offset**=-1000 is usually needed: with the default, every
reflectance is 0.1 too high and the output is wrong. The default is right
only for older products and for bands imported with *r.in.sentinel* and
its **o** flag, which already removes the offset.

Input NULL cells are passed to the network as zero reflectance, as in
the reference implementation. The output cells they cover are set to
NULL in all output bands, so that no invented values are returned.

## NOTES

### Region and grid

The models are trained on 10 m Sentinel-2 cells. The current region must
therefore be on the 10 m grid of the scene, and the module warns if the
region resolution is not 10 m. The 20 m bands are read on that 10 m grid
(each 20 m cell covers 2 x 2 region cells). For the **main** and
**rswir_x2** models, the region must also be aligned with the
20 m cells: the model rebuilds the 20 m grid from the region origin, and
the module warns when a 20 m input map is not aligned with the region.
A suitable region is set in two steps: align the extent with a 20 m band,
which also sets a 20 m resolution, then refine the resolution to 10 m,
which keeps the extent:

```sh
g.region n=4845000 s=4840000 w=375000 e=380000 align=B11
g.region res=10
```

### Tiling

The networks work on tiles of 128 x 128 region cells, the size they
were trained on and the only size their hard-constraint filters are
defined for. Larger regions are processed in tiles overlapping by
**overlap** cells (32 by default, as in the reference
`predict_large()`); the last tile along each axis is moved back to end
on the region edge. Neighbouring tiles hand over in the middle of their
overlap, so that no output cell comes from within **overlap**/2 cells of
an inner tile edge. Regions smaller than a tile, or with an
odd number of rows or columns, are padded by repeating the last row and
column. The tile origins are kept on even cells so that they stay on the
20 m grid, which is why **overlap** must be even.

### OpenCL device

With **device**=auto, the first GPU is used, or a CPU device if there is
no GPU. **device**=gpu or **device**=cpu forces the choice.
**platform** restricts the search to OpenCL platforms whose name
contains the given text, e.g. `rusticl`, `Clover`, `AMD` or `Portable`
(PoCL, CPU). If the kernels do not build on one device, the next
candidate is tried. The kernels need OpenCL 1.1 in single precision.

The device memory needed is about 50 MiB for **rgbn_x4**,
15 MiB for **rswir_x2**, 200 MiB for **main** and over 1 GiB for
**full**, whose Swin2SR fusion stage works at 2.5 m. On the host, one row of tiles of output is held
in memory, about 800 MiB for the ten bands of a full 10980 x 10980 cell
Sentinel-2 granule (proportionally less for narrower regions).

### Device profile

The **profile** chooses how buffers are allocated and which convolution
kernel runs, to suit the device:

- *cpu*: a device working in host memory, such as PoCL. Buffers are
  mapped instead of copied, and the convolutions use a kernel that
  computes 8 neighbouring pixels per work-item with 8-wide vector loads
  along the row; on a 4-core laptop CPU it runs the convolutions about
  6 times faster than the GPU kernel.
- *igpu*: a GPU sharing host memory (integrated graphics, APU). Transfers
  map the buffers instead of copying them; the driver places the
  buffers (on Intel, buffers allocated in host memory slowed the
  kernels by about 15 %).
- *dgpu*: a GPU with its own memory on internal PCI Express. Buffers
  live in device memory.
- *egpu*: a GPU behind a slow link, such as a Thunderbolt or USB4
  enclosure. Buffers live in device memory and large transfers go
  through a pinned staging buffer.

With **profile**=*auto* the profile is detected: *cpu* for a CPU
device, *igpu* for a GPU that reports unified memory, *egpu* for a GPU
whose PCI function Linux marks as removable (when the driver reports
its PCI address), *dgpu* otherwise. The chosen profile and the reason
are printed. Every profile gives the same result to rounding.

Feature maps are stored in single precision. Network arithmetic is
single precision in every case.

`I_SEN2SR_OPENCL_PROFILE=1` prints, for each OpenCL kernel, the event
time and the wall-clock time (some drivers, such as rusticl on Intel
iris, report wrong event times), and for the convolutions the achieved
GFLOP/s.

### Performance

With PoCL on a 4-core laptop CPU (Intel i7-1165G7), one 128 x 128 tile
takes about 0.35 s with **rgbn_x4**, 0.2 s with
**rswir_x2** and 5 s with **main**. With the default overlap,
a 10 x 10 km area (1000 x 1000 cells) is about 120 tiles. The work is
dominated by convolutions, which a GPU runs much faster than a CPU,
especially for **main**.

On an AMD Radeon Pro WX 7100 GPU (Polaris, 16 GiB, Mesa rusticl), the
same 10 x 10 km area takes 3.8 s with **rgbn_x4**, 1.9 s
with **rswir_x2** and 22 s with **main**, reading and writing
the maps included: about 0.03 s, 0.016 s and 0.18 s per tile, 11 to 27
times faster than the laptop CPU.

### Accuracy

The module reproduces the sen2sr PyTorch package: on the example data
shipped with each model, tiled into a 256 x 256 cell image, the outputs
of all three variants agree with PyTorch to within 2e-6 in reflectance,
tile stitching included.
The script `tests/reference_compare.py` in the source tree repeats this
check.

## EXAMPLES

### All bands to 2.5 m

Super-resolve an L2A scene of processing baseline 04.00 or later,
imported with *r.import* (map names are illustrative), on a 5 x 5 km
area:

```sh
g.region n=4845000 s=4840000 w=375000 e=380000 align=T31TCJ_B11
g.region res=10
i.sen2sr.opencl blue=T31TCJ_B02 green=T31TCJ_B03 red=T31TCJ_B04 \
    nir=T31TCJ_B08 rededge1=T31TCJ_B05 rededge2=T31TCJ_B06 \
    rededge3=T31TCJ_B07 nir08=T31TCJ_B8A swir16=T31TCJ_B11 \
    swir22=T31TCJ_B12 offset=-1000 output=T31TCJ_sr
d.rgb red=T31TCJ_sr_B04 green=T31TCJ_sr_B03 blue=T31TCJ_sr_B02
```

### Full SEN2SR

With **model**=*full* the Mamba/Swin network is used instead of the
bundled Lite `main` network. The full weights are downloaded into
`$HOME/models/` on first use; give **model_dir** to use another copy:

```sh
i.sen2sr.opencl blue=T31TCJ_B02 green=T31TCJ_B03 red=T31TCJ_B04 \
    nir=T31TCJ_B08 rededge1=T31TCJ_B05 rededge2=T31TCJ_B06 \
    rededge3=T31TCJ_B07 nir08=T31TCJ_B8A swir16=T31TCJ_B11 \
    swir22=T31TCJ_B12 offset=-1000 output=T31TCJ_full model=full
```

### RGB and NIR only

With the four 10 m bands only, the **rgbn_x4** model is used:

```sh
i.sen2sr.opencl blue=B02 green=B03 red=B04 nir=B08 offset=-1000 \
    output=rgbn
```

### 20 m bands to 10 m

```sh
i.sen2sr.opencl blue=B02 green=B03 red=B04 nir=B08 rededge1=B05 \
    rededge2=B06 rededge3=B07 nir08=B8A swir16=B11 swir22=B12 \
    model=rswir_x2 offset=-1000 output=s2_10m
```

## REFERENCES

Aybar, C., Contreras, J., et al. SEN2SR: a radiometrically and
spatially consistent super-resolution framework for Sentinel-2.
Preprint,
[SSRN 5247739](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5247739).

SEN2SR source code:
[github.com/ESAOpenSR/sen2sr](https://github.com/ESAOpenSR/sen2sr)

## SEE ALSO

*[i.fusion.hpf](i.fusion.hpf.md), [i.pansharpen](i.pansharpen.md),
[i.sentinel.import](i.sentinel.import.md), [r.in.sentinel](r.in.sentinel.md),
[r.resamp.interp](r.resamp.interp.md)*

## AUTHORS

Yann Chemin

