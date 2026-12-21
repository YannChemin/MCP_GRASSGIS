<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

## wxGUI Interactive Scatter Plot Tool

<div class="toc">

#### Table of contents

- <a href="#keywords" class="toc">KEYWORDS</a>
- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#tool-controls-layout" class="toc">TOOL CONTROLS LAYOUT</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#known-issues" class="toc">KNOWN ISSUES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="keywords">KEYWORDS</span>

[display](display.html), [GUI](topic_GUI.html), [imagery](keywords.html#imagery), [scatterplot](keywords.html#scatterplot), [plot](keywords.html#plot)

## <span id="description">DESCRIPTION</span>

**Interactive Scatter Plot Tool** allows analyzing group of raster maps. The tool is integrated into *[Supervised Classification Tool](wxGUI.iclass.html)* (see the screen shot below). Also it is possible to launch it from Map Display Window (`Analyze map → Interactive Scatter Plot Tool`). The main idea of the tool is that everything is linked together (scatter plots together and mapwindow with the scatter plots). The main feature of the tool is the interactivity, which allows user to:

- work with multiple plots, which represents multiple raster bands combinations,
- highlight plotted points in open scatter plots according to currently chosen pixels for classes by it's training areas (supported only in *Supervised Classification Tool*),
- be able to define areas in plots and the tool will highlight pixels in map display window and corresponding points in other plots,
- plot of confidence ellipses.

## <span id="tool-controls-layout">TOOL CONTROLS LAYOUT</span>

  
<img src="wxGUI_iscatt.jpg" data-border="1" alt="Interactive Scatter Plot Tool" />  
  

If editing mode is activated (the green polygon tool in toolbar), the areas which were selected in the scatter plots are highlighted. In the image you can see this area for scatter plot of bands `B_6, B_7` inside the ellipse. Opacity and color of the selected area can be set in settings. The area corresponds to the active class (in this case clouds). Selected areas are subset of areas, which belongs to the category.

In the editing mode it is possible to select certain area by the polygon, which can be created and edited by tools in editing toolbar. After the area is selected, we can include or exclude it into active category by clicking on the first (plus) respectively second (minus) tool in the editing toolbar. In mapwindow corresponding pixels are shown by the class raster representing selected areas in scatter plots. In this case we can see clouds class raster (blue), forest class raster (green) and water class raster (red).

## <span id="notes">NOTES</span>

The tool can analyze only integer (CELL) rasters. It works with 8 bit range smoothly. The tool is capable of processing data up to 12 bit range, however it is not recommended open many scatter plots in 12/11 bit mode. It could require significant amount of memory and plot rendering time can be longer. Analyzing of raster data with higher range is not recommended. The raster range can be lowered using *[r.rescale](r.rescale.html)*.

## <span id="known-issues">KNOWN ISSUES</span>

Selection of areas in mapwindow is currently supported only if the tool was launched from *[Supervised Classification Tool](wxGUI.iclass.html)*.

## <span id="see-also">SEE ALSO</span>

*[wxGUI](wxGUI.html), [wxGUI components](wxGUI.components.html), [r.rescale](r.rescale.html)*

See also the user [wiki](https://grasswiki.osgeo.org/wiki/WxGUI_Interactive_Scatter_Plot_Tool) page.

## <span id="author">AUTHOR</span>

Stepan Turek, [Google Summer of Code 2013](https://grasswiki.osgeo.org/wiki/GRASS_GSoC_2013_GRASS_GIS_Interactive_Scatter_Plot_Tool) (mentor: Martin Landa)

## SOURCE CODE

Available at: [wxGUI Interactive Scatter Plot Tool source code](https://github.com/OSGeo/grass/tree/main/gui/wxpython/docs) ([history](https://github.com/OSGeo/grass/commits/main/gui/wxpython/docs))

Latest change: Friday Jul 17 09:14:49 2026 in commit: d6c75ad8e5e4c89cf400818669bbdaf263571ccd

------------------------------------------------------------------------

[Main index](index.html) \| [Wxgui index](wxGUI.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
