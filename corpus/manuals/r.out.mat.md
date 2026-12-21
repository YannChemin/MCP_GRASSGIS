<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.out.mat*** - Exports a GRASS raster to a binary MAT-File.

## KEYWORDS

[raster](raster.html), [export](topic_export.html), [output](keywords.html#output)

## SYNOPSIS

<div id="name">

**r.out.mat**  

</div>

**r.out.mat --help**  

<div id="synopsis">

**r.out.mat** **input**=*name* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of input raster map

**output**=*name* **\[required\]**  
Name for output binary MAT file

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#todo" class="toc">TODO</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.out.mat* will export a GRASS raster map to a MAT-File which can be loaded into Matlab or Octave for plotting or further analysis. Attributes such as map title and bounds will also be exported into additional array variables.  
  
Specifically, the following array variables are created:  

- **map_data**
- **map_name**
- **map_title** (if it exists)
- **map_northern_edge**
- **map_southern_edge**
- **map_eastern_edge**
- **map_western_edge**

  
In addition, *r.out.mat* makes for a nice binary container format for transferring georeferenced maps around, even if you don't use Matlab or Octave.

## <span id="notes">NOTES</span>

*r.out.mat* exports a Version 4 MAT-File. These files should successfully load into more modern versions of Matlab and Octave without any problems.  
  
Everything should be Endian safe, so the resultant file can be simply copied between different system architectures without binary translation.  
  
As there is no IEEE value for `NaN` for integer maps, GRASS's null value is used to represent it within these maps. You'll have to do something like this to clean them once the map is loaded into Matlab:

<div class="code">

        map_data(find(map_data < -1e9)) = NaN;

</div>

Null values in maps containing either floating point or double-precision floating point data should translate into `NaN` values as expected.  
  
*r.out.mat* must load the entire map into memory before writing, therefore it might have problems with *huge* maps. (a 3000x4000 DCELL map uses about 100mb RAM)  
  
GRASS defines its map bounds at the outer-edge of the bounding cells, not at the coordinates of their centroids. Thus, the following Matlab commands may be used to determine the map's resolution information:

<div class="code">

        [rows cols] = size(map_data)
        x_range = map_eastern_edge - map_western_edge
        y_range = map_northern_edge - map_southern_edge
        ns_res = y_range/rows
        ew_res = x_range/cols

</div>

  

## <span id="example">EXAMPLE</span>

In Matlab, plot with either:

<div class="code">

    imagesc(map_data), axis equal, axis tight, colorbar

</div>

or

<div class="code">

    contourf(map_data, 24), axis ij, axis equal, axis tight, colorbar

</div>

  

## <span id="todo">TODO</span>

Add support for exporting map history, category information, color map, etc.  
Option to export as a version 5 MAT-File, with map and support information stored in a single structured array.

## <span id="see-also">SEE ALSO</span>

*[r.in.mat](r.in.mat.html)  
[r.out.ascii](r.out.ascii.html), [r.out.bin](r.out.bin.html)  
[r.null](r.null.html)  
The [Octave](http://www.octave.org) project*

## <span id="author">AUTHOR</span>

Hamish Bowman  
*Department of Marine Science  
University of Otago  
New Zealand*  

## SOURCE CODE

Available at: [r.out.mat source code](https://github.com/OSGeo/grass/tree/main/raster/r.out.mat) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.out.mat))

Latest change: Wednesday Sep 02 22:29:57 2026 in commit: c1d26452e11fb2bc542ade2ec75a5366931109bc

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
