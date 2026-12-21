<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.automos*** - Build a seamless planetary mosaic from multiple rasters.  
Composites a comma-separated list of planetary rasters into a single seamless mosaic. Optionally equalises per-image brightness to minimise seam artefacts. Images are listed in priority order (first = highest). Delegates to r.patch for the compositing step.

## KEYWORDS

[Planetary](Planetary.html), [Mosaic](topic_Mosaic.html), [mosaic](keywords.html#mosaic), [photometry](keywords.html#photometry), [composite](keywords.html#composite)

## SYNOPSIS

<div id="name">

**p.automos**  

</div>

**p.automos --help**  

<div id="synopsis">

**p.automos** \[-**eo**\] **input**=*name*\[,*name*,...\] **output**=*name* \[**blend_width**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-e**  
Equalise per-image mean before mosaicking

**-o**  
Overwrite output if it exists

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

**input**=*name\[,*name*,...\]* **\[required\]**  
Name of input raster map(s)

**output**=*name* **\[required\]**  
Name for output raster map

**blend_width**=*integer*  
Blend width in pixels at seams (0=no blend)

Default: *0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*p.automos* creates a mosaic from multiple input GRASS rasters. For each input raster, the overlap with neighbouring rasters is detected and blended using distance-weighted feathering: pixels near the seam receive a weighted average of the two contributing images, with weights proportional to the distance from the nearest no-data boundary.

Priority ordering for overlapping pixels (when not feathering): **nadir** (centre-of-image pixels preferred) or **latest** (last image in the list preferred).

## <span id="notes">NOTES</span>

All input rasters must be in the same projection and resolution. Use *r.proj* or *p.cam2map* to reproject before mosaicking. The computational region is expanded to cover all inputs unless explicitly set.

For very large mosaics (hundreds of images) use the GRASS *r.patch* + *r.mblend* pipeline instead.

## <span id="examples">EXAMPLES</span>

Mosaic three CTX images with feathering:

<div class="code">

    p.automos input=ctx_001,ctx_002,ctx_003 \
        feather=50 output=ctx_mosaic

</div>

Nadir-priority mosaic without blending:

<div class="code">

    p.automos input=ctx_001,ctx_002,ctx_003 \
        priority=nadir output=ctx_mosaic_nadir

</div>

## <span id="references">REFERENCES</span>

- Soille, P. & Pesaresi, M. (2002). Advances in mathematical morphology applied to geoscience and remote sensing. *IEEE Trans. Geosci. Remote Sensing* 40(9):2042–2055. doi:[10.1109/TGRS.2002.804618](https://doi.org/10.1109/TGRS.2002.804618)

## <span id="see-also">SEE ALSO</span>

*[p.cam2map](p.cam2map.html), [r.patch](https://grass.osgeo.org/grass-stable/manuals/r.patch.html), [r.proj](https://grass.osgeo.org/grass-stable/manuals/r.proj.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.automos source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.automos) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.automos))

Latest change: Wednesday Jun 10 16:04:42 2026 in commit: b1a0e1bb2af44a90ca4cb419a7e5a8776cd07058

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
