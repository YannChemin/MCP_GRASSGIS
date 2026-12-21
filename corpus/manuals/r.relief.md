<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.relief*** - Creates shaded relief map from an elevation map (DEM).

## KEYWORDS

[raster](raster.html), [elevation](topic_elevation.html), [relief](keywords.html#relief), [terrain](keywords.html#terrain), [hillshade](keywords.html#hillshade)

## SYNOPSIS

<div id="name">

**r.relief**  

</div>

**r.relief --help**  

<div id="synopsis">

**r.relief** **input**=*name* **output**=*name* \[**altitude**=*float*\] \[**azimuth**=*float*\] \[**zscale**=*float*\] \[**scale**=*float*\] \[**units**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*name* **\[required\]**  
Name of input raster (typically elevation) map

**output**=*name* **\[required\]**  
Name for output shaded relief map

**altitude**=*float*  
Altitude of the sun in degrees above the horizon

Options: *0-90*

Default: *30*

**azimuth**=*float*  
Azimuth of the sun in degrees to the east of north

Options: *0-360*

Default: *270*

**zscale**=*float*  
Factor for exaggerating relief

Default: *1*

**scale**=*float*  
Scale factor for converting meters to elevation units

Default: *1*

**units**=*string*  
Elevation units (overrides scale factor)

Options: *intl, survey*

**intl**: international feet

**survey**: survey feet

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#shaded-relief-map" class="toc">Shaded relief map</a>
  - <a href="#colorizing-a-shaded-relief-map" class="toc">Colorizing a shaded relief map</a>
  - <a href="#using-the-scale-factor-in-latitude-longitude" class="toc">Using the scale factor in Latitude-Longitude</a>
  - <a href="#exporting-shaded-relief-maps-to-geotiff" class="toc">Exporting shaded relief maps to GeoTIFF</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.relief* creates a raster shaded relief map based on current resolution settings and on sun altitude, azimuth, and z-exaggeration values entered by the user.

The parameters controlling the shading are:

1.  An **input** raster map to provide elevation values for the shaded relief map. Typically, this would be a map layer of elevation; however, any raster map layer can be named.
2.  The **altitude** of the sun in degrees above the horizon (a value between 0 and 90 degrees).
3.  The **azimuth** of the sun in degrees to the east of north (a value between 0 and 360 degrees; clockwise from north)
4.  The scaling parameter, which compensates for a different horizontal **scale** than vertical scale. If **scale** is a number, then the ewres and nsres are multiplied by that scale to calculate the shading. (Default=1.0 for equivalent horizontal and vertical scales.)
5.  The **zscale** exaggeration factor that changes the apparent relief for the shaded relief map. This can be any positive (or negative) floating point value. (default=1.0)
6.  Horizontal distances are calculated in meters, using geodesic distances for a latitude-longitude projection. With an elevation map measured in feet, the **units** option can be set to automatically convert meters to international feet (0.3048 meters = 1 foot) or survey feet (1200 / 3937 meters = 1 foot). The **units** parameter overrides the **scale** parameter.

*r.relief* assigns a grey-scale color table to the new shaded relief map.

## <span id="notes">NOTES</span>

To visually improve the result of shade maps from low resolution elevation models, use *[r.resamp.interp](r.resamp.interp.html)* with bilinear or bicubic method to resample the DEM at higher resolution. *r.relief* is then run on the resampled DEM.

The current mask is ignored.

## <span id="examples">EXAMPLES</span>

### <span id="shaded-relief-map">Shaded relief map</span>

In this example, the aspect map in the North Carolina sample dataset is used to hillshade the elevation map:

<div class="code">

    g.region raster=elevation -p
    r.relief input=elevation output=elevation_shade

</div>

<img src="r_relief.png" data-border="0" alt="GRASS r.relief result (subset)" />  
*r.relief: shaded elevation map (subset)*

### <span id="colorizing-a-shaded-relief-map">Colorizing a shaded relief map</span>

Color can be added later using *[r.shade](r.shade.html)* or *[d.shade](d.shade.html)*:

<div class="code">

    r.shade shade=elevation_shade color=elevation output=elevation_shaded

</div>

### <span id="using-the-scale-factor-in-latitude-longitude">Using the scale factor in Latitude-Longitude</span>

In Latitude-Longitude coordinate reference systems (or other non-metric systems), the *scale* factor has to be used:

<div class="code">

    # Latitude-Longitude example
    g.region raster=srtm -p
    r.relief input=srtm output=srtm_shaded scale=111120

</div>

### <span id="exporting-shaded-relief-maps-to-geotiff">Exporting shaded relief maps to GeoTIFF</span>

The data range of shaded relief maps usually does not permit exporting the map to GeoTIFF format along with its associated color table due to limitations in the GeoTIFF format.

The most simple way to export it while even reducing the file size is to export as palette byte map. This requires a conversion done in *[r.mapcalc](r.mapcalc.html)*, using the \# operator to convert map category values to their grey scale equivalents:

<div class="code">

    # using the map created above

    # create new map from map category values
    r.mapcalc expression="elevation_shade_byte = #elevation_shade"

    # verify data range
    r.info elevation_shade_byte

    # assign grey color table
    r.colors elevation_shade_byte color=grey

    # export (optionally: createopt="COMPRESS=DEFLATE,BIGTIFF=YES")
    r.out.gdal input=elevation_shade_byte createopt="COMPRESS=DEFLATE" \
               output=elevation_shade.tif

    # add overview images in GeoTIFF file for faster zooming
    gdaladdo --config GDAL_CACHEMAX 2000 elevation_shade.tif 2 4 8 16

</div>

## <span id="see-also">SEE ALSO</span>

*[d.shade](d.shade.html), [d.his](d.his.html), [g.region](g.region.html), [r.shade](r.shade.html), [r.blend](r.blend.html), [r.colors](r.colors.html), [r.mapcalc](r.mapcalc.html), [r.resamp.interp](r.resamp.interp.html)*

## <span id="authors">AUTHORS</span>

Jim Westervelt, U.S. Army Construction Engineering Research Laboratory  
Markus Metz: Enhanced fast C version of r.relief for GRASS GIS 7

## SOURCE CODE

Available at: [r.relief source code](https://github.com/OSGeo/grass/tree/main/raster/r.relief) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.relief))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
