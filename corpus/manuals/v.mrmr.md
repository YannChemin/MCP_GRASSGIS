<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.mrmr*** - Perform Minimum Redundancy Maximum Relevance Feature Selection on a GRASS Attribute Table

## KEYWORDS

## SYNOPSIS

<div id="name">

**v.mrmr**  

</div>

**v.mrmr --help**  

<div id="synopsis">

**v.mrmr** **table**=*name* **layer**=*string* \[**threshold**=*float*\] **nfeatures**=*integer* **nsamples**=*integer* **maxvar**=*integer* **method**=*string* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**table**=*name* **\[required\]**  
Name of input vector map

Vector features

**layer**=*string* **\[required\]**  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**threshold**=*float*  
Discretization threshold

Default: *1.0*

**nfeatures**=*integer* **\[required\]**  
Number of features (attributes)

Default: *50*

**nsamples**=*integer* **\[required\]**  
Maximum number of samples

Default: *1000*

**maxvar**=*integer* **\[required\]**  
Maximum number of variables/attributes

Default: *10000*

**method**=*string* **\[required\]**  
Feature selection method

Options: *MID, MIQ*

Default: *MID*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

***v.mrmr*** is a simple GUI for exporting data to the Minimum Redundancy Maximum Relevance (mRMR) feature selection command line tool (Peng et al., 2005). mRMR is designed to select features that have the maximal statistical "dependency" on the classification variable, while simultaneously minimizing the redundancy among the selected features.

## <span id="notes">NOTES</span>

The command line tool needs to be installed separately in a location that is recognized by the system or in the PATH. The command line tool can be installed on windows (binaries available), linux and OS X (needs compilation). Installation instructions are provided on [Peng's Website](https://home.penglab.com/proj/mRMR).

The module requires data within a vector attribute table to be arranged in a specific order. The classification variable (i.e., class labels) need to be in the first column, except for the cat attribute which is not exported. The class label also needs to be in numerical form, i.e., 1, 2, 3.... rather than 'forest' or 'urban'. Also, the attribute table should not contain any missing values because this causes an erroneous mRMR result.

The algorithm outputs a tab-separated list of attributes, ranked by the most important feature first. The *method* parameter allows a choice between the Maximum Information Difference (MID) and Mutual Information Quotient (MIQ) feature evaluation criteria, which respectively represent the relevancy and redundancy of the features. The algorithm also shows the ranking of the features based on the conventional maximum relevance method. Additional user options include *nfeatures* which specifies the number of features that you want to select; *nsamples* limits the maximum number of samples to base the feature selection, and *maxvar* limits the maximum number of attributes, both of which can therefore reduce the computation for very large datasets. *threshold* is the discretization threshold to apply to the continuous variable data, i.e., mean +/- threshold \* standard deviation. *layer* is the attribute layer to be used in the feature selection process.

## <span id="example">EXAMPLE</span>

<div class="code">

    v.mrmr.py vector=vector_layer layer=1 thres=1.0 nfeatures=50 \
          nsamples=10000 maxvar=10000 method=MID

</div>

## <span id="references">REFERENCES</span>

Peng, H.; Fulmi Long; Ding, C., "Feature selection based on mutual information criteria of max-dependency, max-relevance, and min-redundancy," in Pattern Analysis and Machine Intelligence, IEEE Transactions on , vol.27, no.8, pp.1226-1238, Aug. 2005

## <span id="author">AUTHOR</span>

Steven Pawley

## SOURCE CODE

Available at: [v.mrmr source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.mrmr) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.mrmr))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
