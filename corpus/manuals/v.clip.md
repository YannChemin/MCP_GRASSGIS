<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.clip*** - Extracts features of input map which overlay features of clip map.

## KEYWORDS

[vector](vector.html), [clip](topic_clip.html), [area](keywords.html#area)

## SYNOPSIS

<div id="name">

**v.clip**  

</div>

**v.clip --help**  

<div id="synopsis">

**v.clip** \[-**dr**\] **input**=*name* **clip**=*name* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-d**  
Do not dissolve clip map

**-r**  
Clip by region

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
Name of vector map to be clipped

Or data source for direct OGR access

**clip**=*name* **\[required\]**  
Name of clip vector map

Or data source for direct OGR access

**output**=*name* **\[required\]**  
Name for output vector map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#basic-use" class="toc">Basic use</a>
  - <a href="#retain-boundaries-of-clip-map" class="toc">Retain boundaries of clip map</a>
  - <a href="#clip-by-current-computational-region" class="toc">Clip by current computational region</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.clip* module enables extracting those features of input vector map, which overlay features of clip map, as well as their storing in a new vector map.

In default, boundaries of clip map are dissolved before clipping. Alternatively, flag **-d** can be ticked to retain the boundaries of clip map. Flag **-r** facilitates clipping by current computational region.

It is possible to clip vector maps consisting of points, lines, areas or combinations of these. However, the current version does not fully support clipping of mixed geometry containing points. In such a case, the output map will only store clipped lines and/or areas.

## <span id="notes">NOTES</span>

*v.clip* is a front-end to *[v.overlay](v.overlay.html)*, as well as *[v.select](v.select.html)*. Clipping of areas and/or lines can be achieved using *[v.overlay](v.overlay.html)*. Clipping of points can be performed with *[v.select](v.select.html)*.

## <span id="examples">EXAMPLES</span>

### <span id="basic-use">Basic use</span>

Clip railroads by counties Wake and Johnston in North Carolina (North Carolina data set).

<div class="code">

    v.extract input=boundary_county where="NAME='WAKE' OR NAME='JOHNSTON'" output=county_WAKE_JOHNSTON
    v.clip input=railroads clip=county_WAKE_JOHNSTON output=railroads_WAKE_JOHNSTON

</div>

<img src="v_clip_poly.png" width="600" height="255" alt="v.clip example" />  
*Figure: v.clip example - basic use*

### <span id="retain-boundaries-of-clip-map">Retain boundaries of clip map</span>

<div class="code">

    v.clip -d input=railroads clip=county_WAKE_JOHNSTON output=railroads_WAKE_JOHNSTON

</div>

### <span id="clip-by-current-computational-region">Clip by current computational region</span>

Clip hospitals by computational region adjusted to counties Wake and Johnston in North Carolina (North Carolina data set). It is not obligatory to enter name of clip map. In case it is stated, the clip map will be omitted.

<div class="code">

    v.extract input=boundary_county where="NAME='WAKE' OR NAME='JOHNSTON'" output=county_WAKE_JOHNSTON
    v.clip -r input=hospitals output=hospitals_clip

</div>

<img src="v_clip_region.png" width="600" height="259" alt="v.clip example" />  
*Figure: v.clip example - clip by computational region*

## <span id="see-also">SEE ALSO</span>

*[v.overlay](v.overlay.html), [v.select](v.select.html), [v.dissolve](v.dissolve.html), [v.in.region](v.in.region.html)*

## <span id="author">AUTHOR</span>

Zofie Cimburova, [GeoForAll Lab](http://geomatics.fsv.cvut.cz/research/geoforall/), Czech Technical University in Prague, Czech Republic

## SOURCE CODE

Available at: [v.clip source code](https://github.com/OSGeo/grass/tree/main/scripts/v.clip) ([history](https://github.com/OSGeo/grass/commits/main/scripts/v.clip))

Latest change: Thursday Sep 03 22:11:51 2026 in commit: 985dd2421bb43d3805b709cd98cc06ee2ebae31a

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
