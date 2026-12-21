<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.out.xyz*** - Exports a raster map to a text file as x,y,z values based on cell centers.

## KEYWORDS

[raster](raster.html), [export](topic_export.html), [output](keywords.html#output), [ASCII](keywords.html#ASCII), [conversion](keywords.html#conversion)

## SYNOPSIS

<div id="name">

**r.out.xyz**  

</div>

**r.out.xyz --help**  

<div id="synopsis">

**r.out.xyz** \[-**i**\] **input**=*name*\[,*name*,...\] \[**output**=*name*\] \[**separator**=*character*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-i**  
Include no data values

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

**input**=*name\[,*name*,...\]* **\[required\]**  
Name of input raster map(s)

**output**=*name*  
Name for output file (if omitted or "-" output to stdout)

**separator**=*character*  
Field separator

Special characters: pipe, comma, space, tab, newline

Default: *pipe*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#todo" class="toc">TODO</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The *r.out.xyz* module exports a raster map as a list of x,y,z values into an ASCII text file.

## <span id="notes">NOTES</span>

This module will by default not export x,y coordinates for raster cells containing a NULL value. This includes cells masked by a raster mask. Using the flag **-i** also these raster cells will be included in the exported data.

This module, as all GRASS raster modules, will export cells based on the current region settings. See the *g.region* module for details.

The *r.out.ascii* module should be used to export an array (of size row x column) containing z values.

*r.out.xyz* can combine several input raster maps, which can be convenient when it comes to e.g. produce ASCII point cloud files.

*r.out.xyz* is simply a front-end to "`r.stats -1g[n]`".

## <span id="examples">EXAMPLES</span>

In this example, a LiDAR elevation map in the North Carolina sample dataset is exported to CSV format.

<div class="code">

    g.region raster=elev_lid792_1m -p
    r.out.xyz input=elev_lid792_1m output=elev_lid792_1m.csv separator=","

</div>

In this example, elevation data from the North Carolina dataset are exported along with R,G,B triplet of the related orthophoto into a combined file (requires the import of the supplementary high-resolution [color orthophoto](https://grass.osgeo.org/sampledata/north_carolina/ortho2010_t792_subset_20cm.tif), here called "ortho2010_t792"):

<div class="code">

    g.region raster=elev_lid792_1m res=1 -a -p
    r.out.xyz input=elev_lid792_1m,ortho2010_t792.red,ortho2010_t792.green,ortho2010_t792.blue \
            separator=space output=pointcloud.asc

    # validate: X Y Z R G B
    head -n 3 pointcloud.asc
    638300.5 220749.5 126.338218689 78 84 71
    638301.5 220749.5 126.3381958008 93 101 86
    638302.5 220749.5 126.3414840698 68 77 59

</div>

## <span id="todo">TODO</span>

Implement this script as a *r.out.ascii* option?

## <span id="see-also">SEE ALSO</span>

*[g.region](g.region.html), [r.mask](r.mask.html) [r.out.ascii](r.out.ascii.html), [r.stats](r.stats.html)*

## <span id="author">AUTHOR</span>

M. Hamish Bowman  
*Dept. Marine Science  
Otago University, New Zealand*

## SOURCE CODE

Available at: [r.out.xyz source code](https://github.com/OSGeo/grass/tree/main/scripts/r.out.xyz) ([history](https://github.com/OSGeo/grass/commits/main/scripts/r.out.xyz))

Latest change: Wednesday Sep 16 22:07:42 2026 in commit: e8fd76f1e2baf4128da36c04e038643f45ddf6a3

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
