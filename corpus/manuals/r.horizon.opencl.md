<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.horizon.opencl*** - Computes horizon angles from a digital elevation model.  
Earth only. Uses an OpenCL device when one is available and OpenMP otherwise. Output rasters are named as r.horizon names them.

## KEYWORDS

[raster](raster.html), [solar](topic_solar.html), [sun position](keywords.html#sun%20position), [parallel](keywords.html#parallel), [OpenCL](keywords.html#OpenCL)

## SYNOPSIS

<div id="name">

**r.horizon.opencl**  

</div>

**r.horizon.opencl --help**  

<div id="synopsis">

**r.horizon.opencl** \[-**dc**\] **elevation**=*name* \[**direction**=*float*\] \[**start**=*float*\] \[**end**=*float*\] \[**step**=*float*\] \[**maxdistance**=*float*\] **output**=*basename* \[**profile**=*string*\] \[**platform**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-d**  
Write output in degrees (default is radians)

**-c**  
Force the OpenMP CPU backend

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

**direction**=*float*  
Azimuth of a single direction, degrees counterclockwise from east

**start**=*float*  
Start azimuth of the sweep (degrees)

Default: *0*

**end**=*float*  
End azimuth of the sweep, exclusive (degrees)

Default: *360*

**step**=*float*  
Azimuth step of the sweep (degrees); omit when using \<direction\>

**maxdistance**=*float*  
Maximum search distance (metres)

Default: *10000*

**output**=*basename* **\[required\]**  
Basename; one raster per azimuth, suffixed with the angle

**profile**=*string*  
Device profile; auto detects it

Options: *auto, cpu, igpu, dgpu, egpu*

Default: *auto*

**platform**=*string*  
Use only OpenCL platforms whose name contains this text

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#what-it-computes" class="toc">What it computes</a>
  - <a href="#differences-from-r.horizon" class="toc">Differences from r.horizon</a>
  - <a href="#earth-only" class="toc">Earth only</a>
  - <a href="#output" class="toc">Output</a>
  - <a href="#device-profile" class="toc">Device profile</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.horizon.opencl* computes the horizon elevation angle at every cell of a digital elevation model, for one azimuth or for a sweep of azimuths. It is a drop-in alternative to *r.horizon* for Earth: the options, the azimuth convention and the output raster names are the same. The numbers are not always the same, and where they differ this module is the exact one; see *Differences from r.horizon* below.

The work is done on an OpenCL device when one is usable, and with OpenMP otherwise. The digital elevation model is uploaded once and every azimuth is a launch against the resident copy, so a sweep costs one transfer, not one per direction.

### <span id="what-it-computes">What it computes</span>

For each cell, a ray is walked outward at the given azimuth. The horizon angle is the largest apparent elevation of any terrain along that ray,

    angle = atan( max over the ray of ( (z - z0 - L^2 / 2R) / L ) )

where *L* is the distance from the cell to the sample, *z0* the elevation of the cell, and *R* the mean Earth radius, 6 371 000 m. The *L^2 / 2R* term is the drop of the curved Earth below the local tangent plane. A cell with nothing above its own horizontal gets zero, never a negative angle, as in *r.horizon*.

The ray is walked with an exact cell-crossing traversal: every cell whose square the ray enters is visited once. A fixed sub-cell step does not do this. On a diagonal ray a fixed step can pass from a cell to its diagonal neighbour without ever landing in either cell between them, and a narrow ridge in that gap is never sampled. Because the horizon is a maximum and not an average, a cell missed that way is not smoothed over; it lowers the answer, sometimes by many degrees.

Null cells are skipped. They are not replaced by zero, by the minimum, or by a sentinel: a large negative sentinel reads as a deep pit, and relative to it every later sample looks like a cliff.

### <span id="differences-from-r.horizon">Differences from r.horizon</span>

*r.horizon* advances along the ray in fixed steps whose length is set by its **distance** coefficient. On an axis-aligned azimuth that samples every cell and the two modules agree. On a diagonal azimuth it does not: the step can carry the ray past a cell without sampling it, and it can also land in a cell the ray never crosses. So *r.horizon* is low where it misses a ridge and high where it picks up a neighbour.

Measured on a 1 846 x 1 979 cell, 90 m model of the Hajar front, 36 azimuths out to 60 km, against a dense independent traversal at 1/100 of a cell:

|                                         | agreement                                                                 |
|-----------------------------------------|---------------------------------------------------------------------------|
| axis-aligned azimuths (0, 90, 180, 270) | mean difference 0.006 to 0.019 degrees                                    |
| diagonal azimuth 40                     | 232 530 of 3 651 255 cells differ by more than 1 degree, up to 69 degrees |

At 24 sampled points on two diagonal azimuths this module reproduced the dense traversal to four decimals at every one, while *r.horizon* deviated at 8 of them. On the single-wall case in `tests/` this module returns the closed-form angle exactly and *r.horizon* is 0.0013 degrees low.

Use *r.horizon* when bit-compatibility with existing products matters. Use this module when the horizon itself matters, which includes anything feeding a shielding, visibility or irradiance calculation in rough terrain.

### <span id="earth-only">Earth only</span>

The body radius is fixed. Use *r.horizon* or a planetary module for other bodies.

### <span id="output">Output</span>

With **step**, one raster per azimuth is written, named from **output** and the angle, exactly as *r.horizon* names them, for example `horizon_000`, `horizon_010`. With **direction**, a single raster is written for that azimuth.

Angles are in **radians** by default, matching *r.horizon*. Pass **-d** for degrees. This default is easy to get wrong: an angle read as degrees when it is really radians is too small by a factor of 57.3, and because the values stay plausible nothing downstream complains.

### <span id="device-profile">Device profile</span>

**profile** chooses how buffers are placed. **auto** reads the device and decides: a CPU device gives `cpu`, a device reporting unified host memory gives `igpu`, anything else `dgpu`. On a unified-memory device the elevation buffer is host-allocated and mapped, because a copy there is a wasted pass over the only memory bus; a discrete device gets its own resident copy.

Naming a profile that the selected device cannot honour is a fatal error, not a silent fallback. Without **profile**, an unusable OpenCL stack falls back to OpenMP with a warning.

## <span id="notes">NOTES</span>

The module needs a projected location whose units are metres and stops if the location is latitude-longitude.

**maxdistance** caps the search. The default of 10 000 m is the *r.horizon* default and is usually too short for a mountain front: a ridge 40 km away can still raise the horizon by degrees.

Progress is reported through `G_percent`, so it reaches MetaMonitor (<https://github.com/YannChemin/MetaMonitor>) like any other GRASS module.

## <span id="examples">EXAMPLES</span>

A 36-direction sweep out to 60 km, in degrees:

<div id="cb2" class="sourceCode">

``` sourceCode
g.region raster=dem_90m -p
r.horizon.opencl -d elevation=dem_90m step=10 maxdistance=60000 \
    output=horizon
```

</div>

A single direction, forcing the CPU backend:

<div id="cb3" class="sourceCode">

``` sourceCode
r.horizon.opencl -c -d elevation=dem_90m direction=270 \
    maxdistance=60000 output=horizon_west
```

</div>

Check against *r.horizon* on the same region:

<div id="cb4" class="sourceCode">

``` sourceCode
r.horizon -d elevation=dem_90m step=90 maxdistance=60000 output=ref
r.horizon.opencl -d elevation=dem_90m step=90 maxdistance=60000 output=ocl
r.mapcalc "diff = ocl_090 - ref_090"
r.univar map=diff
```

</div>

## <span id="see-also">SEE ALSO</span>

*[r.horizon](r.horizon.md), [r.slope.aspect](r.slope.aspect.md), [r.sun](r.sun.md), [r.sunmask](r.sunmask.md)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [r.horizon.opencl source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/r.horizon.opencl) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/r.horizon.opencl))

Accessed: Monday Dec 07 13:15:13 2026

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
