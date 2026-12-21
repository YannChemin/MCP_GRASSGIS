<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.buildvrt.gdal*** - Build GDAL Virtual Rasters (VRT) over GRASS GIS raster maps

## KEYWORDS

[raster](raster.html), [virtual](topic_virtual.html), [gdal](keywords.html#gdal), [patch](keywords.html#patch)

## SYNOPSIS

<div id="name">

**r.buildvrt.gdal**  

</div>

**r.buildvrt.gdal --help**  

<div id="synopsis">

**r.buildvrt.gdal** \[-**mr**\] \[**input**=*name*\[,*name*,...\]\] \[**file**=*name*\] \[**vrt_directory**=*name*\] **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-m**  
Read data range from metadata

WARNING: metadata are sometimes approximations with wrong data range

**-r**  
Create fast link without data range

WARNING: some modules do not work correctly without known data range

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

**input**=*name\[,*name*,...\]*  
Name of input raster map(s)

**file**=*name*  
Name of input file

**vrt_directory**=*name*  
Directory to store GDAL VRT files in. Default is: \$GISDBASE/\$PROJECT/\$MAPSET/gdal

**output**=*name* **\[required\]**  
Name for output raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.buildvrt.gdal* builds GDAL virtual rasters over GRASS GIS raster maps and links them to the mapset with *r.external*. The module is written as a workaround for a limitation in GRASS GIS Virtual Rasters (VRT) format with GDAL-linked raster maps (through *r.external* / *r.external.out*. In that case GRASS GIS Virtual Rasters currently show performance issues. See: [\#4345](https://github.com/OSGeo/grass/issues/4345)

For the resulting maps GDAL VRT text files are created either in a directory named "gdal" in the current mapset or in a user-defined **vrt_directory**. Those files are not removed when the raster map is removed and the user is responsible for removing them when needed.

## <span id="requirements">REQUIREMENTS</span>

*r.buildvrt.gdal* uses the Python bindings for [GDAL](https://pypi.org/project/GDAL) and requires the GDAL-GRASS driver to include raster maps in native GRASS format in GDAL VRTs.

## <span id="examples">EXAMPLES</span>

<div class="code">

    # Create external example data
    regs='s,0,1000
    n,500,1500'

    eval `g.gisenv`
    external_path="${GISDBASE}/${LOCATION}/${MAPSET}/.tmp/vrt"
    mkdir -p "$external_path"
    for reg in $regs
    do
      r=$(echo $reg | cut -f1 -d",")
      s=$(echo $reg | cut -f2 -d",")
      n=$(echo $reg | cut -f3 -d",")

      g.region -g n=$n s=$s w=0 e=1000 res=1
      r.external.out format=GTiff options="compress=LZW,PREDICTOR=3" \
        directory="$external_path"
      r.mapcalc --o --v expression="${r}_${s}_gtiff_ntfs=float(x()*y())"
    done

    # Run performance tests
    g.region -g n=1500 s=0 w=0 e=1000 res=1
    format_type=gtiff_ntfs
    rmaps=$(g.list type=raster pattern="*_*_${format_type}", sep=",")

    # Using GRASS GIS VRT
    r.buildvrt --o --v input="$rmaps" output=vrt_${format_type}
    time r.univar map=vrt_${format_type}

    # Using GDAL VRT
    r.buildvrt.gdal --o --v input="$rmaps" output=vrt_${format_type}_gdal
    time r.univar map=vrt_${format_type}_gdal

</div>

## <span id="see-also">SEE ALSO</span>

*[r.buildvrt](https://grass.osgeo.org/grass-stable/manuals/r.buildvrt.html), [r.patch](https://grass.osgeo.org/grass-stable/manuals/r.patch.html), [r.external](https://grass.osgeo.org/grass-stable/manuals/r.external.html), [r.external.out](https://grass.osgeo.org/grass-stable/manuals/r.external.out.html)*

## <span id="authors">AUTHORS</span>

Stefan Blumentrath

## SOURCE CODE

Available at: [r.buildvrt.gdal source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.buildvrt.gdal) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.buildvrt.gdal))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
