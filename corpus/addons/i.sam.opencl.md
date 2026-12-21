# i.sam.opencl

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/i.sam.opencl`
> **Language**: c, make, python. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Original PyTorch checkpoint, e.g. sam_vit_h_4b8939.pth (vit_h, 

**Label**: Folder of SAM checkpoints

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| raster |  |  |  |  | Name for optional output raster map of segment categories |
| percentile |  |  |  | 2,98 | Percentiles of each band stretched to the 0-255 range fed to  |
| points_per_side |  |  |  | 32 | Number of prompt points along each side of a crop |
| iou_threshold |  |  |  | 0.88 | Minimum mask quality predicted by the model |
| stability_threshold |  |  |  | 0.95 | Minimum mask stability under a shift of the logit cutoff |
| stability_offset |  |  |  | 1.0 | Logit cutoff shift used to compute the stability score |
| nms_threshold |  |  |  | 0.7 | Box IoU above which duplicate masks are suppressed |
| crop_layers |  |  |  | 0 | Number of zoomed-in crop layers (layer n has 4^n crops) |
| crop_points_downscale |  |  |  | 1 | Divide points_per_side by this factor in each crop layer |
| minsize |  |  |  | 100 | Smaller holes and islands are removed from masks and smaller  |
| maxsize |  |  |  |  | Larger masks, typically a background mask spanning the whole  |
| overlap |  |  |  | small | Mask kept where masks overlap |
| simplify |  |  |  |  | Douglas-Peucker tolerance; default is one cell, 0 keeps the  |
| tile_size |  |  |  | 1024 | Side of the tiles, in cells, a larger region is split into |
| tile_overlap |  |  |  | 256 | Overlap between tiles in cells |
| batch |  |  |  | 32 | Number of point prompts decoded at once on the device |
| device |  |  |  | auto | OpenCL device type |
| platform |  |  |  |  | Use only OpenCL platforms whose name contains this text |
| profile |  |  |  | auto | Device profile choosing buffers and kernels |
| precision |  |  |  | fp32 | Storage type of the weight matrices |

## Source map

- `amg.c`: `now@30`, `list_push@43`, `mask_list_free@52`, `tile_starts@64`, `cmp_order@129`, `box_iou@140`, `tighten@323`, `amg_plan@568`
- `download.c`: `file_size@27`, `make_parent@36`, `download_file@79`
- `image.c`: `precompute_coeffs@222`, `clip8@265`, `image_free@357`
- `main.c`: `now@35`, `default_weights_dir@67`, `fetch_checkpoint@81`, `cmp_names@98`, `find_checkpoint@109`, `dump_masks@168`, `main@186`
- `ocl_backend.c`: `ocl_errstr@28`, `ocl_check@72`, `contains_nocase@79`, `ocl_arch_name@232`, `pci_removable@250`, `select_arch@284`, `ocl_free@383`, `ocl_alloc@402`, `staging@443`, `f32_to_f16@521`, `ocl_is_half@589`, `ocl_allow_half@599`, `ocl_kernel@622`, `ocl_kernel_h@633`, `ocl_release@648`
- `progress.c`: `now@47`, `measured@59`, `cost@71`, `report@86`, `progress_plan@112`, `progress_begin@118`, `progress_part@136`, `progress_bytes@144`, `progress_end@152`, `progress_finish@162`
- `pth_loader.c`: `rd16@39`, `rd32@44`, `rd64@50`, `read_at@55`, `zip_read_dir@63`, `pv_new@234`, `pv_append@247`, `push@256`, `pop@265`, `top@272`, `pop_mark@280`, `take@291`, `take_line@301`, `memo_put@317`, `memo_get@333`, `make_str@340`, `make_tuple_from@350`, `pv_int@361`, `is_global@369`, `reduce@375`, `persistent_load@416`, `run_pickle@444`, `dict_has_tensors@670`, `find_state_dict@682`, `pth_open@704`, `pth_find@823`, `pth_numel@854`, `half_to_float@864`, `elem_to_float@891`, `pth_read_f32@909`, `pth_bytes@958`, `pth_close@971`
- `sam_model.c`: `release_attn@126`, `now_ms@152`, `run1d@201`, `mat@217`, `bmat@224`, `load_encoder@431`, `load_decoder@530`, `pe_encode@629`, `alloc_buffers@644`, `sam_encode@777`, `sam_read_embedding@924`, `token_mlp@979`, `sam_decode@987`, `sam_free@1201`
- `tests/conftest.py`: `_band_expression@30`, `session@41`, `checkpoint@57`, `device_options@65`
- `tests/i_sam_opencl_test.py`: `test_group_must_hold_three_bands@16`, `test_rejects_file_that_is_not_a_checkpoint@26`, `test_rejects_zip_without_state_dict@37`, `segmented@49`, `_category_at@64`, `test_each_rectangle_is_one_segment@71`, `test_segments_form_a_partition@90`, `_tools_with_env@102`, `test_default_weights_dir@106`, `test_checkpoint_and_weights_dir_are_exclusive@117`, `test_model_excludes_checkpoint@132`, `test_empty_weights_dir@144`, `test_weights_dir_without_requested_model@155`, `test_weights_dir_checks_model_of_file@171`, `test_weights_dir_segments@183`, `mirror@209`, `test_download_rejects_wrong_size@227`, `test_download_fetches_missing_model@242`, `test_rejects_invalid_device_option@281`, `test_profiles_and_precision_give_the_rectangles@296`
- `tests/reference_compare.py`: `load_crop@33`, `box_iou@46`, `main@55`
- `vectorize.c`: `cmp_paint@36`, `uf_find@149`, `cmp_u64@158`, `cmp_size@170`, `find_poles@337`, `key_at@404`, `degree@440`, `chain_add@457`, `seg_dist2@509`, `dp_rec@524`, `simplify@546`

## Documentation found in the project

<!-- source: i.sam.opencl.html -->

## DESCRIPTION

*i.sam.opencl* segments a 3-band imagery group with the Segment Anything Model (SAM) and writes the segments as a clean vector area map. The whole network, image encoder and mask decoder, runs on an OpenCL device (GPU or CPU), with weights read directly from the original PyTorch checkpoint file: neither Python nor PyTorch is needed at run time.

The module implements SAM's automatic mask generation: the model is prompted with a regular grid of points, and the masks it returns are kept according to their predicted quality and stability, de-duplicated and cleaned. The overlapping masks are then turned into a non-overlapping, topologically clean vector map with one attribute row per segment.

The **group** (or its **subgroup**) must contain exactly three raster maps, which are used as the red, green and blue channels in the order they are listed in the group (see *i.group*). Each band is stretched linearly between its lower and upper **percentile** to the 0-255 range SAM was trained on. Cells that are NULL in any band are not segmented. Processing is done in the current computational region.

### Checkpoint

The **checkpoint** is one of the original model files published with SAM; the model variant is detected from the tensor shapes:

- ViT-H: [sam_vit_h_4b8939.pth](https://dl.fbaipublicfiles.com/segment_anything/sam_vit_h_4b8939.pth) (2.4 GiB, best quality),
- ViT-L: [sam_vit_l_0b3195.pth](https://dl.fbaipublicfiles.com/segment_anything/sam_vit_l_0b3195.pth) (1.2 GiB),
- ViT-B: [sam_vit_b_01ec64.pth](https://dl.fbaipublicfiles.com/segment_anything/sam_vit_b_01ec64.pth) (358 MiB, fastest).

The weights are too large to be installed with the module. Without a **checkpoint** file, the module looks for one in the weights folder: **weights_dir**, by default the central folder `$SAM_MODELS_DIR/sam1`, or `~/models/sam/sam1` when the environment variable `SAM_MODELS_DIR` is not set. If the model is not there, its checkpoint is downloaded into that folder (created if needed) on first use and reused afterwards: the model chosen with **model**, or ViT-H when the folder holds no checkpoint at all. The download is checked against the published size, resumes where an interrupted one stopped, and waits for another run downloading the same file. The **-n** flag forbids downloading: a missing checkpoint is then an error.

A checkpoint is recognised in the weights folder by `vit_h`, `vit_l` or `vit_b` in its `.pth` file name, so renamed copies such as `sam_vit_h_checkpoint.pth` are found too. The best model present is used (ViT-H, then ViT-L, then ViT-B), or the one chosen with **model**; the module checks that the file really holds that model. If a folder holds several files of the chosen model, the first in alphabetical order is used, with a warning.

### Mask generation

The region is processed in square crops. A region no larger than **tile_size** cells is one crop, a larger region is split into tiles of **tile_size** cells overlapping by **tile_overlap** cells. With **crop_layers** greater than 0, each tile is additionally segmented in zoomed-in sub-crops (4 in layer 1, 16 in layer 2, ...), prompted with **points_per_side** divided by **crop_points_downscale** per layer.

Each crop is resized so that its longest side is 1024 pixels and passed through the image encoder. The mask decoder is then prompted with a grid of **points_per_side** x **points_per_side** points, **batch** prompts at a time, returning three candidate masks per point. A mask is kept if its predicted IoU exceeds **iou_threshold** and its stability score (the IoU of the mask thresholded at plus and minus **stability_offset**) is at least **stability_threshold**. Duplicates whose bounding boxes overlap by more than **nms_threshold** (IoU) are suppressed, keeping the best one. Masks touching an inner tile or crop edge are discarded, since the neighbouring tile sees them whole. Holes and islands smaller than **minsize** cells are finally removed from each mask.

These steps and their defaults are those of the reference `SamAutomaticMaskGenerator`; on identical input, *i.sam.opencl* returns the same masks.

### Vectorization and cleaning

SAM masks overlap: a field and the parcels inside it can both be masks. The **overlap** rule chooses which mask a cell belongs to: the smallest covering mask (*small*, finest partition, the default), the largest (*large*) or the one with the highest predicted IoU (*score*). Masks larger than **maxsize** cells are discarded first; this is the way to drop the single mask SAM often returns for the whole background of a scene.

The resulting label raster is cleaned: every connected piece smaller than **minsize** cells, including small unsegmented gaps, is merged into the neighbouring piece it shares the longest border with. Boundaries are traced along cell edges into shared topological boundaries, simplified with the Douglas-Peucker algorithm using the **simplify** tolerance (one cell by default; 0 keeps the raster staircase), and the topology is cleaned (boundaries broken at intersections, duplicates removed, pseudo-nodes merged, slivers smaller than one cell removed). Each segment gets one centroid, placed at the cell farthest from its border.

Areas without a centroid are gaps that no mask covers. The optional **raster** output holds the segment categories of the cleaned label raster before simplification.

### Attribute table

| Column        | Description                                        |
|---------------|----------------------------------------------------|
| cat           | Segment category                                   |
| mask          | Number of the SAM mask the segment comes from      |
| predicted_iou | Mask quality predicted by SAM                      |
| stability     | Stability score of the mask                        |
| cells         | Segment size in cells                              |
| area          | Area of the simplified polygon in square map units |

A mask split into several pieces by overlapping masks yields several segments with the same **mask** number.

## NOTES

### OpenCL device

With **device**=*auto*, the first GPU is used, else the first CPU device. When several OpenCL platforms expose the same device (for example Mesa's Clover and rusticl drivers for AMD GPUs), the first platform on which the kernels compile is used; **platform** restricts the choice to platforms whose name contains the given text. Mesa's rusticl only exposes a GPU when enabled in the environment, e.g. `RUSTICL_ENABLE=radeonsi`. A CPU OpenCL implementation such as PoCL gives the same result but is about two orders of magnitude slower.

The ViT-H weights take 2.4 GiB of device memory and the work buffers about 1.3 GiB with the default **batch** of 32 prompts; a smaller **batch** reduces memory use. Buffers are kept below the device's maximum allocation size.

### Device profile and precision

The **profile** chooses how buffers are allocated and which matrix product kernels run, to suit the device:

- *cpu*: a device working in host memory, such as PoCL. Buffers are mapped instead of copied, and the matrix products use kernels without local memory that stream rows with 8-wide vector loads, which PoCL runs far better than the GPU kernels.
- *igpu*: a GPU sharing host memory (integrated graphics, APU). Transfers map the buffers instead of copying them; the driver places the buffers (on Intel, buffers allocated in host memory slowed the kernels by about 15 %).
- *dgpu*: a GPU with its own memory on internal PCI Express. Buffers live in device memory.
- *egpu*: a GPU behind a slow link, such as a Thunderbolt or USB4 enclosure. Buffers live in device memory and large transfers go through a pinned staging buffer. The weights stay on the device for the whole run.

With **profile**=*auto* the profile is detected: *cpu* for a CPU device, *igpu* for a GPU that reports unified memory, *egpu* for a GPU whose PCI function Linux marks as removable (when the driver reports its PCI address), *dgpu* otherwise. The chosen profile and the reason are printed. A profile can be forced to compare them; every profile gives the same results, only the speed differs.

**precision**=*fp16* stores the weight matrices of the linear layers (most of the model's memory) as IEEE half-precision numbers, read with the core OpenCL `vload_half` functions, so no half-precision extension is needed; the arithmetic stays in single precision. It halves their memory and the bytes read by the matrix products, which matters on devices limited by memory bandwidth (integrated GPUs, CPUs). Rounding the weights to half precision changes the masks slightly; check the result against **precision**=*fp32* (the default) on a sample before relying on it.

### Performance

On an AMD Radeon Pro WX 7100 (Polaris, 16 GiB, Mesa rusticl), with the ViT-H model, loading the model takes 1-2 s, the image encoder 3.8 s per crop and the mask decoder 3.7 s per 1024 prompts (the default 32 x 32 grid). A single-crop region is thus segmented in about 8 s. The number of crops, and so the run time, grows with the region size divided by **tile_size**, and with **crop_layers**.

### Choosing the resolution

SAM sees every crop at 1024 x 1024 pixels. Objects should span at least ten or so pixels at that scale: set the region resolution and **tile_size** accordingly. A smaller **tile_size** zooms in (crops are upsampled to 1024 pixels), which finds smaller objects at the cost of more crops. For agricultural parcels in 2.5 to 10 m imagery, the defaults work well.

### Debugging aids

When the environment variable `I_SAM_OPENCL_DUMP` names a directory, the 8-bit crops, the encoder inputs, the image embeddings and the list of masks are written there. The script `tests/reference_compare.py` in the source tree compares them with the PyTorch reference implementation. `I_SAM_OPENCL_PROFILE=1` prints the time spent in each OpenCL kernel. Each line gives the event time and the wall-clock time (some drivers, such as rusticl on Intel iris, report wrong event times), and for the matrix products the achieved GFLOP/s, which shows whether a kernel is limited by compute or by memory bandwidth. `I_SAM_OPENCL_DOWNLOAD_URL` replaces the download location (`https://dl.fbaipublicfiles.com/segment_anything`), for a local mirror.

