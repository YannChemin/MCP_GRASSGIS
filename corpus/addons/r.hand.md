# r.hand

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.hand`
> **Language**: make, python. Entry point: `r.hand.py`.
> **Status**: local source; not necessarily published online.

Performs Height Above Nearest Drainage (HAND) analysis and flood inundation mapping with HAND method.

## Interface (from parser directives / C definitions)

Flags:

- `-t` Generate inundation raster maps for a series of water levels
- `-m` Use memory swap (operation is slow)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| streams |  | no |  |  | Name of the stream raster map |
| direction | string | no |  |  | Name of the flow direction raster map |
| inundation_raster |  | no |  |  | Name of the output inundation raster map |
| hand | string | no |  |  | Name of the output HAND raster map |
| inundation_strds |  | no |  |  | Name of the output inundation STRDS. |
| threshold | integer | no |  | 10000 | Basin threshold value |
| depth | double | no |  |  | Inundation depth (single output) |
| start_water_level | double | no |  |  | Start water level for flooding simulation |
| end_water_level | double | no |  |  | End water level for flooding simulation |
| water_level_step | double | no |  | 1 | Step increment for water level in flooding simulation |

## Source map

- `r.hand.py`: `cleanup@134`, `check_addon_installed@147`, `run_r_watershed@158`, `set_hand_colors@204`, `set_hand_categories@220`, `run_stream_distance@233`, `run_r_lake@273`, `run_r_lake_series@304`, `generate_temp_raster_name@358`, `check_raster_exists@367`, `main@374`

## Documentation found in the project

<!-- source: r.hand.html -->

## DESCRIPTION

***r.hand*** - Height Above Nearest Drainage (HAND) is a terrain-based model that computes the height of the terrain above the nearest stream using a digital elevation model (DEM) [(Nobre et al., 2011)](https://doi.org/10.1016/j.jhydrol.2011.03.051). The HAND method is widely used for hydrological analysis, particularly for estimating flood inundation extents based on user-defined water levels. The tool generates flood inundation extent maps by applying the HAND method to a DEM. Users can optionally provide streams and flow direction raster maps to improve processing efficiency and accuracy. The tool will return an inundation raster map or times series (STRDS) of inundation raster maps based on user define water levels. Additionally, the HAND raster map can be returned as an output if desired by setting the *difference* parameter.

## EXAMPLES

### Calculate an inundation raster map from a DEM raster map:

<div class="code">

        r.hand elevation=elevation hand=hand depth=2 inundation_raster=inundation

</div>

<div align="center" style="margin: 10px">

[<img src="r_hand.png" data-border="0" width="600" height="600" alt="r.hand example" />](r_hand.png)  
*Figure: Inundation event 2 m.*

</div>

### Calculate series of inundation raster maps from a DEM raster map:

<div class="code">

        r.hand -t elevation=elevation hand=hand inundation_strds=inundation_strds \
        start_water_level=0 end_water_level=5 water_level_step=1

</div>

### Output HAND raster in addition to inundation raster(s):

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

## REFERENCES

\[1\] Nobre, A.D., Cuartas, L.A., Hodnett, M., Rennó, C.D., Rodrigues, G., Silveira, A., Waterloo, M., Saleska, S., 2011. Height Above the Nearest Drainage – a hydrologically relevant new terrain model. Journal of Hydrology 404, 13–29. https://doi.org/10.1016/j.jhydrol.2011.03.051

## AUTHORS

Corey White, [OpenPlains Inc.](https://openplains.com) & [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/),  
Maris Nartiss (author of *[r.lake](https://grass.osgeo.org/grass-stable/manuals/r.lake.html)*),  
Vaclav Petras, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)(author of *[r.lake.series](https://grass.osgeo.org/grass-stable/manuals/r.lake.series.html)*)

## SEE ALSO

*[r.watershed](https://grass.osgeo.org/grass-stable/manuals/r.watershed.html), [r.lake](https://grass.osgeo.org/grass-stable/manuals/r.lake.html), [r.lake.series](https://grass.osgeo.org/grass-stable/manuals/r.lake.series.html)*

<!-- source: r.hand.md -->

## DESCRIPTION

**r.hand** - Height Above Nearest Drainage (HAND) is a terrain-based model that
computes the height of the terrain above the nearest stream using a digital
elevation model (DEM) [Nobre et al., 2011](https://doi.org/10.1016/j.jhydrol.2011.03.051).
The HAND method is widely used for hydrological analysis, particularly for estimating
flood inundation extents based on user-defined water levels.

The tool generates flood inundation extent maps by applying the HAND method to a
DEM. Users can optionally provide streams and flow direction raster maps to
improve processing efficiency and accuracy. The tool will return an inundation
raster map or time series (STRDS) of inundation raster maps based on user-defined
water levels. Additionally, the HAND raster map can be returned as an output if
desired by setting the *difference* parameter.

## Dependencies

### GRASS Addons

- [r.stream.distance](addons/r.stream.distance.md)
- [r.lake.series](addons/r.lake.series.md)

## EXAMPLES

### Calculate an inundation raster map from a DEM raster map

```bash
r.hand elevation=elevation hand=hand depth=2 inundation_raster=inundation
```

![Inundation event 2 m](r_hand.png)  
*Figure: Inundation event $2 m$.*

### Calculate series of inundation raster maps from a DEM raster map

```bash
r.hand -t elevation=elevation hand=hand inundation_strds=inundation_strds \
start_water_level=0 end_water_level=5 water_level_step=1
```

### Output HAND raster in addition to inundation raster(s)

```bash
r.hand elevation=elevation hand=hand depth=4 threshold=5000 \
inundation_raster=inundation
```

The HAND raster is classified according to Nobre et al (2011) where:

| HAND Range       | Classification        |
|------------------|-----------------------|
| 0 < HAND < 5 m   | Surface Water Table   |
| 5 < HAND < 15 m  | Shallow Water Table   |
| HAND > 15 m      | Deep Water Table      |

![r.hand HAND example](r_hand_color.png)
*Figure: Height Above Nearest Drainage (HAND)*

```bash
# Reclassify HAND raster into categories
r.reclass input=hand output=hand_reclass rules=- << EOF
-30000 thru 0 = NULL
1 thru 5 = 1 Surface
5 thru 15 = 2 Shallow
15 thru 30000 = 3 Deep
EOF

# Set color table for HAND raster
r.colors map=hand_reclass rules=- << EOF
1 #1d91c0
2 #41ab5d
3 #ec7014
nv white
default grey
EOF
```

![r.hand HAND classification example](r_hand_class.png)
*Figure: Height Above Nearest Drainage (HAND) water table classification.*

## REFERENCES

- Nobre, A.D., Cuartas, L.A., Hodnett, M., Rennó, C.D., Rodrigues, G., Silveira,
 A., Waterloo, M., Saleska, S., 2011. Height Above the Nearest Drainage – a
hydrologically relevant new terrain model. Journal of Hydrology 404, 13–29. <https://doi.org/10.1016/j.jhydrol.2011.03.051>

## SEE ALSO

*[r.watershed](r.watershed.md), [r.lake](r.lake.md), [r.lake.series](addons/r.lake.series.md)*

## AUTHORS

Corey T. White [OpenPlains Inc.](https://openplains.com)

