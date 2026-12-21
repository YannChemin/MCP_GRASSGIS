<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.stream.profiler*** - Build a linked stream network: each link knows its downstream link

## KEYWORDS

[vector](vector.html), [stream network](topic_stream_network.html), [hydrology](keywords.html#hydrology), [geomorphology](keywords.html#geomorphology)

## SYNOPSIS

<div id="name">

**v.stream.profiler**  

</div>

**v.stream.profiler --help**  

<div id="synopsis">

**v.stream.profiler** **cat**=*string* **streams**=*name* \[**outstream**=*name*\] \[**direction**=*string*\] \[**elevation**=*name*\] \[**accumulation**=*name*\] \[**slope**=*name*\] \[**units**=*string*\] \[**accum_mult**=*float*\] \[**window**=*name*\] \[**plots**=*string*\[,*string*,...\]\] \[**outfile_original**=*string*\] \[**outfile_smoothed**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**cat**=*string* **\[required\]**  
Starting line segment category

**streams**=*name* **\[required\]**  
Vector input of stream network created by r.stream.extract

Or data source for direct OGR access

**outstream**=*name*  
Vector output stream

Name for output vector map

**direction**=*string*  
Which directon to march: up or down

Options: *upstream, downstream*

Default: *downstream*

**elevation**=*name*  
Topography (DEM)

Name of input raster map

**accumulation**=*name*  
Flow accumulation raster

Name of input raster map

**slope**=*name*  
Map of slope created by r.slope.area

Name of input raster map

**units**=*string*  
Flow accumulation units

Options: *m2, km2, cumecs, cfs*

**accum_mult**=*float*  
Multiplier to convert flow accumulation to your chosen unit

Default: *1*

**window**=*name*  
Averaging distance \[map units\]

Name of input raster map

**plots**=*string\[,*string*,...\]*  
Plots to generate

Options: *LongProfile, SlopeAccum, SlopeDistance, AccumDistance*

**outfile_original**=*string*  
output file for data on original grid

**outfile_smoothed**=*string*  
output file for data on smoothed grid

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.stream.profiler* builds and exports plots and data sets of river long profiles, slope-accumulation (e.g., slope-area), and more for topographic analysis. It currently works only in a downstream-directed walk, for a single channel, from the chosen segment until the downstream-most point in the network. It takes in the adjacency structure supplied by [v.stream.network](v.stream.network).

## <span id="references">REFERENCES</span>

None (yet)

## <span id="see-also">SEE ALSO</span>

*[v.stream.network](v.stream.network.html)*

## <span id="author">AUTHOR</span>

Andrew D. Wickert

## SOURCE CODE

Available at: [v.stream.profiler source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.stream.profiler) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.stream.profiler))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