## EXAMPLES

### Landsat scene (North Carolina sample dataset)

Segment a true-colour composite of Landsat 7 bands 3, 2 and 1, dropping the background mask (the region has 475 x 527 cells):

<div class="code">

    g.region raster=lsat7_2002_30 -p
    i.group group=lsat_rgb input=lsat7_2002_30,lsat7_2002_20,lsat7_2002_10
    i.sam.opencl group=lsat_rgb checkpoint=sam_vit_h_4b8939.pth \
        output=lsat_segments maxsize=50000
    v.db.select lsat_segments | head

</div>

![i.sam.opencl example](i.sam.opencl.png)  
*Segments of the Landsat 7 true-colour composite (yellow).*

### Weights folder

Use the fastest model for a quick look; it is downloaded into `~/models/sam/sam1` the first time:

<div class="code">

    i.sam.opencl group=lsat_rgb model=vit_b output=lsat_quick maxsize=50000

</div>

### Agricultural parcels

Delineate fields in a 2.5 m VNIR image with bands 1-3 grouped as RGB, keeping only segments of at least 0.1 ha (160 cells) and a label raster alongside the vector map:

<div class="code">

    i.group group=vnir_rgb input=vnir.1,vnir.2,vnir.3
    g.region raster=vnir.1 -p
    i.sam.opencl group=vnir_rgb checkpoint=sam_vit_h_4b8939.pth \
        output=fields raster=fields minsize=160

