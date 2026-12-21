<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

## NAME

***r.agent*** - Toolset for agent based modeling

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.agent* consists of a library *libagent* and some submodules which use this it. The submodules are described in their resp. directories. The library provides the basic functionality to introduce agent based modeling on raster maps and fully integrates with GRASS thanks to the new python API!

For a maximum of transparency and the hope that it might serve as a framework to build more submodules on it, it is written in python and in an object oriented manner.

Let's think of the maps and layers as playgrounds where little worlds with agents may evolve.

Please note the *tests* subfolder. It contains unit tests that might be called after each change on the library to verify that nothing was broken during the development.

## <span id="see-also">SEE ALSO</span>

- [r.agent.aco](r.agent.aco.html): Agents wander around on the terrain, marking paths to new locations.
- [r.agent.rand](r.agent.rand.html): Agents wander around on the terrain, marking paths to new locations.

## <span id="author">AUTHOR</span>

Michael Lustenberger inofix.ch

## SOURCE CODE

Available at: [r.agent source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.agent) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.agent))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
