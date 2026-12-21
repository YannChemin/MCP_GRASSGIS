<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.reclass.area*** - Reclasses a raster map greater or less than user specified area size (in hectares).

## KEYWORDS

[raster](raster.html), [statistics](topic_statistics.html), [aggregation](keywords.html#aggregation)

## SYNOPSIS

<div id="name">

**r.reclass.area**  

</div>

**r.reclass.area --help**  

<div id="synopsis">

**r.reclass.area** \[-**cdimv**\] **input**=*name* **output**=*name* \[**value**=*float*\] \[**mode**=*string*\] \[**lower**=*float*\] \[**upper**=*float*\] \[**method**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Input map is clumped

**-d**  
Generate clumps including diagonal neighbors

**-i**  
Invert filter (remove clumps larger than lower and smaller than upper, only for method 'reclass')

**-m**  
Apply lower area threshold as "minsize" during clumping

**-v**  
Output vector map, do not convert back to raster (only for method 'rmarea')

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
Name of input raster map

**output**=*name* **\[required\]**  
Name for output raster map

**value**=*float*  
Value option that sets the area size limit (in hectares) (deprecated)

**mode**=*string*  
Keep only areas lesser or greater than specified value (deprecated)

Options: *lesser, greater*

**lower**=*float*  
Value for the lower area size limit (in hectares). Pixel clumps with areas below this value are removed.

**upper**=*float*  
Value for the upper area size limit (in hectares). Pixel clumps with areas above this value are removed.

**method**=*string*  
Method used for area size filtering

Options: *reclass, rmarea*

Default: *reclass*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.reclass.area* removes areas (pixel clumps) from a raster map that are smaller than a user specified **lower** area size and/or greater than a user-specified **upper** threshold (both in hectares). *r.reclass.area* provides two **method**s for filtering:

- *reclass* - raster-based filtering
- *rmarea* - vector-based filtering

With the *reclass* method, the input raster map is clumped and then reclassified using the clump size. With the **-m** flag, *reclass* method will remove small areas already during clumping, using the *minsize* option there. If the **-c** flag is used, *r.reclass.area* will skip the creation of a clumped raster and assume that the input raster map is already clumped. With the **-i** flag, the area size filter is inverted: clumps between the **lower** and **upper** thresholds are removed, while clumps smaller than **lower** or greater than **upper** are preserved. This flag is only supported with the *reclass* method and does not work with the *rmarea* method. The *rmarea* method converts the raster map to vector and removes areas outside the given thresholds using [v.clean](v.clean.md) and [v.edit](v.edit.md). With the **-v** flag the **output** is the filtered vector map instead of a raster. An important difference between the two methods with regard to the **lower** area size threshold is that **method=reclass** deletes these areas, whereas **method=rmarea** tries to merge these small areas with a neighbouring larger area if existing. Details are explained in [v.clean](v.clean.md) describing the behaviour of **tool=rmarea**.

## <span id="examples">EXAMPLES</span>

In this example, the ZIP code map in the North Carolina sample dataset is filtered for large areas (removing smaller areas from the map).

<div class="code">

    g.region raster=zipcodes -p
    r.report zipcodes unit=h

</div>

Extract only areas greater than 2000 ha, NULL otherwise:

<div class="code">

    r.reclass.area input=zipcodes output=zipcodes_larger2000ha greater=2000

    r.report zipcodes_larger2000ha unit=h

</div>

<div align="center" style="margin: 10px">

<img src="zipcodes_larger2000ha.png" width="800" height="264" />  
*Figure: r.reclass.area method=reclass*

</div>

In this example, the ZIP code map in the North Carolina sample dataset is filtered for smaller areas which are substituted with the value of the respective adjacent area with largest shared boundary. Reclass by substitutional removing of areas smaller than 1000 ha:

<div class="code">

    r.reclass.area input=zipcodes output=zipcodes_minor1000ha mode=lesser value=1000 method=rmarea

</div>

<div align="center" style="margin: 10px">

<img src="zipcodes_minor1000ha.png" width="800" height="264" />  
*Figure: r.reclass.area method=rmarea*

</div>

## <span id="see-also">SEE ALSO</span>

*[r.clump](r.clump.html), [r.reclass](r.reclass.html), [r.stats](r.stats.html), [v.to.rast](v.to.rast.html), [v.clean](v.clean.html), [v.edit](v.edit.html)*

## <span id="authors">AUTHORS</span>

NRCS,  
Markus Neteler,  
Stefan Blumentath

## SOURCE CODE

Available at: [r.reclass.area source code](https://github.com/OSGeo/grass/tree/main/scripts/r.reclass.area) ([history](https://github.com/OSGeo/grass/commits/main/scripts/r.reclass.area))

Latest change: Tuesday Oct 27 08:05:12 2026 in commit: 05e7f7f0a8cd75ec76b42dbfe18871a9d55b71d0

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
