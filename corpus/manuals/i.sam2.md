<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.sam2*** - Integrates SAMGeo model with text prompt for segmentation in GRASS GIS.

## KEYWORDS

[imagery](imagery.html), [segmentation](topic_segmentation.html), [object recognition](keywords.html#object%20recognition), [deep learning](keywords.html#deep%20learning)

## SYNOPSIS

<div id="name">

**i.sam2**  

</div>

**i.sam2 --help**  

<div id="synopsis">

**i.sam2** **group**=*name* **output**=*name* \[**checkpoint_dir**=*name*\] \[**text_prompt**=*string*\] \[**text_threshold**=*float*\] \[**box_threshold**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**group**=*name* **\[required\]**  
Name of input imagery group

**output**=*name* **\[required\]**  
Name of output segmented raster map

**checkpoint_dir**=*name*  
Path to the SAMGeo model checkpoint directory (optional if using default model)

**text_prompt**=*string*  
Text prompt to guide segmentation

**text_threshold**=*float*  
Text threshold for text segmentation

Default: *0.24*

**box_threshold**=*float*  
Box threshold for text segmentation

Default: *0.24*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.sam2* allows users to segment orthoimagery based on text prompts using [SamGeo](https://samgeo.gishub.org/).

## <span id="requirements">REQUIREMENTS</span>

- [Pillow\>=10.2.0](https://pillow.readthedocs.io/en/stable/)
- [numpy\>=1.26.1](https://numpy.org/)
- [torch\>=2.5.1](https://pytorch.org/)
- [segment-geospatial\>=0.12.3](https://samgeo.gishub.org/)

<div class="code">

            pip install pillow numpy torch segment-geospatial
        

</div>

## <span id="examples">EXAMPLES</span>

Segment orthoimagery using SamGeo2:

<div class="code">

        i.sam2 group=rgb_255 output=tree_mask text_prompt="trees"
        

</div>

<img src="i_sam2_trees.jpg" height="600" alt="i.sam2 example" />

## <span id="notes">NOTES</span>

The first time use will be longer as the model needs to be downloaded. Subsequent runs will be faster. Additionally, CUDA is required for GPU acceleration. If you do not have a GPU, you can use the CPU by setting the environment variable \`CUDA_VISIBLE_DEVICES\` to \`-1\`.

## <span id="references">REFERENCES</span>

- Wu, Q., & Osco, L. (2023). samgeo: A Python package for segmenting geospatial data with the Segment Anything Model (SAM). Journal of Open Source Software, 8(89), 5663. <https://doi.org/10.21105/joss.05663>
- Osco, L. P., Wu, Q., de Lemos, E. L., Gonçalves, W. N., Ramos, A. P. M., Li, J., & Junior, J. M. (2023). The Segment Anything Model (SAM) for remote sensing applications: From zero to one shot. International Journal of Applied Earth Observation and Geoinformation, 124, 103540. <https://doi.org/10.1016/j.jag.2023.103540>

## <span id="see-also">SEE ALSO</span>

*[i.segment.gsoc](i.segment.gsoc.html) for region growing and merging segmentation, [i.segment.hierarchical](i.segment.hierarchical) performs a hierarchical segmentation, [i.superpixels.slic](i.superpixels.slic) for superpixel segmentation.*

## <span id="author">AUTHOR</span>

Corey T. White (NCSU GeoForAll Lab & OpenPlains Inc.)

## SOURCE CODE

Available at: [i.sam2 source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.sam2) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.sam2))

Latest change: Wednesday Oct 07 00:28:13 2026 in commit: 7f869d201c92690d7c9699eab98c9a229c4f3016

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
