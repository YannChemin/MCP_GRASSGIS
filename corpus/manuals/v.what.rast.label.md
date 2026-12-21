<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.what.rast.label*** - Uploads raster values and labels to vector point layer

## KEYWORDS

[vector](vector.html), [sampling](topic_sampling.html), [raster](keywords.html#raster), [position](keywords.html#position), [querying](keywords.html#querying), [attribute table](keywords.html#attribute%20table), [surface information](keywords.html#surface%20information)

## SYNOPSIS

<div id="name">

**v.what.rast.label**  

</div>

**v.what.rast.label --help**  

<div id="synopsis">

**v.what.rast.label** \[-**oc**\] **vector**=*name* **raster**=*name*\[,*name*,...\] \[**raster2**=*name*\[,*name*,...\]\] **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-o**  
Include columns of input vector map

**-c**  
Include point coordinates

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

**vector**=*name* **\[required\]**  
Name of vector map

Name vector points map for which to add raster values & labels

**raster**=*name\[,*name*,...\]* **\[required\]**  
Name of raster map(s) with labels to be queried

**raster2**=*name\[,*name*,...\]*  
Name of raster map(s) without labels to be queried

**output**=*name* **\[required\]**  
Name of output point layer

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.what.rast.label* retrieves raster values and labels from one or more given raster maps for each point stored in the input vector map. The name of the columns with the raster values start with *ID\_*, followed by the name of the raster layer from which the values are taken. For the name of the column with the raster labels, the name of the raster from which the label is taken is used.

Optionally, the user can define raster layers without labels. In that case only the raster values are uploaded to a column with the name of that raster.

Another option is to add columns with point coordinates to the attribute table of the output vector layer.

The user can opt to include the attribute columns of the input vector layer in the output. In that case, the columns with the raster values and labels will appear after the columns from the input vector layer.

## <span id="notes">NOTES</span>

Points and centroids with shared category number cannot be processed. To solve this, unique categories may be added with v.category in a separate layer. See *v.what.rast* for details.

If you only want to upload raster values at positions of vector points to the attribute table of that vector layer, use *v.what.rast* instead.

## <span id="examples">EXAMPLES</span>

Get the POI within the bounds of the land use map.

<div class="code">

    g.region raster=landuse
    v.in.region output=regionbounds
    v.select ainput=points_of_interest binput=regionbounds output=POI_select operator=within

</div>

Extract raster values and labels from landuse map. Columns from the input map (POI_select) are not included.

<div class="code">

    v.what.rast.label vector=POI_select raster=landuse raster2=elevation output=POI_landuse1

</div>

Extract raster values and labels from landuse map. Use the -0 flag to include the columns from the input map (POI_select)

<div class="code">

    v.what.rast.label -o vector=POI_select raster=landuse raster2=elevation output=POI_landuse2

</div>

Extract raster values and labels from landuse map and values from elevation map. Use the -0 flag to include the columns from the input map (POI_select)

<div class="code">

    v.what.rast.label -o vector=POI_select@user1 raster=landuse raster2=elevation output=POI_landuse3

</div>

Extract raster values and labels from landuse map and values from elevation map. Use the -0 flag to include the columns from the input map (POI_select). Use the -c flag to include the point coordinates

<div class="code">

    v.what.rast.label -o -c vector=POI_select@user1 raster=landuse@PERMANENT raster2=elevation@PERMANENT output=POI_landuse4

</div>

## <span id="see-also">SEE ALSO</span>

*[v.what.rast](https://grass.osgeo.org/grass-stable/manuals/v.what.rast.html), [v.what.rast.multi](v.what.rast.multi.html) (addon)*

## <span id="authors">AUTHORS</span>

*Paulo van Breugel*

## SOURCE CODE

Available at: [v.what.rast.label source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.what.rast.label) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.what.rast.label))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
