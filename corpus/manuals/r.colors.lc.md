<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.colors.lc*** - Sets the colors for a land cover classification.

## KEYWORDS

[raster](raster.html), [colors](topic_colors.html), [land cover](keywords.html#land%20cover), [fuzzy logic](keywords.html#fuzzy%20logic), [Levenshtein Distance](keywords.html#Levenshtein%20Distance)

## SYNOPSIS

<div id="name">

**r.colors.lc**  

</div>

**r.colors.lc --help**  

<div id="synopsis">

**r.colors.lc** **map**=*name* \[**referencemap**=*string*\] \[**color_column**=*name*\] \[**class_column**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**map**=*name* **\[required\]**  
Name of input land cover map

Name of input raster map

**referencemap**=*string*  
Name for input vector map

Needs a column with class information. If a color column is given these colors are written to the raster

**color_column**=*name*  
Name of color column in referencemap

Color have to be given in format like r:g:b e.g. 255:255:255

**class_column**=*name*  
Name of class information column in referencemap

Takes class information as string or integer. If color_column is not given and type is int random colors are set, otherwise Levenshtein Distance is used to match colors

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#assign-color-from-color-column-in-referencemap" class="toc">Assign color from color column in referencemap</a>
  - <a href="#matching-land-cover-category-labels-with-fuzzy-logic" class="toc">Matching land cover category labels with fuzzy logic</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.colors.lc* sets the colors for a land cover classification.

There are different variants of how the color values can be selected.

The first one is that a reference vector map **referencemap** with a class column **class_column** and a r:g:b color column **color_column** is passed as parameter. Then the color values from the color column are set for the corresponding classes. If the class information in the class column contains integer values, these are assigned directly to the map values. If the values are string values, the category label of the map is used.

The second possibility is to pass only a land cover map **map**. If this map has a category label, it is tried to match it with fuuzy logic to a land cover class color dictionary and set the colors automatically. If the map does not have category labels, a random color map is added.

## <span id="examples">EXAMPLES</span>

### <span id="assign-color-from-color-column-in-referencemap">Assign color from color column in referencemap</span>

<div class="code">

    r.colors.lc referencemap=incora_dortmund_LULC_training_points_color map=classification color_column=color class_column=lulc_int

</div>

### <span id="matching-land-cover-category-labels-with-fuzzy-logic">Matching land cover category labels with fuzzy logic</span>

<div class="code">

    r.colors.lc map=classification

</div>

## <span id="see-also">SEE ALSO</span>

*[r.colors.fuzzy_lc](r.colors.fuzzy_lc.html) (addon), [v.colors.to.rast](v.colors.to.rast.html) (addon)*

## <span id="authors">AUTHORS</span>

Anika Weinmann and Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

## SOURCE CODE

Available at: [r.colors.lc source code](https://github.com/OSGeo/grass-addons/tree/community/mundialis/r.colors.lc) ([history](https://github.com/OSGeo/grass-addons/commits/community/mundialis/r.colors.lc))

Latest change: Wednesday Oct 28 17:35:59 2026 in commit: 6bf36b79f8b29c49970154ceb25b802e326f4e55

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
