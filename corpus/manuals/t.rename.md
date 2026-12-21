<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.rename*** - Renames a space time dataset

## KEYWORDS

[temporal](temporal.html), [map management](topic_map_management.html), [rename](keywords.html#rename), [time](keywords.html#time)

## SYNOPSIS

<div id="name">

**t.rename**  

</div>

**t.rename --help**  

<div id="synopsis">

**t.rename** **input**=*name* **output**=*name* \[**type**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of the input space time dataset

**output**=*name* **\[required\]**  
Name of the output space time dataset

**type**=*name*  
Type of the input space time dataset

Options: *strds, stvds, str3ds*

Default: *strds*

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

The *t.rename* module renames space time datasets of different types (STRDS, STVDS, STR3DS) and updates the space time dataset register entries of the registered maps.

## <span id="notes">NOTES</span>

Renaming of space time datasets works only for SQLite based temporal databases.

## <span id="example">EXAMPLE</span>

A new vector space time dataset will be created, renamed and in the end removed

<div class="code">

    # Create new and empty STVDS
    t.create type=stvds output=toberenamed semantictype=mean \
      title="Example to rename" \
      description="This is an example just to show how rename"

    t.rename input=toberenamed output=newname type=stvds

    t.remove input=newname type=stvds

</div>

## <span id="see-also">SEE ALSO</span>

*[t.create](t.create.html), [t.support](t.support.html), [t.register](t.register.html)*

## <span id="author">AUTHOR</span>

Sören Gebbert, Thünen Institute of Climate-Smart Agriculture

## SOURCE CODE

Available at: [t.rename source code](https://github.com/OSGeo/grass/tree/main/temporal/t.rename) ([history](https://github.com/OSGeo/grass/commits/main/temporal/t.rename))

Latest change: Thursday Sep 03 22:11:51 2026 in commit: 985dd2421bb43d3805b709cd98cc06ee2ebae31a

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
