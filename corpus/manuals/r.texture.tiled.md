<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.texture.tiled*** - Runs r.texture in parallel over tiles

## KEYWORDS

[raster](raster.html), [texture](topic_texture.html), [tiling](keywords.html#tiling)

## SYNOPSIS

<div id="name">

**r.texture.tiled**  

</div>

**r.texture.tiled --help**  

<div id="synopsis">

**r.texture.tiled** **input**=*name* **output**=*basename* **method**=*string* **size**=*integer* **distance**=*integer* **tile_width**=*integer* **tile_height**=*integer* **processes**=*integer* \[**mapset_prefix**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**output**=*basename* **\[required\]**  
Name for output basename raster map(s)

**method**=*string* **\[required\]**  
Texture method to apply

Options: *asm, contrast, corr, var, idm, sa, sv, se, entr, dv, de, moc1, moc2*

**size**=*integer* **\[required\]**  
The size of moving window (odd and \>= 3)

Default: *3*

**distance**=*integer* **\[required\]**  
The distance between two samples (\>= 1)

The distance must be smaller than the size of the moving window

Default: *1*

**tile_width**=*integer* **\[required\]**  
Width of tiles

Default: *1000*

**tile_height**=*integer* **\[required\]**  
Height of tiles

Default: *1000*

**processes**=*integer* **\[required\]**  
Number of parallel processes

Default: *1*

**mapset_prefix**=*string*  
Mapset prefix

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

*r.texture.tiled* cuts a raster input map into tiles and runs [r.texture](https://grass.osgeo.org/grass-stable/manuals/r.texture.html) over these tiles before patching the result together into a single output raster map.

The overlap between tiles is calculated internally in order to correspond to the window **size** in order to avoid any border effects.

Tiles can be defined with the **tile_width**, **tile_height** and **overlap** parameters. If **processes** is higher than one, these tiles will be processed in parallel.

The **mapset_prefix** parameter allows to make sure that the temporary mapsets created during the tiled processing have unique names. This is useful if the user runs *r.texture.tiled* several times in parallel (e.g. in an HPC environment).

## <span id="notes">NOTES</span>

The parameters for texture calculation are identical to those of [r.texture](https://grass.osgeo.org/grass-stable/manuals/r.texture.html). Currently, this module only allows calculating one texture feature at a time. The **n** flag allowing null cells is automatically set in order to avoid issues at the border of the current computational region / of the input map.

## <span id="example">EXAMPLE</span>

Run r.texture over tiles with size 1000x1000 using 4 parallel processes:

<div class="code">

    g.region rast=ortho_2001_t792_1m
    r.texture.tiled ortho_2001_t792_1m output=ortho_texture method=idm \
       tile_width=1000 tile_height=1000 processes=4

</div>

## <span id="see-also">SEE ALSO</span>

[r.texture](https://grass.osgeo.org/grass-stable/manuals/r.texture.html)

## <span id="author">AUTHOR</span>

Moritz Lennert

## SOURCE CODE

Available at: [r.texture.tiled source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.texture.tiled) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.texture.tiled))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
