<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.composite*** - Combines red, green and blue raster maps into a composite. Default output: three true-colour FCELL maps (output.r/g/b). Use -p for a legacy palette-indexed CELL map.

## KEYWORDS

[raster](raster.html), [composite](topic_composite.html), [RGB](keywords.html#RGB)

## SYNOPSIS

<div id="name">

**r.composite**  

</div>

**r.composite --help**  

<div id="synopsis">

**r.composite** \[-**pdbcgk**\] **red**=*name* **green**=*name* **blue**=*name* \[**levels**=*string*\] \[**level_red**=*integer*\] \[**level_green**=*integer*\] \[**level_blue**=*integer*\] **output**=*name* \[**null_value**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-p**  
Palette mode: produce a single palette-indexed CELL map (legacy behaviour)

**-d**  
Floyd-Steinberg dithering (palette mode)

**-b**  
Bayer ordered dithering (palette mode; parallelisable, no streak artefacts)

**-c**  
Use closest-colour rounding (palette mode)

**-g**  
Gamma-correct quantisation: linearise to linear light before quantising (palette mode)

**-k**  
Oklab perceptual quantisation: uniform palette in Oklab colour space (palette mode; implies linear-light processing)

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

**red**=*name* **\[required\]**  
Name of raster map to be used for \<red\>

**green**=*name* **\[required\]**  
Name of raster map to be used for \<green\>

**blue**=*name* **\[required\]**  
Name of raster map to be used for \<blue\>

**levels**=*string*  
Number of levels per component for palette mode (1-256 or "auto")

Default: *64*

**level_red**=*integer*  
Number of levels for \<red\> (palette mode, overrides levels=)

Options: *1-256*

**level_green**=*integer*  
Number of levels for \<green\> (palette mode, overrides levels=)

Options: *1-256*

**level_blue**=*integer*  
Number of levels for \<blue\> (palette mode, overrides levels=)

Options: *1-256*

**output**=*name* **\[required\]**  
Name for output raster map

**null_value**=*integer*  
Fill value (0-255) for NULL pixels; if omitted, NULLs are propagated

Options: *0-255*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#rgb-composite-of-three-satellite-bands" class="toc">RGB composite of three satellite bands</a>
  - <a href="#rgb-composite-with-dithering" class="toc">RGB composite with dithering</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

This program combines three raster maps to form a composite RGB map. For each input map layer, the corresponding component from the map's color table is used (e.g. for the red map, the red component is used, and so on). In general, the maps should use a grey-scale color table.

## <span id="notes">NOTES</span>

The default number of intensity levels for each component is 32, resulting in a total of 32768 possible colors (equivalent to 15 bits per pixel). If significantly more levels than this are used, not only will *r.composite* take longer to run, but displaying the resulting layer with *[d.rast](d.rast.html)* will also be significantly slower.

Floyd-Steinberg dithering is optionally used with the **-d** flag.

## <span id="examples">EXAMPLES</span>

### <span id="rgb-composite-of-three-satellite-bands">RGB composite of three satellite bands</span>

Color composite of a LANDSAT scene (North Carolina sample dataset):

<div class="code">

    g.region raster=lsat7_2002_10
    r.composite blue=lsat7_2002_10 green=lsat7_2002_20 red=lsat7_2002_30 \
                output=lsat7_2002_rgb

</div>

### <span id="rgb-composite-with-dithering">RGB composite with dithering</span>

Creating a composite RGB raster using 32 color levels per layer, with dithering:

<div class="code">

    r.composite -d red=elevation.r green=elevation.g blue=elevation.b \
                output=elev.composite

</div>

## <span id="see-also">SEE ALSO</span>

*[d.rast](d.rast.html), [d.rgb](d.rgb.html), [r.blend](r.blend.html), [r.colors](r.colors.html), [r.rgb](r.rgb.html)*

*[Wikipedia Entry: Floyd-Steinberg dithering](https://en.wikipedia.org/wiki/Floyd-Steinberg_dithering)*

## <span id="author">AUTHOR</span>

Glynn Clements

## SOURCE CODE

Available at: [r.composite source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/r.composite) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/r.composite))

Latest change: Wednesday Apr 01 06:20:55 2026 in commit: 425a76b13dcebcb61f4a52f584b43353a59c709a

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
