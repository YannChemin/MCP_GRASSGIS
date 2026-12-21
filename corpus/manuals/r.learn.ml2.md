<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

## NAME

***r.learn.ml2*** - Supervised classification and regression with scikit-learn

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.learn.ml2* represents a front-end to the scikit learn python package. The module enables scikit-learn classification and regression models to be applied to GRASS GIS rasters that are stored as part of an imagery group *group* or specified as individual maps in the optional *raster* parameter.

The training component of the machine learning workflow is performed using the *[r.learn.train](r.learn.train.html)* module. This module uses training data consisting of labelled pixels in a GRASS GIS raster map, or a GRASS GIS vector containing points, and develops a machine learning model on the rasters within a GRASS imagery group. This model needs to be saved to a file and can be automatically compressed if the .gz file extension is used.

After a model is training, the *[r.learn.predict](r.learn.predict.html)* module needs to be called, which will retrieve the saved and pre-fitted model and apply it to a GRASS GIS imagery group.

## <span id="notes">NOTES</span>

*r.learn.ml2* uses the "scikit-learn" machine learning python package (version ≥ 0.20) along with the "pandas" package. These packages need to be installed within your GRASS GIS Python environment. For Linux users, these packages should be available through the linux package manager. For MS-Windows users using a 64 bit GRASS, the easiest way of installing the packages is by using the precompiled binaries from [Christoph Gohlke](http://www.lfd.uci.edu/~gohlke/pythonlibs/) and by using the [OSGeo4W](https://grass.osgeo.org/download/software/ms-windows/) installation method of GRASS, where the python setuptools can also be installed. You can then use 'easy_install pip' to install the pip package manager. Then, you can download the NumPy+MKL and scikit-learn .whl files.

## <span id="example">EXAMPLE</span>

Here we are going to use the GRASS GIS sample North Carolina data set as a basis to perform a landsat classification. We are going to classify a Landsat 7 scene from 2000, using training information from an older (1996) land cover dataset.

Landsat 7 (2000) bands 7,4,2 color composite example:

![Landsat 7 (2000) bands 7,4,2 color composite example](lsat7_2000_b742.png)

Note that this example must be run in the "landsat" mapset of the North Carolina sample data set location.

First, we are going to generate some training pixels from an older (1996) land cover classification:

<div class="code">

    g.region raster=landclass96 -p
    r.random -s input=landclass96 npoints=1000 raster=training_pixels

</div>

Then we can use these training pixels to perform a classification on the more recently obtained landsat 7 image:

<div class="code">

    # train a random forest classification model using r.learn.train
    r.learn.train group=lsat7_2000 training_map=training_pixels \
        model_name=RandomForestClassifier n_estimators=500 save_model=rf_model.gz

    # perform prediction using r.learn.predict
    r.learn.predict group=lsat7_2000 load_model=rf_model.gz output=rf_classification

    # check raster categories - they are automatically applied to the classification output
    r.category rf_classification

    # copy color scheme from landclass training map to result
    r.colors rf_classification raster=training_pixels

</div>

Random forest classification result:

![Random forest classification result](rfclassification.png)

## <span id="see-also">SEE ALSO</span>

[r.learn.train](r.learn.train.html), [r.learn.predict](r.learn.predict.html)

## <span id="references">REFERENCES</span>

Scikit-learn: Machine Learning in Python, Pedregosa et al., JMLR 12, pp. 2825-2830, 2011.

## <span id="author">AUTHOR</span>

Steven Pawley

## SOURCE CODE

Available at: [r.learn.ml2 source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.learn.ml2) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.learn.ml2))

Latest change: Sunday Oct 18 17:13:20 2026 in commit: bc73b2f5da68d946e163a92e2e7f2dc592983a93

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
