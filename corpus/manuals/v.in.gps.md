<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.in.gps*** - Import waypoints, routes, and tracks from a GPS receiver or GPS download file into a vector map.

## KEYWORDS

[vector](vector.html), [import](topic_import.html), [GPS](keywords.html#GPS)

## SYNOPSIS

<div id="name">

**v.in.gps**  

</div>

**v.in.gps --help**  

<div id="synopsis">

**v.in.gps** \[-**wrtpk**\] **input**=*name* **output**=*name* \[**format**=*string*\] \[**proj**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-w**  
Import as waypoints

**-r**  
Import as routes

**-t**  
Import as tracks

**-p**  
Force vertices of track or route data as points

**-k**  
Do not attempt projection transform from WGS84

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
Device or file used to import data

**output**=*name* **\[required\]**  
Name for output vector map

**format**=*string*  
GPSBabel supported output format

Default: *gpx*

**proj**=*string*  
Projection of input data (PROJ.4 style), if not set Lat/Lon WGS84 is assumed

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#gps-device-connected-via-usb-adapter" class="toc">GPS device connected via USB adapter</a>
  - <a href="#gps-device-connected-via-serial-adapter" class="toc">GPS device connected via serial adapter</a>
  - <a href="#import-track-data-from-a-gpx" class="toc">Import track data from a GPX</a>
  - <a href="#import-route-data-from-gps-connected-at-/dev/gps" class="toc">Import route data from GPS connected at /dev/gps</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.in.gps* allows the user to import waypoint, route, and track data from a locally connected GPS receiver or a text file containing GPS data of many common formats. Translation is done via the *[GPSBabel](https://www.gpsbabel.org)* program.

This software is not intended as a primary means of navigation.

## <span id="notes">NOTES</span>

*v.in.gps* automatically reprojects data using the projection settings of the current location. The default input data projection is lat/lon WGS84. If your GPS outputs data using another projection or map datum, you may include the *[PROJ](https://proj.org/)* parameters defining your projection in the **proj** option and *v.in.gps* will reproject your data accordingly. Great care must be taken to get these parameters correct! The automatic transform may be skipped by using the **-k** flag in which case the data will be imported unprojected, as it appears in the **input**.

Route and Track data may be uploaded as a series of points by using the **-p** flag, otherwise they will be imported as lines. You can run *v.in.gps* multiple times and merge the line and point vectors with the *v.patch* command if you want, but take care when merging dissimilar attribute tables.

## <span id="examples">EXAMPLES</span>

### <span id="gps-device-connected-via-usb-adapter">GPS device connected via USB adapter</span>

Import waypoints, tracks, routes from /dev/ttyUSB0 and save to a GRASS vector map:

<div class="code">

    v.in.gps -w input=/dev/ttyUSB0 format=garmin output=waypoints
    v.in.gps -t input=/dev/ttyUSB0 format=garmin output=tracks
    v.in.gps -r input=/dev/ttyUSB0 format=garmin output=routes

</div>

### <span id="gps-device-connected-via-serial-adapter">GPS device connected via serial adapter</span>

Import waypoint data from a Garmin GPS connected at /dev/ttyS0 and save to a GRASS vector map named *waypoints*:

<div class="code">

    v.in.gps -w input=/dev/ttyS0 format=garmin output=waypoints

</div>

### <span id="import-track-data-from-a-gpx">Import track data from a GPX</span>

Import track data from a GPX text file and save to a GRASS vector map named *tracks*.

<div class="code">

    v.in.gps -t input=gpslog.gpx format=gpx output=tracks

</div>

### <span id="import-route-data-from-gps-connected-at-/dev/gps">Import route data from GPS connected at /dev/gps</span>

Import route data as a series of points from a Garmin GPS connected at /dev/gps and save to a GRASS vector map named *routePoints*:

<div class="code">

    v.in.gps -r -p file=/dev/gps format=garmin output=routePoints

</div>

## <span id="see-also">SEE ALSO</span>

*[db.execute](https://grass.osgeo.org/grass-stable/manuals/db.execute.html), [v.in.ascii](https://grass.osgeo.org/grass-stable/manuals/v.in.ascii.html), [v.in.garmin](v.in.garmin.html), [v.db.connect](https://grass.osgeo.org/grass-stable/manuals/v.db.connect.html), [v.patch](https://grass.osgeo.org/grass-stable/manuals/v.patch.html)* [gpsbabel](https://www.gpsbabel.org) from gpsbabel.org  
cs2cs from [PROJ](https://proj.org/)

## <span id="authors">AUTHORS</span>

Claudio Porta and Lucio Davide Spano, students of Computer Science at University of Pisa (Italy).  
Commission from Faunalia Pontedera (PI)  
  
Based on *v.in.garmin* for GRASS 6.0 by Hamish Bowman  
and *v.in.garmin.sh* for GRASS 5 by Andreas Lange

## SOURCE CODE

Available at: [v.in.gps source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.in.gps) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.in.gps))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
