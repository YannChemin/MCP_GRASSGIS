<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.fusion*** - image fusion, generalized pan-sharpening

## KEYWORDS

[raster](raster.html), [imagery](topic_imagery.html), [fusion](keywords.html#fusion), [sharpen](keywords.html#sharpen)

## SYNOPSIS

<div id="name">

**r.fusion**  

</div>

**r.fusion --help**  

<div id="synopsis">

**r.fusion** \[-**r**\] **input**=*name* **highres**=*name* \[**method**=*string*\] **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Restrict output value range to input value range

Recommended for imagery with a defined valid value range, e.g. \[0, 255\]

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

**input**=*name* **\[required\]**  
Low-resolution raster to be enhanced

**highres**=*name* **\[required\]**  
High-resolution raster with spatial detail

**method**=*string*  
Solution method: Finite Diff. or Superpos. of analytical sol'ns

Options: *difference, proportion*

Default: *difference*

**output**=*name* **\[required\]**  
Name for output raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.fusion* enhances the resolution of a raster map by using spatial detail of a high-resolution map. The actual values in the resultant output map correspond to the input map while the spatial detail corresponds to the high-resolution map. The effect is similar to pan-sharpening, but the method can be applied more generally, not only to imagery but also to climatological data such as temperature or precipitation.

## <span id="notes">NOTES</span>

Two different methods are available with the **method** option: *difference* and *proportion*.

The *difference* method uses the formula

A - B + B = A

more specifically

highres(A<sub>lowres</sub> - B<sub>lowres</sub>) + B<sub>highres</sub> = A<sub>highres</sub>

where *highres()* is a function to interpolate the differences. Here, *r.resamp.filter* is used for interpolation.

The *proportion* method is suitable for e.g. precipitation where zero precipition must stay zero precipition, and uses the formula

A / B \* B = A

more specifically

highres(A<sub>lowres</sub> / B<sub>lowres</sub>) \* B<sub>highres</sub> = A<sub>highres</sub>

Again, *highres()* is a function to interpolate the proportions, and *r.resamp.filter* is used for interpolation. For the *proportion* method, all values in the high-resolution B map must be \> 0.

## <span id="see-also">SEE ALSO</span>

*[r.resamp.filter](https://grass.osgeo.org/grass-stable/manuals/r.resamp.filter.html)*

## <span id="author">AUTHOR</span>

Markus Metz, mundialis

## SOURCE CODE

Available at: [r.fusion source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.fusion) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.fusion))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
