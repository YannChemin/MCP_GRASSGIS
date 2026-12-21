<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.sen2sr.opencl*** - Super-resolves Sentinel-2 bands with the full SEN2SR or the SEN2SRLite models on an OpenCL device.

## KEYWORDS

[imagery](imagery.html), [super resolution](topic_super_resolution.html), [Sentinel](keywords.html#Sentinel), [deep learning](keywords.html#deep%20learning), [GPU](keywords.html#GPU), [OpenCL](keywords.html#OpenCL)

## SYNOPSIS

<div id="name">

**i.sen2sr.opencl**  

</div>

**i.sen2sr.opencl --help**  

<div id="synopsis">

**i.sen2sr.opencl** **blue**=*name* **green**=*name* **red**=*name* \[**rededge1**=*name*\] \[**rededge2**=*name*\] \[**rededge3**=*name*\] **nir**=*name* \[**nir08**=*name*\] \[**swir16**=*name*\] \[**swir22**=*name*\] **output**=*basename* \[**model**=*string*\] \[**model_dir**=*name*\] \[**scale**=*float*\] \[**offset**=*float*\] \[**overlap**=*integer*\] \[**device**=*string*\] \[**platform**=*string*\] \[**profile**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**blue**=*name* **\[required\]**  
Sentinel-2 B02 (blue, 10 m)

**green**=*name* **\[required\]**  
Sentinel-2 B03 (green, 10 m)

**red**=*name* **\[required\]**  
Sentinel-2 B04 (red, 10 m)

**rededge1**=*name*  
Sentinel-2 B05 (red edge 1, 20 m)

**rededge2**=*name*  
Sentinel-2 B06 (red edge 2, 20 m)

**rededge3**=*name*  
Sentinel-2 B07 (red edge 3, 20 m)

**nir**=*name* **\[required\]**  
Sentinel-2 B08 (NIR, 10 m)

**nir08**=*name*  
Sentinel-2 B8A (narrow NIR, 20 m)

**swir16**=*name*  
Sentinel-2 B11 (SWIR 1.6 um, 20 m)

**swir22**=*name*  
Sentinel-2 B12 (SWIR 2.2 um, 20 m)

**output**=*basename* **\[required\]**  
Basename for output raster maps, suffixed with the band name (e.g. \_B02)

**model**=*string*  
SEN2SR model

The three Lite models are installed with the module; full needs the SEN2SR weights in model_dir; auto uses main when 20 m bands are given, else rgbn_x4

Options: *auto, main, rgbn_x4, rswir_x2, full*

Default: *auto*

**auto**: main if any 20 m band is given, else rgbn_x4

**main**: SEN2SRLite: all 10 bands to 2.5 m

**rgbn_x4**: SEN2SRLite: B02, B03, B04, B08 to 2.5 m

**rswir_x2**: SEN2SRLite: 20 m bands to 10 m, guided by the 10 m bands

**full**: Full SEN2SR (MambaSR and Swin2SR): all 10 bands to 2.5 m

**model_dir**=*name*  
Root directory of SEN2SR model weights

Search this directory for the published SEN2SR/SEN2SRLite bundles (default: \$HOME/models/); a missing requested bundle is downloaded here from huggingface.co/tacofoundation/SEN2SR

Default: */home/yann/models*

**scale**=*float*  
Scale factor of the input values

Reflectance = (value + offset) / scale; use 1 for inputs already in reflectance

Default: *10000*

**offset**=*float*  
Offset added to the input values before scaling

E.g. -1000 for L2A products of processing baseline 04.00 or later; outputs are returned in the input units

Default: *0*

**overlap**=*integer*  
Overlap between 128 x 128 input tiles in cells (even number)

Options: *0-96*

Default: *32*

**device**=*string*  
OpenCL device type

Options: *auto, gpu, cpu*

Default: *auto*

**platform**=*string*  
Only use OpenCL platforms whose name contains this string (case-insensitive)

**profile**=*string*  
Device profile choosing buffers and kernels

Options: *auto, cpu, igpu, dgpu, egpu*

Default: *auto*

**auto**: Detect from the device

**cpu**: Host-memory device (PoCL): mapped buffers, CPU kernel

**igpu**: GPU sharing host memory: mapped transfers

**dgpu**: GPU with its own memory on internal PCIe

**egpu**: GPU behind a slow link (Thunderbolt, remote): pinned staging

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#models" class="toc">Models</a>
  - <a href="#input-values" class="toc">Input values</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#region-and-grid" class="toc">Region and grid</a>
  - <a href="#tiling" class="toc">Tiling</a>
  - <a href="#opencl-device" class="toc">OpenCL device</a>
  - <a href="#device-profile" class="toc">Device profile</a>
  - <a href="#performance" class="toc">Performance</a>
  - <a href="#accuracy" class="toc">Accuracy</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#all-bands-to-2.5-m" class="toc">All bands to 2.5 m</a>
  - <a href="#full-sen2sr" class="toc">Full SEN2SR</a>
  - <a href="#rgb-and-nir-only" class="toc">RGB and NIR only</a>
  - <a href="#20-m-bands-to-10-m" class="toc">20 m bands to 10 m</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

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

### <span id="models">Models</span>

The weights are those published under the CC0 licence at [huggingface.co/tacofoundation/SEN2SR](https://huggingface.co/tacofoundation/SEN2SR). The three Lite bundles (`SEN2SRLite/main`, `SEN2SRLite/NonReference_RGBN_x4` and `SEN2SRLite/Reference_RSWIR_x2`), about 15 MB in total, are installed with the module in its `etc` directory (`models/main`, `models/rgbn_x4`, `models/rswir_x2`).

**model_dir** is the root directory under which the published bundles are searched. It defaults to `$HOME/models/`, where the known layouts are `SEN2SR/SEN2SR/main` for the full model and `SEN2SR/SEN2SRLite/<variant>` for the Lite models. If the requested bundle is not found there, it is downloaded from Hugging Face into that directory (curl or wget is needed); when no download is possible, the installed Lite weights are used as a fallback. For a directory holding one variant directly, `model.safetensor` and `hard_constraint.safetensor` are needed, plus `sr_model`, `sr_hard_constraint`, `f2_model` and `f2_hard_constraint` for the main and full models. The variant is recognised from the files; if **model** is also set, the directory must hold that variant. The full model needs about 384 MB of weights and runs in single precision.

### <span id="input-values">Input values</span>

The models work on surface reflectance (Sentinel-2 L2A) in the 0-1 range. Input values are converted with reflectance = (value + **offset**) / **scale** and the outputs are converted back to the input units. The defaults (**scale**=10000, **offset**=0) match L2A digital numbers from processing baselines before 04.00. For baseline 04.00 and later (products from 25 January 2022), set **offset**=-1000. For inputs already in reflectance, set **scale**=1.

Almost all Sentinel-2 L2A data in use today is of baseline 04.00 or later, so **offset**=-1000 is usually needed: with the default, every reflectance is 0.1 too high and the output is wrong. The default is right only for older products and for bands imported with *r.in.sentinel* and its **o** flag, which already removes the offset.

Input NULL cells are passed to the network as zero reflectance, as in the reference implementation. The output cells they cover are set to NULL in all output bands, so that no invented values are returned.

## <span id="notes">NOTES</span>

### <span id="region-and-grid">Region and grid</span>

The models are trained on 10 m Sentinel-2 cells. The current region must therefore be on the 10 m grid of the scene, and the module warns if the region resolution is not 10 m. The 20 m bands are read on that 10 m grid (each 20 m cell covers 2 x 2 region cells). For the **main** and **rswir_x2** models, the region must also be aligned with the 20 m cells: the model rebuilds the 20 m grid from the region origin, and the module warns when a 20 m input map is not aligned with the region. A suitable region is set in two steps: align the extent with a 20 m band, which also sets a 20 m resolution, then refine the resolution to 10 m, which keeps the extent:

<div class="code">

    g.region n=4845000 s=4840000 w=375000 e=380000 align=B11
    g.region res=10

</div>

### <span id="tiling">Tiling</span>

The networks work on tiles of 128 x 128 region cells, the size they were trained on and the only size their hard-constraint filters are defined for. Larger regions are processed in tiles overlapping by **overlap** cells (32 by default, as in the reference `predict_large()`); the last tile along each axis is moved back to end on the region edge. Neighbouring tiles hand over in the middle of their overlap, so that no output cell comes from within **overlap**/2 cells of an inner tile edge. Regions smaller than a tile, or with an odd number of rows or columns, are padded by repeating the last row and column. The tile origins are kept on even cells so that they stay on the 20 m grid, which is why **overlap** must be even.

### <span id="opencl-device">OpenCL device</span>

With **device**=auto, the first GPU is used, or a CPU device if there is no GPU. **device**=gpu or **device**=cpu forces the choice. **platform** restricts the search to OpenCL platforms whose name contains the given text, e.g. `rusticl`, `Clover`, `AMD` or `Portable` (PoCL, CPU). If the kernels do not build on one device, the next candidate is tried. The kernels need OpenCL 1.1 in single precision.

The device memory needed is about 50 MiB for **rgbn_x4**, 15 MiB for **rswir_x2**, 200 MiB for **main** and over 1 GiB for **full**, whose Swin2SR fusion stage works at 2.5 m. On the host, one row of tiles of output is held in memory, about 800 MiB for the ten bands of a full 10980 x 10980 cell Sentinel-2 granule (proportionally less for narrower regions).

### <span id="device-profile">Device profile</span>

The **profile** chooses how buffers are allocated and which convolution kernel runs, to suit the device:

- *cpu*: a device working in host memory, such as PoCL. Buffers are mapped instead of copied, and the convolutions use a kernel that computes 8 neighbouring pixels per work-item with 8-wide vector loads along the row; on a 4-core laptop CPU it runs the convolutions about 6 times faster than the GPU kernel.
- *igpu*: a GPU sharing host memory (integrated graphics, APU). Transfers map the buffers instead of copying them; the driver places the buffers (on Intel, buffers allocated in host memory slowed the kernels by about 15 %).
- *dgpu*: a GPU with its own memory on internal PCI Express. Buffers live in device memory.
- *egpu*: a GPU behind a slow link, such as a Thunderbolt or USB4 enclosure. Buffers live in device memory and large transfers go through a pinned staging buffer.

With **profile**=*auto* the profile is detected: *cpu* for a CPU device, *igpu* for a GPU that reports unified memory, *egpu* for a GPU whose PCI function Linux marks as removable (when the driver reports its PCI address), *dgpu* otherwise. The chosen profile and the reason are printed. Every profile gives the same result to rounding.

Feature maps are stored in single precision. Network arithmetic is single precision in every case.

`I_SEN2SR_OPENCL_PROFILE=1` prints, for each OpenCL kernel, the event time and the wall-clock time (some drivers, such as rusticl on Intel iris, report wrong event times), and for the convolutions the achieved GFLOP/s.

### <span id="performance">Performance</span>

With PoCL on a 4-core laptop CPU (Intel i7-1165G7), one 128 x 128 tile takes about 0.35 s with **rgbn_x4**, 0.2 s with **rswir_x2** and 5 s with **main**. With the default overlap, a 10 x 10 km area (1000 x 1000 cells) is about 120 tiles. The work is dominated by convolutions, which a GPU runs much faster than a CPU, especially for **main**.

On an AMD Radeon Pro WX 7100 GPU (Polaris, 16 GiB, Mesa rusticl), the same 10 x 10 km area takes 3.8 s with **rgbn_x4**, 1.9 s with **rswir_x2** and 22 s with **main**, reading and writing the maps included: about 0.03 s, 0.016 s and 0.18 s per tile, 11 to 27 times faster than the laptop CPU.

### <span id="accuracy">Accuracy</span>

The module reproduces the sen2sr PyTorch package: on the example data shipped with each model, tiled into a 256 x 256 cell image, the outputs of all three variants agree with PyTorch to within 2e-6 in reflectance, tile stitching included. The script `tests/reference_compare.py` in the source tree repeats this check.

## <span id="examples">EXAMPLES</span>

### <span id="all-bands-to-2.5-m">All bands to 2.5 m</span>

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

### <span id="full-sen2sr">Full SEN2SR</span>

With **model**=*full* the Mamba/Swin network is used instead of the bundled Lite `main` network. The full weights are downloaded into `$HOME/models/` on first use; give **model_dir** to use another copy:

<div class="code">

    i.sen2sr.opencl blue=T31TCJ_B02 green=T31TCJ_B03 red=T31TCJ_B04 \
        nir=T31TCJ_B08 rededge1=T31TCJ_B05 rededge2=T31TCJ_B06 \
        rededge3=T31TCJ_B07 nir08=T31TCJ_B8A swir16=T31TCJ_B11 \
        swir22=T31TCJ_B12 offset=-1000 output=T31TCJ_full model=full

</div>

### <span id="rgb-and-nir-only">RGB and NIR only</span>

With the four 10 m bands only, the **rgbn_x4** model is used:

<div class="code">

    i.sen2sr.opencl blue=B02 green=B03 red=B04 nir=B08 offset=-1000 \
        output=rgbn

</div>

### <span id="20-m-bands-to-10-m">20 m bands to 10 m</span>

<div class="code">

    i.sen2sr.opencl blue=B02 green=B03 red=B04 nir=B08 rededge1=B05 \
        rededge2=B06 rededge3=B07 nir08=B8A swir16=B11 swir22=B12 \
        model=rswir_x2 offset=-1000 output=s2_10m

</div>

## <span id="references">REFERENCES</span>

Aybar, C., Contreras, J., et al. SEN2SR: a radiometrically and spatially consistent super-resolution framework for Sentinel-2. Preprint, [SSRN 5247739](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5247739).

SEN2SR source code: [github.com/ESAOpenSR/sen2sr](https://github.com/ESAOpenSR/sen2sr)

## <span id="see-also">SEE ALSO</span>

*[i.fusion.hpf](i.fusion.hpf.html), [i.pansharpen](i.pansharpen.html), [i.sentinel.import](i.sentinel.import.html), [r.in.sentinel](r.in.sentinel.html), [r.resamp.interp](r.resamp.interp.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.sen2sr.opencl source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/i.sen2sr.opencl) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/i.sen2sr.opencl))

Latest change: Wednesday Nov 25 14:52:31 2026 in commit: fa14281f83dc11cba30b8a8f5cf086e89ebf4f6a

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
