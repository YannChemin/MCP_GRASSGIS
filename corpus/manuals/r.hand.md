<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.hand*** - Performs Height Above Nearest Drainage (HAND) analysis and flood inundation mapping with HAND method.

## KEYWORDS

[raster](raster.html), [hydrology](topic_hydrology.html), [flood](keywords.html#flood), [inundation](keywords.html#inundation), [json](keywords.html#json)

## SYNOPSIS

<div id="name">

**r.hand**  

</div>

**r.hand --help**  

<div id="synopsis">

**r.hand** \[-**tm**\] **elevation**=*name* \[**streams**=*name*\] \[**direction**=*name*\] \[**inundation_raster**=*name*\] \[**hand**=*name*\] \[**inundation_strds**=*name*\] \[**threshold**=*integer*\] \[**depth**=*float*\] \[**start_water_level**=*float*\] \[**end_water_level**=*float*\] \[**water_level_step**=*float*\] \[**memory**=*memory in MB*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-t**  
Generate inundation raster maps for a series of water levels

**-m**  
Use memory swap (operation is slow)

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

**elevation**=*name* **\[required\]**  
Name of input elevation raster map

**streams**=*name*  
Stream raster map

Name of the stream raster map

**direction**=*name*  
Flow direction raster map

Name of the flow direction raster map

**inundation_raster**=*name*  
Name of the output inundation raster map

**hand**=*name*  
Height above nearest drainage raster map

Name of the output HAND raster map

**inundation_strds**=*name*  
Name of the output inundation STRDS.

**threshold**=*integer*  
Basin threshold value

Default: *10000*

**depth**=*float*  
Inundation depth (single output)

**start_water_level**=*float*  
Start water level for flooding simulation

**end_water_level**=*float*  
End water level for flooding simulation

**water_level_step**=*float*  
Step increment for water level in flooding simulation

Default: *1*

**memory**=*memory in MB*  
Maximum memory to be used (in MB)

Cache size for raster rows

Default: *300*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#calculate-an-inundation-raster-map-from-a-dem-raster-map:" class="toc">Calculate an inundation raster map from a DEM raster map:</a>
  - <a href="#calculate-series-of-inundation-raster-maps-from-a-dem-raster-map:" class="toc">Calculate series of inundation raster maps from a DEM raster map:</a>
  - <a href="#output-hand-raster-in-addition-to-inundation-raster(s):" class="toc">Output HAND raster in addition to inundation raster(s):</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#authors" class="toc">AUTHORS</a>
- <a href="#see-also" class="toc">SEE ALSO</a>

</div>

## <span id="description">DESCRIPTION</span>

***r.hand*** - Height Above Nearest Drainage (HAND) is a terrain-based model that computes the height of the terrain above the nearest stream using a digital elevation model (DEM) [(Nobre et al., 2011)](https://doi.org/10.1016/j.jhydrol.2011.03.051). The HAND method is widely used for hydrological analysis, particularly for estimating flood inundation extents based on user-defined water levels. The tool generates flood inundation extent maps by applying the HAND method to a DEM. Users can optionally provide streams and flow direction raster maps to improve processing efficiency and accuracy. The tool will return an inundation raster map or times series (STRDS) of inundation raster maps based on user define water levels. Additionally, the HAND raster map can be returned as an output if desired by setting the *difference* parameter.

## <span id="examples">EXAMPLES</span>

### <span id="calculate-an-inundation-raster-map-from-a-dem-raster-map:">Calculate an inundation raster map from a DEM raster map:</span>

<div class="code">

        r.hand elevation=elevation hand=hand depth=2 inundation_raster=inundation

</div>

<div align="center" style="margin: 10px">

[<img src="r_hand.png" data-border="0" width="600" height="600" alt="r.hand example" />](r_hand.png)  
*Figure: Inundation event 2 m.*

</div>

### <span id="calculate-series-of-inundation-raster-maps-from-a-dem-raster-map:">Calculate series of inundation raster maps from a DEM raster map:</span>

<div class="code">

        r.hand -t elevation=elevation hand=hand inundation_strds=inundation_strds \
        start_water_level=0 end_water_level=5 water_level_step=1

</div>

### <span id="output-hand-raster-in-addition-to-inundation-raster(s):">Output HAND raster in addition to inundation raster(s):</span>

<div class="code">

        r.hand elevation=elevation hand=hand depth=4 threshold=5000 \
        inundation_raster=inundation

</div>

The HAND raster is classified according to Nobre et al (2011) where:

- 0 \> HAND \< 5 m = Surface Water Table
- 5 \> HAND \< 15 m = Shallow Water Table
- HAND \> 15 m = Deep Water Table

<div align="center" style="margin: 10px">

[<img src="r_hand_color.png" data-border="0" width="600" height="600" alt="r.hand HAND example" />](r_hand_color.png)  
*Figure: Height Above Nearest Drainage (HAND)*

</div>

<div class="code">

        # Reclassify HAND raster into categories
        r.reclass input=hand output=hand_reclass rules=- <$lt EOF
        -30000 thru 0 = NULL
        1 thru 5    = 1 Surface
        5 thru 15   = 2 Shallow
        15 thru 30000 = 3 Deep
        EOF

        # Set color table for HAND raster
        r.colors map=hand_reclass rules=- <$lt EOF
        1 #1d91c0
        2 #41ab5d
        3 #ec7014
        nv white
        default grey
        EOF

</div>

<div align="center" style="margin: 10px">

[<img src="r_hand_class.png" data-border="0" width="600" height="600" alt="r.hand HAND example" />](r_hand_class.png)  
*Figure: Height Above Nearest Drainage (HAND) water table classification.*

</div>

## <span id="references">REFERENCES</span>

\[1\] Nobre, A.D., Cuartas, L.A., Hodnett, M., Rennó, C.D., Rodrigues, G., Silveira, A., Waterloo, M., Saleska, S., 2011. Height Above the Nearest Drainage – a hydrologically relevant new terrain model. Journal of Hydrology 404, 13–29. https://doi.org/10.1016/j.jhydrol.2011.03.051

## <span id="authors">AUTHORS</span>

Corey White, [OpenPlains Inc.](https://openplains.com) & [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/),  
Maris Nartiss (author of *[r.lake](https://grass.osgeo.org/grass-stable/manuals/r.lake.html)*),  
Vaclav Petras, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)(author of *[r.lake.series](https://grass.osgeo.org/grass-stable/manuals/r.lake.series.html)*)

## <span id="see-also">SEE ALSO</span>

*[r.watershed](https://grass.osgeo.org/grass-stable/manuals/r.watershed.html), [r.lake](https://grass.osgeo.org/grass-stable/manuals/r.lake.html), [r.lake.series](https://grass.osgeo.org/grass-stable/manuals/r.lake.series.html)*

## SOURCE CODE

Available at: [r.hand source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.hand) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.hand))

Latest change: Wednesday Jun 17 14:05:16 2026 in commit: 2b69c1e5403d2a3377c287af027fcbad020a088c

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
