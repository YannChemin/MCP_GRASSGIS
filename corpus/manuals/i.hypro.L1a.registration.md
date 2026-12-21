<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hypro.L1a.registration*** - Registers two cameras in sensor geometry: for every pixel of one, the pixel of the other that sees the same ground.

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [geometry](keywords.html#geometry), [registration](keywords.html#registration), [L1a](keywords.html#L1a)

## SYNOPSIS

<div id="name">

**i.hypro.L1a.registration**  

</div>

**i.hypro.L1a.registration --help**  

<div id="synopsis">

**i.hypro.L1a.registration** **igm**=*string* **partner_igm**=*string* \[**radius**=*float*\] **output**=*basename* \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**igm**=*string* **\[required\]**  
Base name of the IGM \<igm\>\_x, \_y of the camera to register (i.hypro.L1a.igm)

**partner_igm**=*string* **\[required\]**  
Base name of the IGM of the other camera, in the same project

**radius**=*float*  
Largest reach of a partner pixel, map units (default: 4 times its typical reach)

**output**=*basename* **\[required\]**  
Base name of the rasters \<name\>\_row, \<name\>\_col: line and sample of the partner pixel, in the geometry of \<igm\>

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.hypro.L1a.registration* registers two cameras of the same flight in sensor geometry: for every pixel of the camera given by **igm**, it finds the pixel of the other camera (**partner_igm**) that sees the same ground. It writes two integer rasters in the geometry of **igm**:

- `<output>_row`: scan line of the partner pixel;
- `<output>_col`: sample of the partner pixel.

Pixels without a partner are null. Both IGMs (from *i.hypro.L1a.igm*) are in the current XY sensor project. Run it once in each direction: the tables are used by *i.hypro.L1a.preclass*, where each camera borrows the other's key bands, and by *i.hypro.L1a.merge*, which gathers the SWIR spectra onto the VNIR pixels.

The partner pixel is the one whose ground point is nearest to the pixel's own, among the partner pixels whose reach includes it. The reach of a partner pixel is the same as for the GLT (*i.hypro.L1b.glt*): half the diagonal of its ground spacing with a 10% margin, the farther neighbouring line setting the spacing along track and the nearer sample across track, capped by **radius**. So pixels over ground the partner does not see (occlusions, outside its swath) get no partner.

## <span id="notes">NOTES</span>

HyPro locates a pixel in the other camera through the other camera's GLT: the map cell containing the pixel's ground point, then the pixel of that cell (`Classification._locate_in_partner`). The pixel is therefore only as close as the GLT cell size allows. On Hourtin (i.hypro IGMs of both cameras, GLTs at 6 cm), the ground distance from a pixel to its partner:

| Direction     | i.hypro median / 99% | GLT route median / 99% |
|---------------|----------------------|------------------------|
| V1240 to S620 | 2.9 / 5.0 cm         | 3.4 / 7.6 cm           |
| S620 to V1240 | 1.5 / 2.6 cm         | 2.6 / 5.2 cm           |

99.8% of the pixels have a partner in both directions. Going V1240 to S620 and back lands a median 3.9 cm from the start, within one S620 pixel (about 7 x 9 cm). The V1240 to S620 table takes 2.2 s.

## <span id="examples">EXAMPLES</span>

<div class="code">

    i.hypro.L1a.registration igm=hourtin_d2f4_02_vnir_igm \
        partner_igm=hourtin_d2f4_02_swir_igm output=hourtin_d2f4_02_vnir_to_swir
    i.hypro.L1a.registration igm=hourtin_d2f4_02_swir_igm \
        partner_igm=hourtin_d2f4_02_vnir_igm output=hourtin_d2f4_02_swir_to_vnir

</div>

## <span id="see-also">SEE ALSO</span>

*[i.hypro](i.hypro.html), [i.hypro.L1a.igm](i.hypro.L1a.igm.html), [i.hypro.L1b.glt](i.hypro.L1b.glt.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.hypro.L1a.registration source code](https://github.com/OSGeo/grass-addons/tree/dev/i.hypro/i.hypro.L1a.registration) ([history](https://github.com/OSGeo/grass-addons/commits/dev/i.hypro/i.hypro.L1a.registration))

Latest change: Tuesday Sep 29 06:21:23 2026 in commit: b0888857bc746f58435638c77c3e216473b0b4f6

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
