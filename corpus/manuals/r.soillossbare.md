<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.soillossbare*** - Calculates annual soil loss \[t/(ha\*a)\] for bare soil. Use r.soillosscropland.py afterwards for grown soil.

## KEYWORDS

[erosion](erosion.html), [raster](topic_raster.html), [bare soil](keywords.html#bare%20soil), [potential soilloss](keywords.html#potential%20soilloss)

## SYNOPSIS

<div id="name">

**r.soillossbare**  

</div>

**r.soillossbare --help**  

<div id="synopsis">

**r.soillossbare** \[-**r**\] **soillossbare**=*name* **flowaccmethod**=*name* **elevation**=*name* **resolution**=*float* **kfactor**=*name* **rfactor**=*name* \[**fieldblock**=*name*\] \[**map**=*name*\] \[**flowacc**=*name*\] \[**constant_m**=*float*\] \[**constant_n**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Remove intermediate results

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

**soillossbare**=*name* **\[required\]**  
Output map (soilloss for ungrown soil)

**flowaccmethod**=*name* **\[required\]**  
Module for flowaccumulation calculation

Options: *r.terraflow, r.flow, r.watershed*

Default: *r.terraflow*

**elevation**=*name* **\[required\]**  
Digital Elevation Model

**resolution**=*float* **\[required\]**  
Resolution of Digital Elevation Model (x y)

Default: *2*

**kfactor**=*name* **\[required\]**  
K-Factor (soil erodibility factor)

**rfactor**=*name* **\[required\]**  
R-Factor (rain erosivity factor)

**fieldblock**=*name*  
Fieldblock raster map with NULL/0-values as barrier

**map**=*name*  
Fieldblock vector map

**flowacc**=*name*  
Flowaccumulation raster map (instead of calculation)

**constant_m**=*float*  
RUSLE3D exponential m (0.2..0.6)

Default: *0.4*

**constant_n**=*float*  
RUSLE3D exponential n (1.2..1.6)

Default: *1.3*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.soillossbare* calculates the annual soil loss \[t/(ha\*a)\] for bare soil. Generates a "out_soillossbare" raster map and intermediate results.

Also use *r.soillosscropland* afterwards for grown soil.

## <span id="references">REFERENCES</span>

Mitasova H, Mitas L, 1999. Modeling soil detachment with RUSLE 3d using GIS. <http://fatra.cnr.ncsu.edu/~hmitaso/gmslab/erosion/usle.html>

## <span id="see-also">SEE ALSO</span>

*[r.soillosscropland](r.soillosscropland.html)*

## <span id="author">AUTHOR</span>

Martin Zbinden

## SOURCE CODE

Available at: [r.soillossbare source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.soillossbare) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.soillossbare))

Latest change: Saturday Sep 12 16:38:19 2026 in commit: e3574a74dfe25f37644b4f760cc2a8a563c28ee2

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
