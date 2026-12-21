<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.signature.list*** - Lists signature file of a group/subgroup.

## KEYWORDS

[imagery](imagery.html), [map management](topic_map_management.html), [list](keywords.html#list), [signature](keywords.html#signature), [group](keywords.html#group), [search](keywords.html#search)

## SYNOPSIS

<div id="name">

**i.signature.list**  

</div>

**i.signature.list --help**  

<div id="synopsis">

**i.signature.list** \[-**g**\] \[**group**=*name*\] \[**subgroup**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-g**  
Return in shell script style, it require group and subgroup options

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

**group**=*name*  
Group used to print signature file

**subgroup**=*name*  
Subroup used to print signature file

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.signature.list* lists the name(s) of signature file(s) of a group and subgroup. If the **group** and **subgroup** options are not set the module will iterate over all available groups and subgroups.

## <span id="example">EXAMPLE</span>

<div class="code">

    i.signature.list group=name subgroup=subname

</div>

## AUTHOR

Luca Delucchi

## SOURCE CODE

Available at: [i.signature.list source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.signature.list) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.signature.list))

Latest change: Thursday Mar 05 14:47:35 2026 in commit: 4c42dd04e997b9d499eadc436b12d18c1083a461

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
