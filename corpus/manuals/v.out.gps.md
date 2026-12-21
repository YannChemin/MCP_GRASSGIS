<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.out.gps*** - Exports a vector map to a GPS receiver or file format supported by GPSBabel.

## KEYWORDS

[vector](vector.html), [export](topic_export.html), [GPS](keywords.html#GPS)

## SYNOPSIS

<div id="name">

**v.out.gps**  

</div>

**v.out.gps --help**  

<div id="synopsis">

**v.out.gps** \[-**wrt**\] **input**=*name* \[**type**=*string*\[,*string*,...\]\] **output**=*name* \[**format**=*string*\] \[**layer**=*string*\] \[**where**=*sql_query*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-w**  
Export as waypoints

**-r**  
Export as routes

**-t**  
Export as tracks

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
Name of input vector map

Or data source for direct OGR access

**type**=*string\[,*string*,...\]*  
Input feature type

Options: *point, centroid, line, boundary*

Default: *point,centroid,line,boundary*

**output**=*name* **\[required\]**  
Name for output file or GPS device

**format**=*string*  
GPSBabel supported output format

Default: *gpx*

**layer**=*string*  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#gpx-export" class="toc">GPX Export</a>
  - <a href="#gps-device-connected-via-usb-adapter" class="toc">GPS device connected via USB adapter</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.out.gps* allows the user to export waypoint, route, and track data from a vector map into a locally connected GPS receiver or as a file in many common GPS data formats. Translation is done via the *[GPSBabel](https://www.gpsbabel.org)* program.

Do not use as a primary means of navigation. This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License (GPL) for more details.

## <span id="notes">NOTES</span>

*v.out.gps* automatically reprojects data from the projection settings of the current location to Lat/Lon WGS84.

GPX format is used for data interchange between GRASS and GpsBabel. If the requested output is GPX, then `gpsbabel` is never run.

OGR's GPX driver knows a number of standard field names. If an attribute column matches the name it will be used in that field. Otherwise the attribute will be placed within the `<extensions>` metadata section of the record. Not all fields names are used with all feature types (e.g. DOP fix error is not meaningful for route lines). You can use the *v.db.renamecolumn* module to rename columns.

These are the standard GPX data fields known to OGR:

<div class="code">

    ageofdgpsdata
    cmt:     Comment
    course
    desc
    dgpsid:  DGPS station type
    ele:     Elevation
    fix
    geoidheight
    hdop:    Horizontal dillution of precision (estimated fix error)
    magvar:  Magnetic variation
    name
    number
    pdop:    Positional dillution of precision (estimated fix error)
    route_fid
    route_point_id
    sat
    speed
    src
    sym
    time
    track_fid
    track_seg_id
    track_seg_point_id
    type
    url
    urlname
    vdop:    Vertical dillution of precision (estimated fix error)

</div>

## <span id="examples">EXAMPLES</span>

### <span id="gpx-export">GPX Export</span>

Export a vector lines map to a GPX track file:

<div class="code">

    v.out.gps -t input=trail output=trail.gpx

</div>

### <span id="gps-device-connected-via-usb-adapter">GPS device connected via USB adapter</span>

Export vector maps named *waypoints, tracks, routes* to a Garmin GPS connected to /dev/ttyUSB0:

<div class="code">

    v.out.gps -w input=waypoints format=garmin output=/dev/ttyUSB0
    v.out.gps -t input=tracks format=garmin output=/dev/ttyUSB0
    v.out.gps -r input=routes format=garmin output=/dev/ttyUSB0

</div>

## <span id="see-also">SEE ALSO</span>

*[m.proj](https://grass.osgeo.org/grass-stable/manuals/m.proj.html), [v.in.ascii](https://grass.osgeo.org/grass-stable/manuals/v.in.ascii.html), [v.out.ascii](https://grass.osgeo.org/grass-stable/manuals/v.out.ascii.html), [v.db.renamecolumn](https://grass.osgeo.org/grass-stable/manuals/v.db.renamecolumn.html), [v.extract](https://grass.osgeo.org/grass-stable/manuals/v.extract.html)*

[GpsBabel.org](https://www.gpsbabel.org)  
The [GDAL/OGR GPX format page](https://gdal.org/drivers/vector/gpx.html)  
cs2cs from [PROJ.4](https://proj.org)  

## <span id="author">AUTHOR</span>

Hamish Bowman, Dunedin, New Zealand

## SOURCE CODE

Available at: [v.out.gps source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.out.gps) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.out.gps))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
