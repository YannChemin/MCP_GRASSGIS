<div class="toc">

#### Table of contents

- <a href="#name" class="toc">NAME</a>
- <a href="#keywords" class="toc">KEYWORDS</a>
- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

<div id="container">

[![GRASS logo](grass_logo.png)](https://grass.osgeo.org/grass-stable/manuals/index.html)

------------------------------------------------------------------------

## <span id="name">NAME</span>

The *r.green.hydro* - Toolset for computing the hydropower potential.

## <span id="keywords">KEYWORDS</span>

[raster](https://grass.osgeo.org/grass-stable/manuals/raster.html), [biomass topic](https://grass.osgeo.org/grass-stable/manuals/topic_biomass.html)

## <span id="description">DESCRIPTION</span>

The *r.green.hydro* suite computes the hydropower potential.  
It is composed of several programs considering different limits (e.g. theoretical, recommended, legal, technical, ecological and economic constraints).  
The *r.green.hydro* suite consists of the following six different parts:  
  
- [r.green.hydro.theoretical](r.green.hydro.theoretical.html)  
calculates for each basin the theoretical maximum hydropower energy potential  
input raster maps:    - discharge along river network     - elevation of the considered region  
input vector map:       existing plant position  
output vector maps: - available river segments               - optimal plant position  
  
- [r.green.hydro.recommended](r.green.hydro.recommended.html)  
detects the potential plant position considering legal and ecological constraints and the user's recommendations  
input raster maps:    - discharge along river network     - elevation of the considered region     - minimum flow discharge  
input vector maps:    - existing plant position                   - areas excluded from calculation  
output vector maps: - available river segments               - optimal plant position  
  
- [r.green.hydro.technical](r.green.hydro.technical.html)  
calculates the hydropower potential considering technical constrains (head losses, efficiency of turbine)  
input vector map:       intakes and restitutions of the potential plants  
output vector map:  - structure (derivation channel and penstock) on both sides of the river for each potential plant  
  
- [r.green.hydro.financial](r.green.hydro.financial.html)  
computes the economic costs and values of the plants  
input raster maps:    - landuse     - slope  
input vector maps:   - segments of the potential plants   - plant structure     - electric grid  
output vector map:    structure of the potential plants with a re-organized table with e.g. power, gross head, total cost  
  
- [r.green.hydro.structure](r.green.hydro.structure.html)  
computes the derivation channel and the penstock for each potential plant on both sides of the river  
input raster map:       elevation of the considered region  
input vector map:       segments of the potential plants  
output vector map:    structure for each plant on both sides of the river  
  
- [r.green.hydro.optimal](r.green.hydro.optimal.html)  
detects the position of the potential hydropower plants that can produce the highest possible power  
input raster maps:    - discharge along river network     - elevation of the considered region  
input vector map:       considered rivers  
output vector maps: - potential river segments               - intake and restitution of each potential plant  
  

## <span id="see-also">SEE ALSO</span>

*[r.green](r.green.html) - overview page*

## <span id="author">AUTHOR</span>

For authors and references, please refer to the respective modules of *r.green*.

## SOURCE CODE

Available at: [r.green.hydro source code](https://github.com/OSGeo/grass-addons/tree/raster/r.green/r.green.hydro) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.green/r.green.hydro))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
