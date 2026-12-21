<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.pack*** - Exports a vector map as GRASS specific archive file

## KEYWORDS

[vector](vector.html), [export](topic_export.html), [copying](keywords.html#copying)

## SYNOPSIS

<div id="name">

**v.pack**  

</div>

**v.pack --help**  

<div id="synopsis">

**v.pack** \[-**c**\] **input**=*name* \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Switch the compression off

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
Name of vector map to pack up

**output**=*name*  
Name for output file (default is \<input\>.pack)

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

*v.pack* collects (packs) vector map elements and support files in GRASS Database and creates an compressed file using *gzip* algorithm. This file can be used to copy the vector map to another machine. The packed file can be afterwards unpacked by *[v.unpack](v.unpack.html)*.

## <span id="notes">NOTES</span>

Name of the pack file is determined by default from **input** parameter. Optionally the name can be given by **output** parameter.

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

*[v.unpack](v.unpack.html), [v.in.ogr](v.in.ogr.html), [g.copy](g.copy.html), [v.proj](v.proj.html), [r.unpack](r.unpack.html)*

## <span id="author">AUTHOR</span>

Luca Delucchi, Fondazione E. Mach (Italy), based on the *r.pack* code

## SOURCE CODE

Available at: [v.pack source code](https://github.com/OSGeo/grass/tree/main/scripts/v.pack) ([history](https://github.com/OSGeo/grass/commits/main/scripts/v.pack))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
