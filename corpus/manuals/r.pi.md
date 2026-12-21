<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

## NAME

***r.pi*** - Toolset for multiscale analysis of landscape patch structure.

<div class="toc">

#### Table of contents

- <a href="#keywords" class="toc">KEYWORDS</a>
- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#general-and-connectivity-indices" class="toc">General and Connectivity Indices</a>
  - <a href="#individual-based-dispersal-models" class="toc">Individual-based dispersal models</a>
  - <a href="#patch-relevance" class="toc">Patch-Relevance</a>
  - <a href="#neutral-landscape-model" class="toc">Neutral Landscape Model</a>
  - <a href="#various-modules" class="toc">Various modules</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#note" class="toc">NOTE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#reference" class="toc">REFERENCE</a>
- <a href="#disclaimer" class="toc">Disclaimer</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="keywords">KEYWORDS</span>

[raster](raster.html), [landscape structure analysis](topic_landscape_structure_analysis.html), [neutral landscapes](keywords.html#neutral%20landscapes), [patch index](keywords.html#patch%20index)

## <span id="description">DESCRIPTION</span>

*r.pi* (raster patch index) provides various functions to analyse spatial attributes of a landscape. It has a focus on patch-based indices but delivers class-based indices as well. *r.le* and its successor *r.li* provide landscape indices.

A list with a short description of the *r.pi* modules can be found below. More in depth description of a certain module (commands, flags, options) can be found in the respective folder (like *[r.pi.graph](r.pi.graph.html)*). The functions/algorithms of the modules are not yet very extensive but will be expanded in the future. Please submit any bug/feature you might encounter to improve the functionality.

The program will interactively query the user for input, output and options (GUI). However the module can be also run from the terminal prompt (CLI) and might be implemented in e.g. a bash-script.

It is highly recommended to read the help pages or e.g the overview documents of [Fragstats](https://web.archive.org/web/20211022092443/https://www.umass.edu/landeco/research/fragstats/documents/fragstats_documents.html) to get a better impression of problems, possibilities and caveats.

### <span id="general-and-connectivity-indices">General and Connectivity Indices</span>

- **[r.pi.index](r.pi.index.html)**: Calculations of basic indices (area, SHAPE etc.)
- **[r.pi.enn](r.pi.enn.html)**: Area, SHAPE and distance to n-th Euclidean Nearest Neighbor
- **[r.pi.fnn](r.pi.fnn.html)**: Area, SHAPE and distance to n-th Functional Nearest Neighbor
- **[r.pi.grow](r.pi.grow.html)**: Size and suitability based region growing
- **[r.pi.odc](r.pi.odc.html)**: Area and distance to omnidirectional n-th Nearest Neighbors
- **[r.pi.neigh](r.pi.neigh.html)**: Extraction of values of patches in defined buffer region
- **[r.pi.prox](r.pi.prox.html)**: Calculation of Proximity and Modified Proximity Index for patches in buffer region
- **[r.pi.graph](r.pi.graph.html)**: Various connectivity indices within the Graph Theory
- **[r.pi.graph.pr](r.pi.graph.pr.html)**: Graph Theory - iterative removal (patch relevance analysis)

### <span id="individual-based-dispersal-models">Individual-based dispersal models</span>

- **[r.pi.searchtime](r.pi.searchtime.html)**: Searchtime and Immigration rate
- **[r.pi.searchtime.mw](r.pi.searchtime.mw.html)**: Individual-based dispersal model for connectivity analysis (time-based) using moving window
- **[r.pi.energy](r.pi.energy.html)**: Immigration, Migration and successfull emigration rate
- **[r.pi.searchtime.mw](r.pi.searchtime.mw.html)**: Related to *r.pi.searchtime* but using a Moving Windows approach

### <span id="patch-relevance">Patch-Relevance</span>

- **[r.pi.enn.pr](r.pi.enn.pr.html)**: Patch relevance for Euclidean nearest neighbor patches
- **[r.pi.searchtime.pr](r.pi.searchtime.pr.html)**: Relevance of patches for maintenance of searchtime
- **[r.pi.energy.pr](r.pi.energy.pr.html)**: Relevance of patches for maintenance of immigration rate
- **[r.pi.graph.red](r.pi.graph.red.html)**: Graph Theory - decreasing distance threshold option
- **[r.pi.graph.dec](r.pi.graph.dec.html)**: Graph Theory - successive criteria-based deletion of patches

### <span id="neutral-landscape-model">Neutral Landscape Model</span>

- **[r.pi.nlm](r.pi.nlm.html)**: Generation of a neutral landscape (fractal)
- **[r.pi.nlm.stats](r.pi.nlm.stats.html)**: Statistical analysis of landscapes based on permutation of neutral landscapes
- **[r.pi.nlm.circ](r.pi.nlm.circ.html)**: Generation of a neutral landscape (circular)

### <span id="various-modules">Various modules</span>

- **[r.pi.corearea](r.pi.corearea.html)**: Calculation of core area based on costmatrix
- **[r.pi.csr.mw](r.pi.csr.mw.html)**: Complete Spatial Randomness analysis on moving window.
- **[r.pi.prob.mw](r.pi.prob.mw.html)**: Probability of two random points being in the same patch
- **[r.pi.rectangle](r.pi.rectangle.html)**: Generation of rectangles based on coordinate points
- **[r.pi.import](r.pi.import.html)**: Import of values to corresponding patches
- **[r.pi.export](r.pi.export.html)**: Export of values from patches
- **[r.pi.lm](r.pi.lm.html)**: Linear regression analysis for patches
- **[r.pi.corr.mw](r.pi.corr.mw.html)**: Moving window correlation between two raster maps

## <span id="examples">EXAMPLES</span>

#### Calculation of the SHAPE-Index

Input can be generated by *r.pi.nlm*, for example:

<div class="code">

    # generate random landscape with 50% cover
    r.pi.nlm output=NLM_in landcover=50 sharpness=0.5

    # use the class 1 of the above generated landscape for computation of SHAPE-Index
    r.pi.index input=NLM_in keyval=1 output=NLM_in.shape method=shape

</div>

#### Calculation of the distance to the first and 10th Nearest Neighbor

Input generated by *r.pi.nlm*, for example:

<div class="code">

    # generate random landscape with 50% cover
    r.pi.nlm output=NLM_in landcover=50 sharpness=0.5

    # first NN
    r.pi.index input=NLM_in keyval=1 output=NLM_in.enn1 method=ENN

    # 10th NN
    r.pi.enn input=NLM_in output=NLM_in.enn10 method=distance number=10

    # 1-10th NN
    r.pi.enn input=NLM_in output=NLM_in.enn10 method=distance number=1-10

</div>

## <span id="note">NOTE</span>

The maximum number of patches that can be queried at one time depend on the module and might also be influenced by the resolution.

## <span id="see-also">SEE ALSO</span>

*[r.pi.corr.mw](r.pi.corr.mw.html), [r.pi.energy](r.pi.energy.html), [r.energy.pr](r.pi.energy.pr.html), [r.pi.enn](r.pi.enn.html), [r.pi.enn.pr](r.pi.enn.pr.html), [r.pi.neigh](r.pi.neigh.html), [r.pi.fnn](r.pi.fnn.html), [r.pi.nlm.circ](r.pi.nlm.circ.html), [r.pi.nlm](r.pi.nlm.html), [r.nlm.stats](r.pi.nlm.stats.html), [r.pi.corearea](r.pi.corearea.html), [r.pi.csr.mw](r.pi.csr.mw.html), [r.pi.export](r.pi.export.html), [r.pi.graph](r.pi.graph.html), [r.pi.graph.dec](r.pi.graph.dec.html), [r.pi.graph.pr](r.pi.graph.pr.html), [r.pi.graph.red](r.pi.graph.red.html), [r.pi.grow](r.pi.grow.html), [r.pi.import](r.pi.import.html), [r.pi.index](r.pi.index.html), [r.pi.lm](r.pi.lm.html), [r.pi.odc](r.pi.odc.html), [r.pi.prob.mw](r.pi.prob.mw.html), [r.pi.rectangle](r.pi.rectangle.html), [r.pi.searchtime](r.pi.searchtime.html), [r.pi.searchtime.pr](r.pi.searchtime.pr.html), [r.pi.searchtime.mw](r.pi.searchtime.mw.html)*

*[r.le](r.le.html), [r.li](https://grass.osgeo.org/grass-stable/manuals/r.li.html)*

## <span id="reference">REFERENCE</span>

- Wegmann, M., Leutner, B. F., Metz, M., Neteler, M., Dech, S., & Rocchini, D. (2018). *r. pi: A grass gis package for semi‐automatic spatial pattern analysis of remotely sensed land cover data.* Methods in Ecology and Evolution, 9(1), 191-199. <https://doi.org/10.1111/2041-210X.12827>

## <span id="disclaimer">Disclaimer</span>

This software is released under the GPL license, hence also the limitation of liability. This software was designed for a certain project and its research questions. Its nomenclature might not be concordant with other software packages. Moreover its capabilities are yet limited and can not be compared to such of e.g. Fragstats, however every user is invited to extend, modify or fix the functionality of *r.pi* as long as the new code comply with the GPL.

## <span id="authors">AUTHORS</span>

Programming: Elshad Shirinov  
Scientific concept: Martin Wegmann  
Department of Remote Sensing  
*Remote Sensing and Biodiversity Unit*  
University of Wuerzburg, Germany

Port to GRASS GIS 7: Markus Metz

Documentation improvements: Markus Neteler

## SOURCE CODE

Available at: [r.pi source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.pi) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.pi))

Latest change: Friday Nov 20 16:39:26 2026 in commit: c4ff6550e8171802398bb098e4ef81fda014cc18

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
