<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.hypso*** - Outputs a hypsometric and hypsographic graph.

## KEYWORDS

[raster](raster.html)

## SYNOPSIS

<div id="name">

**r.hypso**  

</div>

**r.hypso --help**  

<div id="synopsis">

**r.hypso** \[-**ab**\] **map**=*name* **image**=*image* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-a**  
Generate hypsometric curve

**-b**  
Generate hypsographic curve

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

**map**=*name* **\[required\]**  
Name of input elevation raster map

**image**=*image* **\[required\]**  
Name for output graph file (png)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#flags:" class="toc">Flags:</a>
- <a href="#example" class="toc">EXAMPLE</a>
  - <a href="#dependencies" class="toc">Dependencies</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.hypso* produces the hypsometric and hypsographic curve related to a digital elevation model and prints the percentiles.

## <span id="notes">NOTES</span>

The *hypsographic curve* gives the distribution of surfaces in different altitude ranges. Each point on the function reports on the y-axis the elevation and on the x-axis the portion of the basin surface placed above such elevation value. The *hypsometric curve* uses adimensional axes.

## <span id="flags:">Flags:</span>

-a: generates hypsometric curve

-b: generates hyposographic curve

## <span id="example">EXAMPLE</span>

<div class="code">

    r.hypso -b map=elevation image=/tmp/hypso

</div>

generates hypsographic curve, and

<div class="code">

    r.hypso -a map=elevation image=/tmp/hypso

</div>

generates hypsometric curve.

### <span id="dependencies">Dependencies</span>

- Matplotlib

## <span id="see-also">SEE ALSO</span>

*[r.basin](https://grass.osgeo.org/grass-stable/manuals/r.basin.html),*

## <span id="references">REFERENCES</span>

*Rodriguez-Iturbe I., Rinaldo A. — Fractal River Basins, Chance and Self-Organization. Cambridge Press (2001)*

*In Italian: Di Leo M., Di Stefano M., Claps P., Sole A. — Caratterizzazione morfometrica del bacino idrografico in GRASS GIS (Morphometric characterization of the catchment in GRASS GIS environment), [Geomatics Workbooks](https://www.geolab.polimi.it/volume-9/), n. 9 (2010)*

## <span id="authors">AUTHORS</span>

Margherita Di Leo (grass-dev AT lists DOT osgeo DOT org), Massimo Di Stefano, Francesco Di Stefano

## SOURCE CODE

Available at: [r.hypso source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.hypso) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.hypso))

Latest change: Tuesday Jan 06 21:39:11 2026 in commit: 22f101f1686a37f902e9631c79a905d905c66bf2

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
