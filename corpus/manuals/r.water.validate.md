<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.water.validate*** - Compares estimated watermap with raster reference.

## KEYWORDS

[hydrology](hydrology.html), [raster](topic_raster.html)

## SYNOPSIS

<div id="name">

**r.water.validate**  

</div>

**r.water.validate --help**  

<div id="synopsis">

**r.water.validate** **input_reference**=*string* **input_watermap**=*string* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**input_reference**=*string* **\[required\]**  
Input raster dataset containing reference water areas

Non-water areas must be 0, water areas must be 1

**input_watermap**=*string* **\[required\]**  
Estimated watermap to be compared with reference

Non-water areas must be 0, water areas must be 1

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.water.validate* compares the estimated watermap with a raster map reference.

## <span id="notes">NOTES</span>

## <span id="see-also">SEE ALSO</span>

*[Overview of t.sentinel_1.water toolset](t.sentinel_1.water.html)*

*[i.sentinel_1.import](i.sentinel_1.import.html) (addon), [i.segment](https://grass.osgeo.org/grass-stable/manuals/i.segment.html)*

## <span id="author">AUTHOR</span>

Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

## SOURCE CODE

Available at: [r.water.validate source code](https://github.com/OSGeo/grass-addons/tree/mundialis/t.sentinel_1.water/r.water.validate) ([history](https://github.com/OSGeo/grass-addons/commits/mundialis/t.sentinel_1.water/r.water.validate))

Latest change: Friday Sep 11 11:03:37 2026 in commit: cace72565b69eadeaa6716f2f2f7d7393e64f669

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
