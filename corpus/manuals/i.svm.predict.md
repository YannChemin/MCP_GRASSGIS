<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.svm.predict*** - Predict with a SVM  
Predict with a Support Vector Machine

## KEYWORDS

[imagery](imagery.html), [svm](topic_svm.html), [classification](keywords.html#classification), [prediction](keywords.html#prediction), [regression](keywords.html#regression)

## SYNOPSIS

<div id="name">

**i.svm.predict**  

</div>

**i.svm.predict --help**  

<div id="synopsis">

**i.svm.predict** **group**=*name* \[**subgroup**=*name*\] **signaturefile**=*name* **output**=*name* \[**cache**=*cache size*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**group**=*name* **\[required\]**  
Maps with feature values (attributes)

**subgroup**=*name*  
Name of input imagery subgroup

**signaturefile**=*name* **\[required\]**  
Name of input file containing signatures

**output**=*name* **\[required\]**  
Output map with predicted class or calculated value

**cache**=*cache size*  
LIBSVM kernel cache size in MB

Options: *1-*

Default: *512*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#performance" class="toc">PERFORMANCE</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.svm.predict* predicts values with a Support Vector Machine (SVM) and stores them in a raster file. Predictions are based on a signature file generated with [i.svm.train](i.svm.train.html).

Internally the module performs input value rescaling of each of imagery group rasters by minimum and maximum range determined during training.

## <span id="notes">NOTES</span>

*i.svm.train* internally is using the LIBSVM. For introduction into value prediction or estimation with LIBSVM, see [a Practical Guide to Support Vector Classification](https://www.csie.ntu.edu.tw/~cjlin/papers/guide/guide.pdf) by Chih-Wei Hsu, Chih-Chung Chang, and Chih-Jen Lin.

It is strongly suggested to have semantic labels set for each raster map in the training data (feature value) and in value prediction imagery groups. Use [r.support](r.support.html) to set semantic labels.

## <span id="performance">PERFORMANCE</span>

Value prediction is done cell by cell and thus memory consumption should be constant.

The *cache* parameter determines the maximum memory allocated for kernel caching to enhance computational speed. It's important to note that the actual module's memory consumption may vary from this setting, as it solely impacts LIBSVM's internal caching. The cache is utilized on an as-needed basis, so it's unlikely to reach the specified value.

## <span id="example">EXAMPLE</span>

This is the second part of classification process. See [i.svm.train](i.svm.train.html) for the first part.

Predict land use classes form a LANDSAT scene from October of 2002 with a SVM trained on a 1996 land use map *landuse96_28m*.

<div class="code">

    i.svm.predict group=lsat7_2002 subgroup=res_30m \
        signaturefile=landuse96_rnd_points output=pred_landuse_2002

</div>

## <span id="see-also">SEE ALSO</span>

*Train SVM: [i.svm.train](i.svm.train.html)  
Set semantic labels: [r.support](r.support.html)  
Other classification modules: [i.maxlik](i.maxlik.html), [i.smap](i.smap.html)*  
LIBSVM home page: [LIBSVM - A Library for Support Vector Machines](https://www.csie.ntu.edu.tw/~cjlin/libsvm/)

## <span id="references">REFERENCES</span>

Please cite both - LIBSVM and i.svm.

- For i.svm.\* modules:  
  Nartiss, M., & Melniks, R. (2023). Improving pixel-based classification of GRASS GIS with support vector machine. Transactions in GIS, 00, 1–16. https://doi.org/10.1111/tgis.13102
- For LIBSVM:  
  Chang, C.-C., & Lin, C.-J. (2011). LIBSVM : a library for support vector machines. ACM Transactions on Intelligent Systems and Technology, 2:27:1--27:27.

## <span id="author">AUTHOR</span>

Maris Nartiss, University of Latvia.

## SOURCE CODE

Available at: [i.svm.predict source code](https://github.com/OSGeo/grass/tree/main/imagery/i.svm.predict) ([history](https://github.com/OSGeo/grass/commits/main/imagery/i.svm.predict))

Latest change: Wednesday Oct 07 06:15:19 2026 in commit: 6a6c6ac1636b2839ed828b7b6ad9ac8b4369e3d6

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
