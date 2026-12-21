<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.points.auto*** - Generate ground control points for image group to be rectified.

## KEYWORDS

[imagery](imagery.html), [ground control points](topic_ground_control_points.html)

## SYNOPSIS

<div id="name">

**i.points.auto**  

</div>

**i.points.auto --help**  

<div id="synopsis">

**i.points.auto** \[-**c**\] **group**=*name* **source_image**=*name* **target_image**=*name* \[**order**=*integer*\] **npoints**=*integer* \[**detail**=*string*\] \[**threshold**=*float*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Use current region settings in source location instead of source map extends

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

**source_image**=*name* **\[required\]**  
Name of input raster map

**target_image**=*name* **\[required\]**  
Name of input raster map

**order**=*integer*  
Transformation polynom order (1-3)

Options: *1, 2, 3*

Default: *1*

**npoints**=*integer* **\[required\]**  
Maximum number of points to generate

**detail**=*string*  
How detailed should the information be to be used.

Options: *coarse, medium, fine*

Default: *fine*

**threshold**=*float*  
RMS error threshold. Recommended: source image resolution or smaller

Default: *0.0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#reference" class="toc">REFERENCE</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.points.auto* tries to automatically generate a given number of new ground control points (GCPs) by matching the input map to a target map through FFT correlation, based on a few existing ground control points, previously defined by the user, for example through the [Ground Control Points Manager](https://grass.osgeo.org/grass-stable/manuals/wxGUI.gcp.html). The goal of the module is thus to automaticallty increase the number of control points to enable higher quality geocoding of imagery to a master image (co-registration).

## <span id="notes">NOTES</span>

It is recommended to use maps filtered with the DIVERSITY or STDDEV filters of the *r.neighbors* module, with a window size of 3x3 or 5x5 pixels. However, the algorithm sometimes works well also with the original maps. The produced GCPs can then be used on the original imagery.

The actual number of newly generated ground control points will likely be less than the given maximum number of ground control points because each generated point is filtered using its FFT correlation coefficient, and optionally also by the given RMS threshold.

*i.points.auto* supports the usual transformation orders 1-3 and requires the corresponding number of previously set ground control points: 3 for order 1, 6 for order 2, 10 for order 3.

## <span id="see-also">SEE ALSO</span>

The GRASS 4 *[Image Processing manual](https://grass.osgeo.org/gdp/imagery/grass4_image_processing.pdf)*

*[i.group](https://grass.osgeo.org/grass-stable/manuals/i.group.html), [i.rectify](https://grass.osgeo.org/grass-stable/manuals/i.rectify.html), [i.target](https://grass.osgeo.org/grass-stable/manuals/i.target.html), [r.neighbors](https://grass.osgeo.org/grass-stable/manuals/r.neighbors.html), [Ground Control Points Manager](https://grass.osgeo.org/grass-stable/manuals/wxGUI.gcp.html)*

## <span id="reference">REFERENCE</span>

(note that the former module name was **i.coregister**)

- Neteler, M, D. Grasso, I. Michelazzi, L. Miori, S. Merler, and C. Furlanello (2005). An integrated toolbox for image registration, fusion and classification. International Journal of Geoinformatics, 1(1):51-61 ([PDF](https://neteler.org/wp-content/uploads/neteler/papers/neteler2005_IJG_051-061_draft.pdf))

## <span id="authors">AUTHORS</span>

Ivan Michelazzi  
Luca Miori  
Markus Metz

## SOURCE CODE

Available at: [i.points.auto source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.points.auto) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.points.auto))

Latest change: Tuesday Jan 06 21:39:11 2026 in commit: 22f101f1686a37f902e9631c79a905d905c66bf2

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
