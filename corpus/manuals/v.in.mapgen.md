<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.in.mapgen*** - Imports Mapgen or Matlab-ASCII vector maps into GRASS.

## KEYWORDS

[vector](vector.html), [import](topic_import.html)

## SYNOPSIS

<div id="name">

**v.in.mapgen**  

</div>

**v.in.mapgen --help**  

<div id="synopsis">

**v.in.mapgen** \[-**fz**\] **input**=*name* \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-f**  
Input map is in Matlab format

**-z**  
Create a 3D vector points map from 3 column Matlab data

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
Name of input file in Mapgen/Matlab format

**output**=*name*  
Name for output vector map (omit for display to stdout)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.in.mapgen* allows the user to import Mapgen or Matlab vector maps into GRASS.

## <span id="notes">NOTES</span>

This module only imports data into vector lines.

The user can get coastline data in Mapgen or Matlab format from NOAA's Coastline Extractor at <https://www.ngdc.noaa.gov/mgg/shorelines/shorelines.html>.

Matlab vector line maps are simply a series of "x y" data points. Lines are separated by a row containing `NaN NaN`. Output from Matlab with this command:  

<div class="code">

        save filename.txt arrayname -ASCII

</div>

The user can import 3D lines from Matlab by exporting a 3 column array and using the **-z** flag.

## <span id="see-also">SEE ALSO</span>

*[v.in.ascii](v.in.ascii.html)*

## <span id="authors">AUTHORS</span>

Based on *v.in.mapgen.sh* for GRASS 5.0 by Andreas Lange  
Rewritten for GRASS 6 by Hamish Bowman

## SOURCE CODE

Available at: [v.in.mapgen source code](https://github.com/OSGeo/grass/tree/main/scripts/v.in.mapgen) ([history](https://github.com/OSGeo/grass/commits/main/scripts/v.in.mapgen))

Latest change: Thursday Nov 06 22:27:54 2025 in commit: 298b38614712934179355ea767403d6bfea8f5f9

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
