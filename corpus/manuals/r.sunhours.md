<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.sunhours*** - Calculates solar elevation, solar azimuth, and sun hours.  
Solar elevation: the angle between the direction of the geometric center of the sun's apparent disk and the (idealized) horizon. Solar azimuth: the angle from due north in clockwise direction.

## KEYWORDS

[raster](raster.html), [solar](topic_solar.html), [sun energy](keywords.html#sun%20energy), [sun position](keywords.html#sun%20position)

## SYNOPSIS

<div id="name">

**r.sunhours**  

</div>

**r.sunhours --help**  

<div id="synopsis">

**r.sunhours** \[-**ts**\] \[**elevation**=*name*\] \[**azimuth**=*name*\] \[**sunhour**=*name*\] **year**=*integer* \[**month**=*integer*\] **day**=*integer* \[**hour**=*integer*\] \[**minute**=*integer*\] \[**second**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-t**  
Time is local sidereal time, not Greenwich standard time

**-s**  
Do not use SOLPOS algorithm of NREL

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

**elevation**=*name*  
Output raster map with solar elevation angle

Name for output raster map

**azimuth**=*name*  
Output raster map with solar azimuth angle

Name for output raster map

**sunhour**=*name*  
Output raster map with sunshine hours

Sunshine hours require SOLPOS use and Greenwich standard time

**year**=*integer* **\[required\]**  
Year

Options: *1950-2050*

**month**=*integer*  
Month

If not given, day is interpreted as day of the year

Options: *1-12*

**day**=*integer* **\[required\]**  
Day

Options: *1-366*

**hour**=*integer*  
Hour

Options: *0-24*

Default: *12*

**minute**=*integer*  
Minutes

Options: *0-60*

Default: *0*

**second**=*integer*  
Seconds

Options: *0-60*

Default: *0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#calculating-a-sun-elevation-angle-map" class="toc">Calculating a sun elevation angle map</a>
  - <a href="#calculate-map-of-photoperiod-(insolation-time)" class="toc">Calculate map of photoperiod (insolation time)</a>
- <a href="#acknowledgements" class="toc">Acknowledgements</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.sunhours* calculates sun elevation and sun azimuth angles for the given time of day and each grid cell in the current region. Additionally, the photoperiod (sunshine hours on flat terrain) can be calculated.

Sun elevation, height, height angle, or solar altitude angle is the angle in degrees between the horizon and a line that points from the site towards the centre of the sun.

The sun azimuth angle is here defined as the azimuth angle in degrees of the sun from due north in a clockwise direction.

The time used here is defined such that 12:00 (high noon) is the time when the sun has reached its highest point in the sky at the current site, unless the *-t* flag is used in which case time is interpreted as Greenwich standard time.

If a *sunhour* output map is specified, the module calculates sunshine hours for the given day. This option requires both Greenwhich standard time and the use of the SOLPOS algorithm by NREL.

## <span id="notes">NOTES</span>

To consider also cast shadow effects of the terrain, *r.sun* has to be used.

## <span id="examples">EXAMPLES</span>

### <span id="calculating-a-sun-elevation-angle-map">Calculating a sun elevation angle map</span>

Calculate the sun elevation angle map for 2010-10-11 at 14:00h solar time:

<div class="code">

    # set computational region to North Carolina state extent
    g.region n=318500 s=-16000 w=124000 e=963000 res=500 -p
    r.sunhours elevation=sun_elev year=2010 month=10 day=11 hour=14 minute=00

    # visualize
    d.mon wx0
    d.rast sun_elev
    d.vect nc_state type=boundary
    d.legend sun_elev -s

</div>

![Sun angle map (in degree) of NC, USA](r_sunhours.png)  
*Sun angle map (in degree) of North Carolina for the 2010-10-11 at 14:00h solar time*

### <span id="calculate-map-of-photoperiod-(insolation-time)">Calculate map of photoperiod (insolation time)</span>

Calculate photoperiod of day-of-year 001 (1st January) of 2012 for the current computational region, ignoring cast shadow effects of the terrain:

<div class="code">

    g.region -p
    r.sunhours sunhour=photoperiod_doy_001 year=2012 day=1

</div>

## <span id="acknowledgements">Acknowledgements</span>

Acknowledgements: National Renewable Energy Laboratory for their [SOLPOS 2.0](http://rredc.nrel.gov/solar/codesandalgorithms/solpos/) sun position algorithm.

## <span id="see-also">SEE ALSO</span>

*[g.region](g.region.html), [r.sun](r.sun.html), [r.sunmask](r.sunmask.html)*

## <span id="author">AUTHOR</span>

Markus Metz

## SOURCE CODE

Available at: [r.sunhours source code](https://github.com/OSGeo/grass/tree/main/raster/r.sunhours) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.sunhours))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
