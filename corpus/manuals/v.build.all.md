<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.build.all*** - Rebuilds topology on all vector maps in the current mapset.

## KEYWORDS

[vector](vector.html), [topology](topic_topology.html)

## SYNOPSIS

<div id="name">

**v.build.all**  

</div>

**v.build.all --help**  

<div id="synopsis">

**v.build.all** \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#example" class="toc">Example</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.build.all* runs *[v.build](v.build.html)* for all vectors in the current mapset.

### <span id="example">Example</span>

<div class="code">

    # rebuild topology for all vector maps in the current mapset
    v.build.all

</div>

## <span id="author">AUTHOR</span>

Radim Blazek

## SOURCE CODE

Available at: [v.build.all source code](https://github.com/OSGeo/grass/tree/main/scripts/v.build.all) ([history](https://github.com/OSGeo/grass/commits/main/scripts/v.build.all))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
