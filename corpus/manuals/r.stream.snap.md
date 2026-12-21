<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.stream.snap*** - Snap point to modelled stream network.  
Input can be stream network, point vector map with outlets or outlet coordinates.

## KEYWORDS

[raster](raster.html), [hydrology](topic_hydrology.html), [stream network](keywords.html#stream%20network), [basins creation](keywords.html#basins%20creation)

## SYNOPSIS

<div id="name">

**r.stream.snap**  

</div>

**r.stream.snap --help**  

<div id="synopsis">

**r.stream.snap** **input**=*name* **output**=*name* \[**stream_rast**=*name*\] \[**accumulation**=*name*\] \[**threshold**=*float*\] \[**radius**=*integer*\] \[**memory**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*name* **\[required\]**  
Name of input vector map

Name of input vector points map

**output**=*name* **\[required\]**  
Name for output vector points map

**stream_rast**=*name*  
Name of input raster map with stream network

**accumulation**=*name*  
Name of input accumulation raster map

**threshold**=*float*  
Minimum accumulation threshold to snap

Default: *-1*

**radius**=*integer*  
Maximum distance to snap (in cells)

Default: *1*

**memory**=*integer*  
Max memory used (MB)

Default: *300*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#options" class="toc">OPTIONS</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The module *r.stream.snap* is a supplementary module for *[r.stream.extract](https://grass.osgeo.org/grass-stable/manuals/r.stream.extract.html)* and *[r.stream.basins](r.stream.basins.html)* to correct the position of outlets or stream initial points as they do not lie on the streamlines.

For the outlet, the point is snapped to the nearest point which lies on the streamline.

For the stream initial points, when there is a small tributary near the main stream, the accumulation threshold shall be high enough to force the program ignoring this tributary and snap to the main stream. If there is no accumulation map, the points will be snapped to the nearest stream line, which in particular situations may be wrong. Because the *r.stream.\** modules are prepared to work with MFD accumulation maps, both stream network and accumulation map are necessary.

While it is assumed that the accumulation map is a MFD map, if the stream network is not supplied, the snap point is calculated in different way: the threshold is used to select only those points in the search radius which have accumulation value greater than the given threshold. The next mean value of these points is calculated and its value is taken as a new threshold. This procedure guarantees that points are snapped to the center of the stream tube. While for inits small thresholds are in use, it is probable that points were snapped to the stream tube border instead of its center.

It is strongly recommended to use both stream network (even pre-generated with small accumulation threshold) and accumulation raster map, than accumulation or stream raster map only.

## <span id="options">OPTIONS</span>

**stream_rast**  
Stream network created by *[r.stream.extract](https://grass.osgeo.org/grass-stable/manuals/r.stream.extract.html)* or *[r.watershed](https://grass.osgeo.org/grass-stable/manuals/r.watershed.html)*. If used, the points are snapped to the nearest streamline point whose accumulation is greater than the threshold. If the accumulation is not used, the point is snapped to the nearest stream.

**accumulation**  
Accumulation map created with *[r.watershed](https://grass.osgeo.org/grass-stable/manuals/r.watershed.html)* and used to generate the stream network with *[r.stream.extract](https://grass.osgeo.org/grass-stable/manuals/r.stream.extract.html)*. If the stream network is not used, the point is adaptively snapped to the point where the value is greater than mean values of accumulation greater than given threshold in a search radius. See the description for details.

**radius**  
Search radius (in cells). If there are no streams in the search radius, the point is not snapped. If there are no cells with accumulation greater than accumulation threshold, the point also is not snapped.

**threshold**  
Minimum value of accumulation to snap the point. This option is added to the snap stream inits to the stream tubes and to distinguish between local tributaries and main streams.

**input**  
Vector file containing outlets or inits as vector points. Only point's categories are used. Any table attached to it is ignored. Every point shall have its own unique category.

**output**  
Vector file containing outlets or inits after snapping. On layer 1, the original categories are preserved, on layer 2 there are four categories which mean:

1.  skipped (not in use yet)
2.  unresolved (points remain unsnapped due to lack of streams in search radius
3.  snapped (points snapped to streamlines)
4.  correct (points which remain on their original position, which were originally corrected)

## <span id="example">EXAMPLE</span>

<div class="code">

    g.region -p -a raster=elevation
    r.watershed elevation=elevation threshold=10000 drainage=dirs stream=streams accumulation=accum
    # snap a point sampled in the riverine landscape to the calculated river network
    r.stream.snap input=mysampleoutlet output=mysampleoutlet_snapped stream_rast=streams accumulation=accum

</div>

## <span id="see-also">SEE ALSO</span>

*[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html), [r.patch](https://grass.osgeo.org/grass-stable/manuals/r.patch.html), [r.reclass](https://grass.osgeo.org/grass-stable/manuals/r.reclass.html), [r.stream.extract](https://grass.osgeo.org/grass-stable/manuals/r.stream.extract.html), [r.stream.basins](r.stream.basins.html), [r.stream.channel](r.stream.channel.html), [r.stream.order](r.stream.order.html), [r.stream.segment](r.stream.segment.html), [r.stream.slope](r.stream.slope.html), [r.stream.stats](r.stream.stats.html), [r.stream.distance](r.stream.distance.html), [r.watershed](https://grass.osgeo.org/grass-stable/manuals/r.watershed.html)*

See also [r.streams.\* modules](https://grasswiki.osgeo.org/wiki/R.stream.*_modules) wiki page.

## <span id="author">AUTHOR</span>

Jarek Jasiewicz, Adam Mickiewicz University, Geoecology and Geoinformation Institute.

## SOURCE CODE

Available at: [r.stream.snap source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.stream.snap) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.stream.snap))

Latest change: Thursday Feb 26 02:30:19 2026 in commit: 76a26c60f2f909d4901d56e482b7377e807ecc34

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
