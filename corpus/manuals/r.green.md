<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

## NAME

***r.green*** - Toolset for computing the residual energy potential of different renewable energies like biomass or hydropower

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The *r.green* suite computes the residual energy potential of different renewable energies like biomass, ground source heat pumps, or hydropower.

The tool is organized in the module groups:

- [r.green.biomassfor](r.green.biomassfor.html) - computes the energy potential of biomass from the forestry residues
- [r.green.gshp](r.green.gshp.html) - computes the Ground Source Heat Pump potential
- [r.green.hydro](r.green.hydro.html) - computes the hydropower potential

for which are composed of several programs considering different limits (e.g. theoretical, recommended, legal, technical, ecological and economic constraints).  
These different scenarios can be compared so that the residual energy potential and the suitable places for constructing a new power plant can be identified.  

All the modules of the tool r.green can be installed in GRASS GIS as following (see also [r.green.install](r.green.install.html)):

<div class="code">

    g.extension r.green

</div>

## <span id="notes">NOTES</span>

The basis for creating the modules to calculate the energy potential is shown in the following image:  
  
![energy potential modelling](r_green.png)  

## <span id="references">REFERENCES</span>

- Garegnani, G., Geri, F., Zambelli, P., Grilli, G., Sacchelli, S., Paletto, A., Curetti, G., Ciolli, M., Vettorato, D. (2015). A new open source DSS for assessment and planning of renewable energy: r. green. Proceedings of FOSS4G Europe, Como, 14-17. ([PDF](http://www.academia.edu/download/42063487/A_new_open_source_DSS_for_assessment_and20160204-20913-vxe2wt.pdf))
- Garegnani, G., Zambelli, P., Geri, F., Gros, J., D'Alonzo, V., Grilli, G., Sacchelli, S., Balest, J. Curetti, G., Paletto, A., Ciolli, M., Vettorato, D. (2015): Evaluation of renewable energy potential in Pilot Areas: a Decision Support System. ([PDF](http://www.recharge-green.eu/wp-content/uploads/2015/02/Poster_r-green_v4.pdf))

## <span id="see-also">SEE ALSO</span>

*[r.green.install](r.green.install.html), [r.green.biomassfor](r.green.biomassfor.html), [r.green.gshp](r.green.gshp.html), [r.green.hydro](r.green.hydro.html)*

## <span id="author">AUTHOR</span>

For authors and references, please refer to the respective module of *r.green*.

## SOURCE CODE

Available at: [r.green source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.green) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.green))

Latest change: Thursday Sep 17 09:20:44 2026 in commit: 5a189aa7e61e459174e3c122c305ca0b7883c462

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
