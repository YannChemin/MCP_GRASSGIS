<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.surf.nnbathy*** - Interpolates a raster map using the nnbathy natural neighbor interpolation program.

## KEYWORDS

[vector](vector.html), [surface](topic_surface.html), [interpolation](keywords.html#interpolation), [natural](keywords.html#natural), [neighbor](keywords.html#neighbor)

## SYNOPSIS

<div id="name">

**v.surf.nnbathy**  

</div>

**v.surf.nnbathy --help**  

<div id="synopsis">

**v.surf.nnbathy** \[**input**=*name*\] \[**layer**=*string*\] \[**file**=*name*\] **output**=*name* \[**column**=*name*\] \[**where**=*sql_query*\] \[**algorithm**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*name*  
Name of input vector map

Name of input vector points map

**layer**=*string*  
Layer number

If set to 0, z coordinates are used. (3D vector only)

Default: *1*

**file**=*name*  
Containing x,y,z data as three space separated columns

**output**=*name* **\[required\]**  
Name of output raster map

**column**=*name*  
Name of the attribute column with values to be used for approximation (if layer\>0)

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

**algorithm**=*string*  
Settings

Options: *l, nn, ns*

Default: *nn*

**l**: Linear

**nn**: Sibson natural neighbor

**ns**: Non-Sibsonian natural neighbor

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.surf.nnbathy* is an interface between the external *nnbathy* utility and *GRASS*. *nnbathy* is a surface interpolation program provided with [nn](https://github.com/sakov/nn-c) - a natural neighbor interpolation library, written by Pavel Sakov.

*v.surf.nnbathy* provides 3 interpolation algorithms. According to *nn* library documentation these are: Delaunay interpolation (**alg=l**), Watson's algortithm for Sibson natural neighbor interpolation (**alg=nn**) and Belikov and Semenov's algorithm for non-Sibsonian natural neighbor interpolation (**alg=ns**). For performing the underlaying Delaunay triangulation in all cases *nnbathy* uses *triangle* software by [Jonathan Richard Shewchuk](https://people.eecs.berkeley.edu/~jrs/).

The **output** raster map is a continous surface interpolated from the **input** or **file** data.

## <span id="notes">NOTES</span>

*nnbathy*, if built with '-DNN_SERIAL' (default as of nn 1.85), is able to create a grid of virtually any size. It interpolates and writes one output point at a time only. This eliminates the necessity to hold the whole output array in memory. However, even then all the input points are still held in the memory.

1.  Requires *GRASS* 7 and *nnbathy* 1.76 or greater.
2.  Build *nnbathy* according to instructions provided with its source code and put it somewhere in your \$PATH.
3.  The output raster map extent and resolution match the region settings at which the script was started.
4.  The output raster map non-NULL area is limited to the convex hull encompassing all the non-NULL input cells.
5.  The output is double precision floating point raster map (DCELL).
6.  Natural neighbor is a an *exact* interpolation algorithm, so all non-NULL input points have their value exactly preserved in the output.
7.  There is circa 0.2 KB memory overhead per each *input* cell. However, the *output* grid can be of any size, if *nnbathy* is built with -DNN_SERIAL switch.
8.  *v.surf.nnbathy* creates 4 temporary files: ASCII x,y,z lists of the input points and output cells, and the output list converted into GRASS ASCII format. Then it makes a GRASS raster map from the latter - and only then it removes the 3 temp files, when the script terminates. Thus, at the script run time several times more disk space might be required, than the final GRASS raster map would actually occupy.

## <span id="example">EXAMPLE</span>

<div class="code">

    g.region raster=elevationelev_lid792_randpts@PERMANENT -p
    v.surf.nnbathy input=elevation_lid792_randpts@PERMANENT output=raster_map column=value
    d.rast map=raster_map

</div>

## <span id="requirements">REQUIREMENTS</span>

- [nnbathy](https://github.com/sakov/nn-c) library by Pavel Sakov

## <span id="see-also">SEE ALSO</span>

*[r.surf.nnbathy](r.surf.nnbathy.html)*

## <span id="authors">AUTHORS</span>

Adam Laza, OSGeoREL, Czech Technical University in Prague (mentor: Martin Landa) Corrected by Roberto Marzocchi, <roberto.marzocchi@gter.it>

Based on v.surf.nnbathy from GRASS 6 by:  
Hamish Bowman, Otago University, New Zealand  
Based on *r.surf.nnbathy* by Maciej Sieczka

## SOURCE CODE

Available at: [v.surf.nnbathy source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.surf.nnbathy) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.surf.nnbathy))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
