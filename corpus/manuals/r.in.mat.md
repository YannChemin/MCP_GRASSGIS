<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.in.mat*** - Imports a binary MAT-File(v4) to a GRASS raster.

## KEYWORDS

[raster](raster.html), [import](topic_import.html)

## SYNOPSIS

<div id="name">

**r.in.mat**  

</div>

**r.in.mat --help**  

<div id="synopsis">

**r.in.mat** **input**=*name* \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of input MAT-File(v4)

**output**=*name*  
Name for output raster map (override)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#todo" class="toc">TODO</a>
- <a href="#known-issues" class="toc">KNOWN ISSUES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.in.mat* will import a GRASS raster map from a Version 4 MAT-File which was created with Matlab or Octave. Attributes such as map title and bounds will also be imported if they exist.  
  
Specifically, the following array variables will be read:  

- **map_data**
- **map_name**
- **map_title**
- **map_northern_edge**
- **map_southern_edge**
- **map_eastern_edge**
- **map_western_edge**

Any other variables in the MAT-file will be simply skipped over.  
  
The '**map_name**' variable is optional, if it exists, and is valid, the new map will be thus named. If it doesn't exist or a name is specified with the **output=** option, the raster map's name will be set to "`MatFile`" or the name specified respectively. (maximum 64 characters; normal GRASS naming rules apply)  
  
The '**map_title**' variable is optional, the map's title is set if it exists.  
  
The '**map_northern_edge**' and like variables are mandatory unless the user is importing to a "XY" non-georeferenced project (e.g. imagery data). Latitude and longitude values should be in decimal form.

## <span id="notes">NOTES</span>

*r.in.mat* imports a Version 4 MAT-File. These files can be successfully created with more modern versions of Matlab and Octave (see "EXAMPLES" below).  
  
Everything should be Endian safe, so the file to be imported can be simply copied between different system architectures without binary translation (caveat: see "TODO" below).  
  
As there is no IEEE value for `NaN` in integer arrays, GRASS's null value may be used to represent it within these maps. Usually Matlab will save any integer based matrix with `NaN` values as a double-precision floating point array, so this usually isn't an issue. To save space, once the map is loaded into GRASS you can convert it back to an integer map with the following command:

<div class="code">

    r.mapcalc "int_map = int(MATFile_map)"

</div>

`NaN` values in either floating point or double-precision floating point matrices should translate into null values as expected.  
  
*r.in.mat* must load the entire map array into memory before writing, therefore it might have problems with *huge* arrays. (a 3000x4000 DCELL map uses about 100mb RAM)  
  
GRASS defines its map bounds at the outer-edge of the bounding cells, not at the coordinates of their centroids. Thus, the following Matlab commands may be used to determine and check the map's resolution information will be correct:

<div class="code">

        [rows cols] = size(map_data)
        x_range = map_eastern_edge - map_western_edge
        y_range = map_northern_edge - map_southern_edge
        ns_res = y_range/rows
        ew_res = x_range/cols

</div>

  
Remember Matlab arrays are referenced as `(row,column)`, i.e. `(y,x)`.  
  
In addition, *r.in.mat* and *r.out.mat* make for a nice binary container format for transferring georeferenced maps around, even if you don't use Matlab or Octave.

## <span id="examples">EXAMPLES</span>

In Matlab, save with:

<div class="code">

    save filename.mat map_* -v4

</div>

In Octave, save with:

<div class="code">

    save -mat4-binary filename.mat map_*

</div>

  

## <span id="todo">TODO</span>

Robust support for mixed-Endian importation. *(This is a work in progress, please help by reporting any failures to the [GRASS bug tracking system](https://github.com/OSGeo/grass/issues)*;  
Add support for importing map history, category information, color map, etc. if they exist.  
Option to import a version 5 MAT-File, with map and support information stored in a single structured array.

## <span id="known-issues">KNOWN ISSUES</span>

If you encounter any problems, please contact the GRASS Development Team.

## <span id="see-also">SEE ALSO</span>

*[r.out.mat](r.out.mat.html), [r.in.ascii](r.in.ascii.html), [r.in.bin](r.in.bin.html), [r.mapcalc](r.mapcalc.html), [r.null](r.null.html).*

*The [Octave](http://www.octave.org) project*

## <span id="author">AUTHOR</span>

Hamish Bowman  
*Department of Marine Science  
University of Otago  
New Zealand*

## SOURCE CODE

Available at: [r.in.mat source code](https://github.com/OSGeo/grass/tree/main/raster/r.in.mat) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.in.mat))

Latest change: Wednesday Sep 02 22:29:57 2026 in commit: c1d26452e11fb2bc542ade2ec75a5366931109bc

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
