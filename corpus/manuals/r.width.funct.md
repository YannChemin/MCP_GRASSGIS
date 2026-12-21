<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.width.funct*** - Calculates the Width Function of a watershed basin.

## KEYWORDS

[raster](raster.html), [hydrology](topic_hydrology.html)

## SYNOPSIS

<div id="name">

**r.width.funct**  

</div>

**r.width.funct --help**  

<div id="synopsis">

**r.width.funct** **map**=*name* **image**=*image* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**map**=*name* **\[required\]**  
Distance to outlet map (from r.stream.distance)

**image**=*image* **\[required\]**  
Name for output graph file (png)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#input" class="toc">Input</a>
  - <a href="#output" class="toc">Output</a>
- <a href="#example" class="toc">EXAMPLE</a>
  - <a href="#dependencies" class="toc">Dependencies</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.width.funct* produces the Width Function of a basin. The Width Function W(x) gives the number of the cells in a basin at a flow distance x from the outlet (it is also referred as distance-area function). It is important to underline the fact that the distance is not the euclidean one, but it is measured along the flowpath towards the outlet.

### <span id="input">Input</span>

*Distance to outlet map:* Input map, required. It is obtained by r.stream.distance (with the option: distance to outlet, flag -o).

*Output plot:* Path and name of the plot.

### <span id="output">Output</span>

It provides the quantiles of the area - distance distribution and the plot of the Width Function. In x axis is reported the distance and in y axis is the area.

## <span id="example">EXAMPLE</span>

North Carolina sample dataset example:

<div class="code">

    g.region raster=elevation -p

    # Calculate flow direction
    r.stream.extract elevation=elevation threshold=1000 \
    direction=direction

    # Create outlet point
    echo "637304.924954,218617.100523" | v.in.ascii input=- sep=',' out=outlet

    # Convert outlet point to raster
    v.to.rast input=outlet type=point output=outlet use=cat

    # Calculate distance to outlet map
    r.stream.distance -o stream_rast=outlet \
    direction=direction distance=dist2out

    # Calculate width function
    r.width.funct map=dist2out image=/tmp/my_basin

</div>

### <span id="dependencies">Dependencies</span>

- Matplotlib

## <span id="see-also">SEE ALSO</span>

*[r.stream.distance](r.stream.distance.html), [r.basin](https://grass.osgeo.org/grass-stable/manuals/r.basin.html),*

## <span id="references">REFERENCES</span>

- *Rodriguez-Iturbe I., Rinaldo A. — Fractal River Basins, Chance and Self-Organization. Cambridge Press (2001)*
- *In Italian: Di Leo M., Di Stefano M., Claps P., Sole A. — Caratterizzazione morfometrica del bacino idrografico in GRASS GIS (Morphometric characterization of the catchment in GRASS GIS environment), [Geomatics Workbooks](https://www.geolab.polimi.it/volume-9/), n. 9 (2010)*

## <span id="authors">AUTHORS</span>

Margherita Di Leo (grass-dev AT lists DOT osgeo DOT org), Massimo Di Stefano, Francesco Di Stefano

## SOURCE CODE

Available at: [r.width.funct source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.width.funct) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.width.funct))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
