<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.centroids*** - Creates vector map of centroids from raster of "clumps".

## KEYWORDS

[raster](raster.html), [centroid](topic_centroid.html), [clumps](keywords.html#clumps), [vector](keywords.html#vector), [centerpoint](keywords.html#centerpoint)

## SYNOPSIS

<div id="name">

**r.centroids**  

</div>

**r.centroids --help**  

<div id="synopsis">

**r.centroids** **input**=*name* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Raster map of clumps, clusters of same-valued pixels

**output**=*name* **\[required\]**  
Name for output vector map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.centroids* is a wrapper function for [r.volume](https://grass.osgeo.org/grass-stable/manuals/r.volume.html) that computes the center point of raster clumps of data (neighboring, same-valued pixels). The centroids will always fall within the clump so they may not be the true, mathematical centroid. The centroids will always fall at the center of a pixel.

*r.centroids* requires an input raster containing clumps of data such as the output of [r.clump](https://grass.osgeo.org/grass-stable/manuals/r.clump.html).

## <span id="examples">EXAMPLES</span>

Find the centroids of the basins map (North Carolina sample dataset). First, set computational area.

<div class="code">

    g.region raster=basin_50K

</div>

Then, compute the centroids.

<div class="code">

    r.centroids input=basin_50K output=centroids50K

</div>

[<img src="r_centroids_basin_50K.png" data-border="0" width="600" alt="r.centroids results" />](r_centroids_basin_50K.png)

## <span id="see-also">SEE ALSO</span>

*[r.volume](https://grass.osgeo.org/grass-stable/manuals/r.volume.html)* *[r.clump](https://grass.osgeo.org/grass-stable/manuals/r.clump.html)*

## <span id="author">AUTHOR</span>

Caitlin Haedrich, *Center for Geospatial Analytics, North Carolina State University*, January, 2021.

## SOURCE CODE

Available at: [r.centroids source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.centroids) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.centroids))

Latest change: Wednesday Jul 15 17:22:10 2026 in commit: 6a3492de1ebb92beebe73761d8b49f5a645a3a93

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
