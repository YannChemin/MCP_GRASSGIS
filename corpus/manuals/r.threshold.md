<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.threshold*** - Find optimal threshold for stream extraction

## KEYWORDS

[raster](raster.html), [hydrology](topic_hydrology.html), [threshold](keywords.html#threshold)

## SYNOPSIS

<div id="name">

**r.threshold**  

</div>

**r.threshold --help**  

<div id="synopsis">

**r.threshold** \[-**g**\] **acc**=*acc* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-g**  
Print the threshold value in shell script style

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

**acc**=*acc* **\[required\]**  
Name of accumulation raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.threshold* finds optimal threshold for stream extraction.

## <span id="notes">NOTES</span>

The module finds a first tentative value of upslope area to be used as input to extract the river network using *r.stream.extract* or *r.watershed*. Real streams depend on many factors, such as rainfall, infiltration rate, geology, climate etc. i.e. the same topography in different parts of the world yields different real stream networks. This approach provides a best guess about what makes sense when looking only at the DEM.

## <span id="example">EXAMPLE</span>

<div class="code">

    r.threshold acc=accumulation_map

</div>

## <span id="see-also">SEE ALSO</span>

*[r.stream.extract](https://grass.osgeo.org/grass-stable/manuals/r.stream.extract.html), [r.watershed](https://grass.osgeo.org/grass-stable/manuals/r.watershed.html)*

## <span id="author">AUTHOR</span>

Margherita Di Leo (dileomargherita AT gmail DOT com)

## SOURCE CODE

Available at: [r.threshold source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.threshold) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.threshold))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
