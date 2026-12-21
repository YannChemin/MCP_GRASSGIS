<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.gensigset*** - Generates statistics for i.smap from raster map.

## KEYWORDS

[imagery](imagery.html), [classification](topic_classification.html), [supervised classification](keywords.html#supervised%20classification), [SMAP](keywords.html#SMAP), [signatures](keywords.html#signatures)

## SYNOPSIS

<div id="name">

**i.gensigset**  

</div>

**i.gensigset --help**  

<div id="synopsis">

**i.gensigset** **trainingmap**=*name* **group**=*name* **subgroup**=*name* **signaturefile**=*name* \[**maxsig**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**trainingmap**=*name* **\[required\]**  
Ground truth training map

**group**=*name* **\[required\]**  
Name of input imagery group

**subgroup**=*name* **\[required\]**  
Name of input imagery subgroup

**signaturefile**=*name* **\[required\]**  
Name for output file containing result signatures

**maxsig**=*integer*  
Maximum number of sub-signatures in any class

Default: *5*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#options" class="toc">OPTIONS</a>
  - <a href="#parameters" class="toc">Parameters</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#warnings" class="toc">WARNINGS</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.gensigset* is a non-interactive method for generating input into *[i.smap](i.smap.html).* It is used as the first pass in the a two-pass classification process. It reads a raster map layer, called the training map, which has some of the pixels or regions already classified. *i.gensigset* will then extract spectral signatures from an image based on the classification of the pixels in the training map and make these signatures available to *[i.smap](i.smap.html).*

The user would then execute the GRASS program *[i.smap](i.smap.html)* to create the final classified map.

This module generates signature files of type "sigset". Use module [i.signatures](i.signatures.html) to manage generated signature files.

For all raster maps used to generate signature file it is recommended to have semantic label set. Use *[r.support](r.support.html)* to set semantic labels of each member of the imagery group. Signatures generated for one scene are suitable for classification of other scenes as long as they consist of same raster bands (semantic labels match). If semantic labels are not set, it will be possible to use obtained signature file to classify only the same imagery group used for generating signatures.

An usage example can be found in [i.smap](i.smap.html) documentation.

## <span id="options">OPTIONS</span>

### <span id="parameters">Parameters</span>

**trainingmap=***name*  
ground truth training map

This raster layer, supplied as input by the user, has some of its pixels already classified, and the rest (probably most) of the pixels unclassified. Classified means that the pixel has a non-zero value and unclassified means that the pixel has a zero value.

This map must be prepared by the user in advance by using a combination of *[wxGUI vector digitizer](wxGUI.vdigit.html)* and *[v.to.rast](v.to.rast.html)*, or some other import/development process (e.g., *[v.transects](https://grass.osgeo.org/grass-stable/manuals/addons/v.transects.html))* to define the areas representative of the classes in the image.

At present, there is no fully-interactive tool specifically designed for producing this layer.

**group=***name*  
imagery group

This is the name of the group that contains the band files which comprise the image to be analyzed. The *[i.group](i.group.html)* command is used to construct groups of raster layers which comprise an image.

**subgroup=***name*  
subgroup containing image files

This names the subgroup within the group that selects a subset of the bands to be analyzed. The *[i.group](i.group.html)* command is also used to prepare this subgroup. The subgroup mechanism allows the user to select a subset of all the band files that form an image.

**signaturefile=***name*  
resultant signature file

This is the resultant signature file (containing the means and covariance matrices) for each class in the training map that is associated with the band files in the subgroup selected.

**maxsig=***value*  
maximum number of sub-signatures in any class  
default: 5

The spectral signatures which are produced by this program are "mixed" signatures (see [NOTES](#notes)). Each signature contains one or more subsignatures (representing subclasses). The algorithm in this program starts with a maximum number of subclasses and reduces this number to a minimal number of subclasses which are spectrally distinct. The user has the option to set this starting value with this option.

## NOTES

The algorithm in *i.gensigset* determines the parameters of a spectral class model known as a Gaussian mixture distribution. The parameters are estimated using multispectral image data and a training map which labels the class of a subset of the image pixels. The mixture class parameters are stored as a class signature which can be used for subsequent segmentation (i.e., classification) of the multispectral image.

The Gaussian mixture class is a useful model because it can be used to describe the behavior of an information class which contains pixels with a variety of distinct spectral characteristics. For example, forest, grasslands or urban areas are examples of information classes that a user may wish to separate in an image. However, each of these information classes may contain subclasses each with its own distinctive spectral characteristic. For example, a forest may contain a variety of different tree species each with its own spectral behavior.

The objective of mixture classes is to improve segmentation performance by modeling each information class as a probabilistic mixture with a variety of subclasses. The mixture class model also removes the need to perform an initial unsupervised segmentation for the purposes of identifying these subclasses. However, if misclassified samples are used in the training process, these erroneous samples may be grouped as a separate undesired subclass. Therefore, care should be taken to provided accurate training data.

This clustering algorithm estimates both the number of distinct subclasses in each class, and the spectral mean and covariance for each subclass. The number of subclasses is estimated using Rissanen's minimum description length (MDL) criteria \[[1](#rissanen83)\]. This criteria attempts to determine the number of subclasses which "best" describe the data. The approximate maximum likelihood estimates of the mean and covariance of the subclasses are computed using the expectation maximization (EM) algorithm \[[2](#dempster77),[3](#redner84)\].

## <span id="warnings">WARNINGS</span>

If warnings like this occur, reducing the remaining classes to 0:

<div class="code">

    ...
    WARNING: Removed a singular subsignature number 1 (4 remain)
    WARNING: Removed a singular subsignature number 1 (3 remain)
    WARNING: Removed a singular subsignature number 1 (2 remain)
    WARNING: Removed a singular subsignature number 1 (1 remain)
    WARNING: Unreliable clustering. Try a smaller initial number of clusters
    WARNING: Removed a singular subsignature number 1 (-1 remain)
    WARNING: Unreliable clustering. Try a smaller initial number of clusters
    Number of subclasses is 0

</div>

then the user should check for:

- the range of the input data should be between 0 and 100 or 255 but not between 0.0 and 1.0 (*r.info* and *r.univar* show the range)
- the training areas need to contain a sufficient amount of pixels

## <span id="references">REFERENCES</span>

- <span id="rissanen83">J. Rissanen,</span> "A Universal Prior for Integers and Estimation by Minimum Description Length," *Annals of Statistics,* vol. 11, no. 2, pp. 417-431, 1983.
- <span id="dempster77">A. Dempster, N. Laird and D. Rubin,</span> "Maximum Likelihood from Incomplete Data via the EM Algorithm," *J. Roy. Statist. Soc. B,* vol. 39, no. 1, pp. 1-38, 1977.
- <span id="redner84">E. Redner and H. Walker,</span> "Mixture Densities, Maximum Likelihood and the EM Algorithm," *SIAM Review,* vol. 26, no. 2, April 1984.

## <span id="see-also">SEE ALSO</span>

*[r.support](r.support), [i.group](i.group.html), [i.smap](i.smap.html), [r.info](r.info.html), [r.univar](r.univar.html), [wxGUI vector digitizer](wxGUI.vdigit.html)*

## <span id="authors">AUTHORS</span>

Charles Bouman, School of Electrical Engineering, Purdue University  
Michael Shapiro, U.S.Army Construction Engineering Research Laboratory  
Semantic label support: Maris Nartiss, University of Latvia

## SOURCE CODE

Available at: [i.gensigset source code](https://github.com/OSGeo/grass/tree/main/imagery/i.gensigset) ([history](https://github.com/OSGeo/grass/commits/main/imagery/i.gensigset))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