</div>

## REFERENCES

Kirillov, A., Mintun, E., Ravi, N., Mao, H., Rolland, C., Gustafson, L., Xiao, T., Whitehead, S., Berg, A. C., Lo, W.-Y., Dollar, P., Girshick, R., 2023. Segment Anything. Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV), 4015-4026. [arXiv:2304.02643](https://arxiv.org/abs/2304.02643)

## SEE ALSO

*[i.group](i.group.html), [i.segment](i.segment.html), [r.to.vect](r.to.vect.html), [v.clean](v.clean.html), [v.generalize](v.generalize.html)*

## AUTHORS

Yann Chemin

<!-- source: i.sam.opencl.md -->

## DESCRIPTION

*i.sam.opencl* segments a 3-band imagery group with the Segment Anything
Model (SAM) and writes the segments as a clean vector area map. The whole
network, image encoder and mask decoder, runs on an OpenCL device (GPU or
CPU), with weights read directly from the original PyTorch checkpoint
file: neither Python nor PyTorch is needed at run time.

The module implements SAM's automatic mask generation: the model is
prompted with a regular grid of points, and the masks it returns are
kept according to their predicted quality and stability, de-duplicated
and cleaned. The overlapping masks are then turned into a
non-overlapping, topologically clean vector map with one attribute row
per segment.

The **group** (or its **subgroup**) must contain exactly three raster
maps, which are used as the red, green and blue channels in the order
they are listed in the group (see *i.group*). Each band is stretched
linearly between its lower and upper **percentile** to the 0-255 range
SAM was trained on. Cells that are NULL in any band are not segmented.
Processing is done in the current computational region.

### Checkpoint

The **checkpoint** is one of the original model files published with
SAM; the model variant is detected from the tensor shapes:

- ViT-H: [sam_vit_h_4b8939.pth](https://dl.fbaipublicfiles.com/segment_anything/sam_vit_h_4b8939.pth)
  (2.4 GiB, best quality),
- ViT-L: [sam_vit_l_0b3195.pth](https://dl.fbaipublicfiles.com/segment_anything/sam_vit_l_0b3195.pth)
  (1.2 GiB),
- ViT-B: [sam_vit_b_01ec64.pth](https://dl.fbaipublicfiles.com/segment_anything/sam_vit_b_01ec64.pth)
  (358 MiB, fastest).

The weights are too large to be installed with the module. Without a
**checkpoint** file, the module looks for one in the weights folder:
**weights_dir**, by default the central folder `$SAM_MODELS_DIR/sam1`, or
`~/models/sam/sam1` when the environment variable `SAM_MODELS_DIR` is not
set. If the model is not there, its checkpoint is downloaded into that
folder (created if needed) on first use and reused afterwards: the model
chosen with **model**, or ViT-H when the folder holds no checkpoint at
all. The download is checked against the published size, resumes where
an interrupted one stopped, and waits for another run downloading the
same file. The **-n** flag forbids downloading: a missing checkpoint is
then an error.

A checkpoint is recognised in the weights folder by
`vit_h`, `vit_l` or `vit_b` in its `.pth` file name, so renamed copies
such as `sam_vit_h_checkpoint.pth` are found too. The best model present
is used (ViT-H, then ViT-L, then ViT-B), or the one chosen with
**model**; the module checks that the file really holds that model. If a
folder holds several files of the chosen model, the first in
alphabetical order is used, with a warning.

### Mask generation

The region is processed in square crops. A region no larger than
**tile_size** cells is one crop, a larger region is split into tiles of
**tile_size** cells overlapping by **tile_overlap** cells. With
**crop_layers** greater than 0, each tile is additionally segmented in
zoomed-in sub-crops (4 in layer 1, 16 in layer 2, ...), prompted with
**points_per_side** divided by **crop_points_downscale** per layer.

Each crop is resized so that its longest side is 1024 pixels and passed
through the image encoder. The mask decoder is then prompted with a grid
of **points_per_side** x **points_per_side** points, **batch** prompts at
a time, returning three candidate masks per point. A mask is kept if its
predicted IoU exceeds **iou_threshold** and its stability score (the IoU
of the mask thresholded at plus and minus **stability_offset**) is at
least **stability_threshold**. Duplicates whose bounding boxes overlap
by more than **nms_threshold** (IoU) are suppressed, keeping the best
one. Masks touching an inner tile or crop edge are discarded, since the
neighbouring tile sees them whole. Holes and islands smaller than
**minsize** cells are finally removed from each mask.

These steps and their defaults are those of the reference
`SamAutomaticMaskGenerator`; on identical input, *i.sam.opencl* returns
the same masks.

### Vectorization and cleaning

SAM masks overlap: a field and the parcels inside it can both be masks.
The **overlap** rule chooses which mask a cell belongs to: the smallest
covering mask (*small*, finest partition, the default), the largest
(*large*) or the one with the highest predicted IoU (*score*). Masks
larger than **maxsize** cells are discarded first; this is the way to
drop the single mask SAM often returns for the whole background of a
scene.

The resulting label raster is cleaned: every connected piece smaller
than **minsize** cells, including small unsegmented gaps, is merged into
the neighbouring piece it shares the longest border with. Boundaries
are traced along cell edges into shared topological boundaries,
simplified with the Douglas-Peucker algorithm using the **simplify**
tolerance (one cell by default; 0 keeps the raster staircase), and the
topology is cleaned (boundaries broken at intersections, duplicates
removed, pseudo-nodes merged, slivers smaller than one cell removed).
Each segment gets one centroid, placed at the cell farthest from its
border.

Areas without a centroid are gaps that no mask covers. The optional
**raster** output holds the segment categories of the cleaned label
raster before simplification.

### Attribute table

| Column        | Description                                        |
| ------------- | -------------------------------------------------- |
| cat           | Segment category                                   |
| mask          | Number of the SAM mask the segment comes from      |
| predicted_iou | Mask quality predicted by SAM                      |
| stability     | Stability score of the mask                        |
| cells         | Segment size in cells                              |
| area          | Area of the simplified polygon in square map units |

A mask split into several pieces by overlapping masks yields several
segments with the same **mask** number.

## NOTES

### OpenCL device

With **device**=*auto*, the first GPU is used, else the first CPU
device. When several OpenCL platforms expose the same device (for
example Mesa's Clover and rusticl drivers for AMD GPUs), the first
platform on which the kernels compile is used; **platform** restricts
the choice to platforms whose name contains the given text. Mesa's
rusticl only exposes a GPU when enabled in the environment, e.g.
`RUSTICL_ENABLE=radeonsi`. A CPU OpenCL implementation such as PoCL
gives the same result but is about two orders of magnitude slower.

The ViT-H weights take 2.4 GiB of device memory and the work buffers
about 1.3 GiB with the default **batch** of 32 prompts; a smaller
**batch** reduces memory use. Buffers are kept below the device's
maximum allocation size.

### Device profile and precision

The **profile** chooses how buffers are allocated and which matrix
product kernels run, to suit the device:

- *cpu*: a device working in host memory, such as PoCL. Buffers are
  mapped instead of copied, and the matrix products use kernels without
  local memory that stream rows with 8-wide vector loads, which PoCL
  runs far better than the GPU kernels.
- *igpu*: a GPU sharing host memory (integrated graphics, APU). Transfers
  map the buffers instead of copying them; the driver places the
  buffers (on Intel, buffers allocated in host memory slowed the
  kernels by about 15 %).
- *dgpu*: a GPU with its own memory on internal PCI Express. Buffers
  live in device memory.
- *egpu*: a GPU behind a slow link, such as a Thunderbolt or USB4
  enclosure. Buffers live in device memory and large transfers go
  through a pinned staging buffer. The weights stay on the device for
  the whole run.

With **profile**=*auto* the profile is detected: *cpu* for a CPU
device, *igpu* for a GPU that reports unified memory, *egpu* for a GPU
whose PCI function Linux marks as removable (when the driver reports
its PCI address), *dgpu* otherwise. The chosen profile and the reason
are printed. A profile can be forced to compare them; every profile
gives the same results, only the speed differs.

**precision**=*fp16* stores the weight matrices of the linear layers
(most of the model's memory) as IEEE half-precision numbers, read with
the core OpenCL `vload_half` functions, so no half-precision extension
is needed; the arithmetic stays in single precision. It halves their
memory and the bytes read by the matrix products, which matters on
devices limited by memory bandwidth (integrated GPUs, CPUs). Rounding
the weights to half precision changes the masks slightly; check the
result against **precision**=*fp32* (the default) on a sample before
relying on it.

### Performance

On an AMD Radeon Pro WX 7100 (Polaris, 16 GiB, Mesa rusticl), with the
ViT-H model, loading the model takes 1-2 s, the image encoder 3.8 s per
crop and the mask decoder 3.7 s per 1024 prompts (the default 32 x 32
grid). A single-crop region is thus segmented in about 8 s. The number
of crops, and so the run time, grows with the region size divided by
**tile_size**, and with **crop_layers**.

### Choosing the resolution

SAM sees every crop at 1024 x 1024 pixels. Objects should span at least
ten or so pixels at that scale: set the region resolution and
**tile_size** accordingly. A smaller **tile_size** zooms in (crops are
upsampled to 1024 pixels), which finds smaller objects at the cost of
more crops. For agricultural parcels in 2.5 to 10 m imagery, the
defaults work well.

### Debugging aids

When the environment variable `I_SAM_OPENCL_DUMP` names a directory,
the 8-bit crops, the encoder inputs, the image embeddings and the list
of masks are written there. The script `tests/reference_compare.py` in
the source tree compares them with the PyTorch reference
implementation. `I_SAM_OPENCL_PROFILE=1` prints the time spent in each
OpenCL kernel. Each line gives the event time and the wall-clock time (some drivers, such as rusticl on Intel iris, report wrong event times), and for the matrix products the achieved GFLOP/s, which shows whether a kernel is limited by compute or by memory bandwidth. `I_SAM_OPENCL_DOWNLOAD_URL` replaces the download location
(`https://dl.fbaipublicfiles.com/segment_anything`), for a local mirror.

## EXAMPLES

### Landsat scene (North Carolina sample dataset)

Segment a true-colour composite of Landsat 7 bands 3, 2 and 1, dropping
the background mask (the region has 475 x 527 cells):

```sh
g.region raster=lsat7_2002_30 -p
i.group group=lsat_rgb input=lsat7_2002_30,lsat7_2002_20,lsat7_2002_10
i.sam.opencl group=lsat_rgb checkpoint=sam_vit_h_4b8939.pth \
    output=lsat_segments maxsize=50000
v.db.select lsat_segments | head
```

![i.sam.opencl example](i.sam.opencl.png)  
*Segments of the Landsat 7 true-colour composite (yellow).*

### Weights folder

Use the fastest model for a quick look; it is downloaded into
`~/models/sam/sam1` the first time:

```sh
i.sam.opencl group=lsat_rgb model=vit_b output=lsat_quick maxsize=50000
```

### Agricultural parcels

Delineate fields in a 2.5 m VNIR image with bands 1-3 grouped as RGB,
keeping only segments of at least 0.1 ha (160 cells) and a label raster
alongside the vector map:

```sh
i.group group=vnir_rgb input=vnir.1,vnir.2,vnir.3
g.region raster=vnir.1 -p
i.sam.opencl group=vnir_rgb checkpoint=sam_vit_h_4b8939.pth \
    output=fields raster=fields minsize=160
```

## REFERENCES

Kirillov, A., Mintun, E., Ravi, N., Mao, H., Rolland, C., Gustafson, L.,
Xiao, T., Whitehead, S., Berg, A. C., Lo, W.-Y., Dollar, P., Girshick, R.,
2023. Segment Anything. Proceedings of the IEEE/CVF International
Conference on Computer Vision (ICCV), 4015-4026.
[arXiv:2304.02643](https://arxiv.org/abs/2304.02643)

## SEE ALSO

*[i.group](i.group.md), [i.segment](i.segment.md),
[r.to.vect](r.to.vect.md), [v.clean](v.clean.md),
[v.generalize](v.generalize.md)*

## AUTHORS

Yann Chemin

