<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.ortho.corr*** - Corrects orthophoto taking part of the adjacent orthophotos using a camera angle map.

## KEYWORDS

[imagery](imagery.html), [orthorectification](topic_orthorectification.html)

## SYNOPSIS

<div id="name">

**i.ortho.corr**  

</div>

**i.ortho.corr --help**  

<div id="synopsis">

**i.ortho.corr** **input**=*name* \[**osuffix**=*ortho*\] \[**csuffix**=*ortho*\] **tiles**=*name* \[**field**=*name*\] \[**exclude**=*name*\] \[**output**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

### Parameters:

**input**=*name* **\[required\]**  
Name of input raster map

**osuffix**=*ortho*  
Suffix of ortophoto map, default is .ortho, use None for no suffix

**csuffix**=*ortho*  
Suffix of camera angle map, default is .camera_angle, use None for no suffix

**tiles**=*name* **\[required\]**  
Name of input vector tiles map create by a list of orthophoto

**field**=*name*  
Name of location's field in the input vector tiles map

**exclude**=*name*  
Pattern to use if you want exclude some tiles

**output**=*name*  
Name of output raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.ortho.corr* allows to correct orthophotos using the camera angle map create by *i.ortho.photo*.

It creates a new image by searching further images adjacent to the input image. The output contains part of near images where the camera angle value is optimal.

## <span id="notes">NOTES</span>

It requires a tile index to be created containing all the images to be processed (e.g., GDAL's *gdaltindex* can create that):

<div class="code">

    gdaltindex tile.shp $GRASSDATA/$LOCATION/$MAPSET/cellhd/*imagery.ortho

</div>

The *field* option is used for the field's name which contains the path to the file, the default is *location* that it is used by *gdaltindex*. The *exclude* option serves to remove some tiles, for example when having tiles from a different flight, they can be excluded by passing a string or a regular expression.

## <span id="examples">EXAMPLES</span>

Create tile index:

<div class="code">

    gdaltindex tile.shp $GRASSDATA/$LOCATION/$MAPSET/cellhd/*imagery.ortho

</div>

Import tile index inside the mapset

<div class="code">

    v.in.ogr dns=tile.shp out=tile_images

</div>

Start *i.ortho.corr* with the default parameters, the output map's name will be `image.ortho_corr`. You can use default parameters if you didn't change the output prefix in i.ortho.photo:

<div class="code">

    i.ortho.corr input=image.ortho tiles=tile_images

</div>

Start *i.ortho.corr* with different parameters

<div class="code">

    i.ortho.corr input=image.photo tiles=tile_images osuffix=.photo csuffix=.camera

</div>

## <span id="see-also">SEE ALSO</span>

*[i.ortho.photo](https://grass.osgeo.org/grass-stable/manuals/i.ortho.photo.html), [i.ortho.rectify](i.ortho.rectify.html)*

## <span id="author">AUTHOR</span>

Luca Delucchi, Fondazione E. Mach (Italy)

## SOURCE CODE

Available at: [i.ortho.corr source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.ortho.corr) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.ortho.corr))

Latest change: Wednesday Jun 17 14:05:16 2026 in commit: 2b69c1e5403d2a3377c287af027fcbad020a088c

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
