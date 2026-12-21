<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.gui.timeline*** - Allows comparing temporal datasets by displaying their temporal extents in a plot.

## KEYWORDS

[general](general.html), [GUI](topic_GUI.html), [temporal](keywords.html#temporal), [plot](keywords.html#plot)

## SYNOPSIS

<div id="name">

**g.gui.timeline**  

</div>

**g.gui.timeline --help**  

<div id="synopsis">

**g.gui.timeline** \[-**3**\] \[**inputs**=*name*\[,*name*,...\]\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-3**  
Show also 3D plot of spatio-temporal extents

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

**inputs**=*name\[,*name*,...\]*  
Name of the input space time datasets

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The **Timeline Tool** is a *[wxGUI](wxGUI.html)* component which allows the user to compare the extents of temporal datasets (strds, stvds, str3ds) in a plot.

Supported features:

- temporal datasets with interval/point and absolute/relative time
- 2D plots - temporal extent
- 3D plots - spatio-temporal extent (matplotlib \>= 1.0.0)
- pop-up annotations with basic metadata

<img src="timeline_2D.jpg" data-border="1" alt="Timeline Tool screenshot" />

## <span id="notes">NOTES</span>

*g.gui.timeline* requires the Python plotting library [Matplotlib](https://matplotlib.org/).

## <span id="see-also">SEE ALSO</span>

*[Temporal data processing](temporal.html), [wxGUI](wxGUI.html), [wxGUI components](wxGUI.components.html)*

## <span id="author">AUTHOR</span>

Anna Kratochvilova, [Czech Technical University in Prague](https://www.cvut.cz), Czech Republic

## SOURCE CODE

Available at: [wxGUI Timeline Tool source code](https://github.com/OSGeo/grass/tree/main/gui/wxpython/timeline) ([history](https://github.com/OSGeo/grass/commits/main/gui/wxpython/timeline))

Latest change: Thursday Sep 03 22:11:51 2026 in commit: 985dd2421bb43d3805b709cd98cc06ee2ebae31a

------------------------------------------------------------------------

[Main index](index.html) \| [GUI index](topic_GUI.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
