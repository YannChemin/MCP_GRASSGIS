<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.build*** - Creates topology for vector map.  
Optionally also checks for topological errors.

## KEYWORDS

[vector](vector.html), [topology](topic_topology.html), [geometry](keywords.html#geometry)

## SYNOPSIS

<div id="name">

**v.build**  

</div>

**v.build --help**  

<div id="synopsis">

**v.build** \[-**e**\] **map**=*name* \[**error**=*name*\] **option**=*string*\[,*string*,...\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-e**  
Extensive checks for topological errors

Perform in-depth checks for topological errors when building topology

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

**map**=*name* **\[required\]**  
Name of vector map

**error**=*name*  
Name for output vector map where erroneous vector features are written to

**option**=*string\[,*string*,...\]* **\[required\]**  
Build topology or dump topology or indices to standard output

Options: *build, dump, sdump, cdump, fdump*

Default: *build*

**build**: build topology

**dump**: write topology to stdout

**sdump**: write spatial index to stdout

**cdump**: write category index to stdout

**fdump**: write feature index to stdout (OGR simple-feature-based formats only)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#build-topology" class="toc">Build topology</a>
  - <a href="#dump-topology-or-indices" class="toc">Dump topology or indices</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.build* builds support files for GRASS vector maps. These support files supply topology and category information including spatial index that are needed by other GRASS modules.

GRASS is generating these support files automatically, only in rare cases the user has to (re)build them.

Refer to [vector data processing in GRASS](vectorintro.html) for more information on GRASS vector data model.

## <span id="notes">NOTES</span>

*v.build* creates support files only for vector maps located in the user's current mapset. It's not possible to rebuild support files (**option=build**) for vector maps from other mapsets.

In case of errors, the user can optionally generate an **error** vector map containing the erroneous vectors for later inspection.

If **error** vector map is specified, *v.build* checks:

- isolated boundaries (which are not forming any areas),
- centroids outside of area,
- duplicated centroids.

Extensive checks for topological errors (flag **-e**) also includes:

- lines or boundaries of zero length,
- intersecting boundaries, i.e. overlapping areas,
- areas without centroids that are not isles.

## <span id="examples">EXAMPLES</span>

### <span id="build-topology">Build topology</span>

Note that **option=build** also recreates spatial and category indices, not only topology. For linked OGR layers (see *[v.external](v.external.html)*) also feature index is created.

<div class="code">

    v.build map=urbanarea option=build

</div>

Note that the vector map *urbanarea* must be located in the current mapset.

### <span id="dump-topology-or-indices">Dump topology or indices</span>

Dump options print topology, spatial, category or feature index to standard output. Such information can also be printed for vector maps from other mapsets. A description of the vector topology is available in the [GRASS 8 Programmer's Manual](https://grass.osgeo.org/programming8/vlibTopology.html), section "Vector library topology management".

<div class="code">

    v.build map=urbanarea option=dump

</div>

## <span id="see-also">SEE ALSO</span>

*[v.build.all](v.build.all.html), [v.build.polylines](v.build.polylines.html), [v.edit](v.edit.html), [v.split](v.split.html), [v.support](v.support.html)*

See also *[wxGUI vector digitizer](wxGUI.vdigit.html)*.

## <span id="authors">AUTHORS</span>

Dave Gerdes, U.S.Army Construction Engineering Research Laboratory,  
Michael Higgins, U.S.Army Construction Engineering Research Laboratory,  
Radim Blazek, ITC-irst, Trento, Italy

## SOURCE CODE

Available at: [v.build source code](https://github.com/OSGeo/grass/tree/main/vector/v.build) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.build))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
