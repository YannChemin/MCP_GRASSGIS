<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hypro.L0.navigation*** - Builds the per-scan-line navigation of a HySpex image from the trajectory and camera event files.

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [navigation](keywords.html#navigation), [HySpex](keywords.html#HySpex), [L0](keywords.html#L0)

## SYNOPSIS

<div id="name">

**i.hypro.L0.navigation**  

</div>

**i.hypro.L0.navigation --help**  

<div id="synopsis">

**i.hypro.L0.navigation** **input**=*name* **trajectory**=*name* \[**format**=*string*\] **events**=*name* \[**segment**=*integer*\] \[**geoid**=*string*\] \[**turn_rate**=*float*\] **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Raw HySpex image (.hyspex), for its number of frames and frame period

**trajectory**=*name* **\[required\]**  
Applanix trajectory of this camera (e.g. VNIR_all.txt)

**format**=*string*  
Format of the trajectory file

Options: *auto, posexport, sow7, parge8*

Default: *auto*

**auto**: Detect the format

**posexport**: Applanix POS Export with a TIME, header line

**sow7**: GPS seconds of week, lon, lat, height, roll, pitch, heading

**parge8**: Line, lon, lat, height, roll, pitch, heading, GPS seconds of week

**events**=*name* **\[required\]**  
Applanix camera event file (event.txt): GPS time of the frames

**segment**=*integer*  
Event segment (recording) of this image, counted from 1 (default: the only segment whose event count matches the image)

Options: *1-*

**geoid**=*string*  
Geoid model for the undulation column (for orthometric DEMs)

Options: *none, egm96, egm2008*

Default: *none*

**turn_rate**=*float*  
Heading rate (deg/s) marking the start of a turn

Options: *0-*

Default: *5*

**output**=*name* **\[required\]**  
Navigation: one 3D point per scan line

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.hypro.L0.navigation* builds the navigation of a HySpex image: the position and attitude of the camera at every scan line. The output is a 3D vector map with one point per scan line: map coordinates in the current project and the WGS84 ellipsoidal height. Its attribute table holds, for each line:

| Column                     | Content                                                      |
|----------------------------|--------------------------------------------------------------|
| `line`                     | scan line (frame) number, from 0, as the rows of the L0 cube |
| `gps_sow`                  | GPS time of the line, seconds of the GPS week                |
| `lon`, `lat`               | WGS84 position, degrees                                      |
| `height`                   | WGS84 ellipsoidal height, m                                  |
| `roll`, `pitch`, `heading` | attitude, degrees (heading from true north)                  |
| `convergence`              | angle from grid north to true north, degrees                 |
| `geoid_n`                  | geoid undulation, m (NULL unless **geoid** is set)           |
| `straight`                 | 1 before the first turn, 0 from its onset                    |

The times come from the Applanix camera event file (**events**, `event.txt`), which holds the GPS time of one frame out of every few: each group of frames takes the time of its event plus whole frame periods (read from the binary header of **input**). The position and attitude are interpolated linearly in the trajectory of the camera (**trajectory**), with the heading unwrapped across north.

## <span id="notes">NOTES</span>

The module runs in the project of the DEM (a map projection), not in the XY project of the L0 cube.

An event file usually covers several recordings (flight lines) separated by gaps. The module uses the only segment whose number of events matches the image (frames divided by frames per event, within one event), and stops if none or several match: **segment** then selects one (counted from 1). The time between events must be a whole number of frames.

The trajectory format is detected from the file: a `TIME,` header line for Applanix POS Export, otherwise 7 columns (GPS time, lon, lat, height, roll, pitch, heading) or 8 columns (PARGE: line, lon, lat, height, roll, pitch, heading, GPS time). **format** forces one.

Nothing is dropped or extrapolated: the module stops if any line falls outside the trajectory, and lines from a turn (heading rate above **turn_rate**, less a margin of 0.5 s) are kept and flagged `straight=0`.

Heights stay ellipsoidal. With **geoid**, the undulation N of EGM96 or EGM2008 is stored in `geoid_n` (orthometric height = `height - geoid_n`) for use with an orthometric DEM. The geoid grid must be installed for PROJ (e.g. `projsync --file us_nga_egm08_25.tif`); the module stops rather than use a transformation that ignores the geoid.

Boresight angles are not applied here.

## <span id="examples">EXAMPLES</span>

<div class="code">

    # In the project of the DEM (here Lambert-93)
    i.hypro.L0.navigation \
        input=Hourtin_day_2_flight_4_02_Mjolnir_V1240_SN5106_raw.hyspex \
        trajectory=VNIR_all.txt events=event.txt \
        output=hourtin_d2f4_02_vnir_nav
    v.db.select map=hourtin_d2f4_02_vnir_nav where="line < 3"

</div>

## <span id="see-also">SEE ALSO</span>

*[i.hypro](i.hypro.html), [i.hypro.L0.import](i.hypro.L0.import.html), [v.db.select](v.db.select.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.hypro.L0.navigation source code](https://github.com/OSGeo/grass-addons/tree/dev/i.hypro/i.hypro.L0.navigation) ([history](https://github.com/OSGeo/grass-addons/commits/dev/i.hypro/i.hypro.L0.navigation))

Latest change: Monday Sep 28 20:51:49 2026 in commit: 405a7ededc50afaeea9e91bbc0abf95ce0c508d7

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
