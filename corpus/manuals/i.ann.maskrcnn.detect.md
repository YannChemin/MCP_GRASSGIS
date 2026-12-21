<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.ann.maskrcnn.detect*** - Detect features in images using a Mask R-CNN model

## KEYWORDS

[ann](ann.html), [vector](topic_vector.html), [raster](keywords.html#raster)

## SYNOPSIS

<div id="name">

**i.ann.maskrcnn.detect**  

</div>

**i.ann.maskrcnn.detect --help**  

<div id="synopsis">

**i.ann.maskrcnn.detect** \[-**e**\] \[**band1**=*string*\] \[**band2**=*string*\] \[**band3**=*string*\] \[**images_directory**=*name*\] \[**images_format**=*string*\] **model**=*string* **classes**=*string*\[,*string*,...\] \[**output_type**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-e**  
External georeferencing in the images folder (when using images_directory)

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

**band1**=*string*  
Name of raster maps to use for detection as the first band (divided by ",")

**band2**=*string*  
Name of raster maps to use for detection as the second band (divided by ",")

**band3**=*string*  
Name of raster maps to use for detection as the third band (divided by ",")

**images_directory**=*name*  
Path to a directory with external images to detect

Name of input directory

**images_format**=*string*  
Format suffix of images

.jpg, .tiff, .png, etc.

**model**=*string* **\[required\]**  
Path to the .h5 file containing the model

**classes**=*string\[,*string*,...\]* **\[required\]**  
Names of classes separated with ","

**output_type**=*string*  
Type of output

Options: *area, point*

Default: *area*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#detect-buildings-and-lakes-and-import-them-as-areas" class="toc">Detect buildings and lakes and import them as areas</a>
  - <a href="#detect-cottages-and-plattenbaus-and-import-them-as-points" class="toc">Detect cottages and plattenbaus and import them as points</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.ann.maskrcnn.detect* allows the user to use a Mask R-CNN model to detect features in GRASS GIS raster maps or georeferenced files and extract them either as areas or points. The module creates a separate map for each class.

## <span id="notes">NOTES</span>

The detection may be used for raster maps imported in GRASS GIS or for external files (or using both). To use raster maps in GRASS GIS, you need to pass them in three bands following the order used during the training, e.g. if the training has been made on RGB images, use *band1=\*.red*, *band1=\*.green* and *band3=\*.blue*. To pass multiple images, put more maps into *band\** parameters, divided by ",".

The detection may be used also for multiple external files. However, all files for the detection must be in one directory specified in the *images_directory* parameter. Even when using only one image, the module finds it through this parameter.

When detecting, you can use new names of classes. Classes in the model are not referenced by their name, but by their order. It means that if the model was trained with classes *corn,rice* and you use *i.ann.maskrcnn.detect* with classes *zea,oryza*, zea areas will present areas detected as corn and oryza areas will present areas detected as rice.

If the external file is georeferenced externally (by a worldfile or an *.aux.xml* file), please use *-e* flag.

## <span id="examples">EXAMPLES</span>

### <span id="detect-buildings-and-lakes-and-import-them-as-areas">Detect buildings and lakes and import them as areas</span>

One map imported in GRASS GIS:

<div class="code">

    i.ann.maskrcnn.detect band1=map1.red band2=map1.green band3=map1.blue classes=buildings,lakes model=/home/user/Documents/logs/mask_rcnn_buildings_lakes_0100.h5

</div>

Two maps (map1, map2) imported in GRASS GIS:

<div class="code">

    i.ann.maskrcnn.detect band1=map1.red,map2.red band2=map1.green,map2.green band3=map1.blue,map2.blue classes=buildings,lakes model=/home/user/Documents/logs/mask_rcnn_buildings_lakes_0100.h5

</div>

External files, the georeferencing is internal (GeoTIFF):

<div class="code">

    i.ann.maskrcnn.detect images_directory=/home/user/Documents/georeferenced_images classes=buildings,lakes model=/home/user/Documents/logs/mask_rcnn_buildings_lakes_0100.h5 images_format=tif

</div>

External files, the georeferencing is external:

<div class="code">

    i.ann.maskrcnn.detect images_directory=/home/user/Documents/georeferenced_images classes=buildings,lakes model=/home/user/Documents/logs/mask_rcnn_buildings_lakes_0100.h5 images_format=png -e

</div>

### <span id="detect-cottages-and-plattenbaus-and-import-them-as-points">Detect cottages and plattenbaus and import them as points</span>

<div class="code">

    i.ann.maskrcnn.detect band1=map1.red band2=map1.green band3=map1.blue classes=buildings,lakes model=/home/user/Documents/logs/mask_rcnn_buildings_lakes_0100.h5 output_type=point

</div>

## <span id="see-also">SEE ALSO</span>

*[Mask R-CNN in GRASS GIS](i.ann.maskrcnn.html), [i.ann.maskrcnn.train](i.ann.maskrcnn.train.html)*

## <span id="author">AUTHOR</span>

Ondrej Pesek

## SOURCE CODE

Available at: [i.ann.maskrcnn.detect source code](https://github.com/OSGeo/grass-addons/tree/imagery/i.ann.maskrcnn/i.ann.maskrcnn.detect) ([history](https://github.com/OSGeo/grass-addons/commits/imagery/i.ann.maskrcnn/i.ann.maskrcnn.detect))

Latest change: Thursday Mar 05 14:47:35 2026 in commit: 4c42dd04e997b9d499eadc436b12d18c1083a461

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
