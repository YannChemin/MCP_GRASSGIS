<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

## NAME

***i.ann.maskrcnn*** - Mask R-CNN toolset

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#dependencies" class="toc">DEPENDENCIES</a>
- <a href="#modules" class="toc">MODULES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

Mask R-CNN tools allow the user to train his own model and use it for a detection of objects, or to use a model provided by someone else. It can be seen as a supervised classification using convolutional neural networks.

The training is done using module *i.ann.maskrcnn.train*. The user feeds the module with training data consisting of images and masks for each instance of intended classes, and gets a model. For difficult tasks and when not using a pretrained model, the training may take even weeks; in case of a good pretrained model and powerful PC with GPU support, the training could get good results after 1 day and even less.

When the user has a model, it can be used for the detection. *i.ann.maskrcnn.detect* detects classes learned during the training and extracts from given images vectors corresponding to detected objects. Objects can be extracted either as areas or points.

## <span id="dependencies">DEPENDENCIES</span>

*i.ann.maskrcnn.\** modules contain a lot of external Python dependencies. To run modules, it is necessary to have them installed. Modules use Python3, so please install Python3 versions.

- NumPy
- Pillow
- SciPy
- Cython
- scikit-image
- OSGeo
- TensorFlow \< 2.0
- Keras
- h5py

After dependencies are fulfilled, modules can be installed in GRASS GIS \>= 7.8 using the *g.extension* module:

<div class="code">

    g.extension extension=maskrcnn

</div>

## <span id="modules">MODULES</span>

*[i.ann.maskrcnn.train](i.ann.maskrcnn.train.html), [i.ann.maskrcnn.detect](i.ann.maskrcnn.detect.html)*

## <span id="author">AUTHOR</span>

Ondrej Pesek

## SOURCE CODE

Available at: [i.ann.maskrcnn source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.ann.maskrcnn) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.ann.maskrcnn))

Latest change: Thursday Mar 05 14:47:35 2026 in commit: 4c42dd04e997b9d499eadc436b12d18c1083a461

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
