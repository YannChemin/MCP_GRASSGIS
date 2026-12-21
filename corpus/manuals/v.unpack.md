<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.unpack*** - Imports a GRASS specific vector archive file (packed with v.pack) as a vector map

## KEYWORDS

[vector](vector.html), [import](topic_import.html), [copying](keywords.html#copying)

## SYNOPSIS

<div id="name">

**v.unpack**  

</div>

**v.unpack --help**  

<div id="synopsis">

**v.unpack** \[-**op**\] **input**=*name.pack* \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-o**  
Override projection check (use current projects's CRS)

Assume that the dataset has same coordinate reference system as the current project

**-p**  
Print projection information of input pack file and exit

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

**input**=*name.pack* **\[required\]**  
Name of input pack file

**output**=*name*  
Name for output vector map

Default: taken from input file internals

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.unpack* allows unpacking vector maps packed by *[v.pack](v.pack.html)*.

## <span id="notes">NOTES</span>

Name of the vector map is determined by default from pack file internals. Optionally the name can be given by **output** parameter.

## <span id="example">EXAMPLE</span>

Pack up vector map *random_point* into *random_point.pack* file.

<div class="code">

    v.pack input=random_point

</div>

the vector map can be afterwards unpacked by

<div class="code">

    v.unpack input=random_point.pack

</div>

## <span id="see-also">SEE ALSO</span>

*[v.pack](v.pack.html), [v.in.ogr](v.in.ogr.html), [r.pack](r.pack.html)*

## <span id="author">AUTHOR</span>

Luca Delucchi, Fondazione E. Mach (Italy), based on the *r.unpack* code

## SOURCE CODE

Available at: [v.unpack source code](https://github.com/OSGeo/grass/tree/main/scripts/v.unpack) ([history](https://github.com/OSGeo/grass/commits/main/scripts/v.unpack))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
