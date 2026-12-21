<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.centroids*** - Adds missing centroids to closed boundaries.

## KEYWORDS

[vector](vector.html), [centroid](topic_centroid.html), [area](keywords.html#area)

## SYNOPSIS

<div id="name">

**v.centroids**  

</div>

**v.centroids --help**  

<div id="synopsis">

**v.centroids** **input**=*name* **output**=*name* \[**option**=*string*\] \[**layer**=*string*\] \[**cat**=*integer*\] \[**step**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

Or data source for direct OGR access

**output**=*name* **\[required\]**  
Name for output vector map

**option**=*string*  
Action to be taken

Options: *add*

Default: *add*

**layer**=*string*  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**cat**=*integer*  
Category number starting value

Default: *1*

**step**=*integer*  
Category increment

Default: *1*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

In GRASS, a centroid is a point within a closed ring of boundaries. A vector area is defined as composite entity consisting of a set of closed boundaries and a centroid. The attribute information associated with this area is linked to the centroid. The *v.centroids* module adds centroids to closed boundaries in the **input** file and assigns a category number to them. The starting value as well as the increment size may be set using optional parameters.

Multiple attributes may be linked to a single vector entity through numbered fields referred to as layers. Refer to *v.category* for more details, as *v.centroids* is simply a frontend to that module.

The boundary itself is often stored without any category reference as it can mark the border between two adjacent areas. Thus it would be ambiguous as to which feature the attribute would belong. In some cases it may, for example, represent a road between two parcels of land. In this case it is entirely appropriate for the boundary to contain category information.

## <span id="examples">EXAMPLES</span>

Create an area from a closed line using North Carolina sample dataset:

<div class="code">

    v.type input=busroute11 output=busroute11_boundary from_type=line to_type=boundary
    v.centroids input=busroute11_boundary output=busroute11_area

</div>

<div align="center" style="margin: 10px">

[<img src="v_centroids.png" data-border="0" width="600" height="300" alt="v.centroids example" />](v_centroids.png)  
*Figure: Creating area from closed line*

</div>

## <span id="see-also">SEE ALSO</span>

*[v.category](v.category.html)*

## <span id="authors">AUTHORS</span>

module: M. Hamish Bowman, Dept. Marine Science, Otago University, New Zealand  
help page: Trevor Wiens

## SOURCE CODE

Available at: [v.centroids source code](https://github.com/OSGeo/grass/tree/main/scripts/v.centroids) ([history](https://github.com/OSGeo/grass/commits/main/scripts/v.centroids))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
