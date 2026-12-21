<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.cca*** - Canonical components analysis (CCA) program for image processing.

## KEYWORDS

[imagery](imagery.html), [statistics](topic_statistics.html), [CCA](keywords.html#CCA), [canonical components analysis](keywords.html#canonical%20components%20analysis)

## SYNOPSIS

<div id="name">

**i.cca**  

</div>

**i.cca --help**  

<div id="synopsis">

**i.cca** **group**=*name* **subgroup**=*name* **signature**=*name* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of input imagery group

**subgroup**=*name* **\[required\]**  
Name of input imagery subgroup

**signature**=*name* **\[required\]**  
File containing spectral signatures

**output**=*name* **\[required\]**  
Output raster map prefix name

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#parameters:" class="toc">Parameters:</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

**i.cca** is an image processing program that takes any number of (raster) band files and a signature file, and outputs the same number of raster band files transformed to provide maximum separability of the categories indicated by the signatures. This implementation of the canonical components transformation is based on the algorithm contained in the [LAS image processing system](http://dbwww.essc.psu.edu/lasdoc/user/canal.html). CCA is also known as "Canonical components transformation".

Typically the user will use the *[g.gui.iclass](g.gui.iclass.html)* program to collect a set of signatures and then pass those signatures along with the raster band files to *i.cca*. The raster band file names are specified on the command line by giving the group and subgroup that were used to collect the signatures.

The output raster map names are built by appending a ".1", ".2", etc. to the output raster map name specified on the command line.

### <span id="parameters:">Parameters:</span>

**group=***name*  
Name of the [imagery](i.group.html) group to which the raster band files used belong.

**subgroup=***name*  
Name of the [imagery](i.group.html) subgroup to which the raster band files used belong.

**signature=***name*  
Name of an ASCII file containing spectral signatures.

**output=***name*  
Output raster map prefix name. The output raster map layer names are built by appending a ".1", ".2", etc. onto the *output* name specified by the user.

## <span id="notes">NOTES</span>

*i.cca* respects the current geographic region definition and the current mask setting while performing the transformation.

## <span id="references">REFERENCES</span>

Schowengerdt, Robert A. **Techniques for Image Processing and Classification in Remote Sensing**, Academic Press, 1983.

## <span id="see-also">SEE ALSO</span>

*[g.gui.iclass](g.gui.iclass.html), [i.gensig](i.gensig.html), [i.cluster](i.cluster.html), [i.pca](i.pca.html), [r.covar](r.covar.html), [r.mapcalc](r.mapcalc.html)*

## <span id="authors">AUTHORS</span>

David Satnik, GIS Laboratory, Central Washington University  
Ali R. Vali, University of Texas  
Semantic label support: Maris Nartiss, University of Latvia

## SOURCE CODE

Available at: [i.cca source code](https://github.com/OSGeo/grass/tree/main/imagery/i.cca) ([history](https://github.com/OSGeo/grass/commits/main/imagery/i.cca))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
