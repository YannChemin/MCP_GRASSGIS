<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.compress*** - Compresses and decompresses raster maps.

## KEYWORDS

[raster](raster.html), [map management](topic_map_management.html), [compression](keywords.html#compression)

## SYNOPSIS

<div id="name">

**r.compress**  

</div>

**r.compress --help**  

<div id="synopsis">

**r.compress** \[-**upg**\] **map**=*name*\[,*name*,...\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-u**  
Uncompress the map

**-p**  
Print compression information and data type of input map(s)

**-g**  
Print compression information in shell script style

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

**map**=*name\[,*name*,...\]* **\[required\]**  
Name of existing raster map(s)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#terminology" class="toc">TERMINOLOGY</a>
  - <a href="#overview-of-available-compression-algorithms" class="toc">OVERVIEW OF AVAILABLE COMPRESSION ALGORITHMS</a>
  - <a href="#compression-algorithm-details" class="toc">COMPRESSION ALGORITHM DETAILS</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#compression-method-number-scheme" class="toc">Compression method number scheme</a>
  - <a href="#formats" class="toc">Formats</a>
  - <a href="#zlib-compression-levels" class="toc">ZLIB compression levels</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#printing-of-current-compression-state" class="toc">Printing of current compression state</a>
  - <a href="#uncompressing-and-compressing" class="toc">Uncompressing and compressing</a>
  - <a href="#selecting-the-compression-method" class="toc">Selecting the compression method</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.compress* can be used to compress or decompress raster maps. Additionally, it prints information about the compression method and data type of the input raster map(s).

All raster maps (those imported for the first time and those newly generated) are compressed by default using the ZSTD compression method if available, otherwise ZLIB compression is used (see below). Related no data files (i.e.: NULL files), if present, are compressed by default unless a specific environment variable is set to explicitly disable NULL file compression (`GRASS_COMPRESS_NULLS`, see below).

During compression or re-compression, *r.compress* compresses raster maps using the method specified by means of the environment variable `GRASS_COMPRESSOR`. The default compression method is ZSTD if available, otherwise ZLIB's "deflate" algorithm (LZ77-based). Raster maps that contain very little information (such as boundary, geology, soils and land use maps) can be greatly reduced in size. Some raster maps are shrunk to roughly 1% of their original sizes. All newly generated raster maps are automatically stored as compressed data with varying methods depending on the raster format (i.e., CELL: integer; FCELL: single precision; DCELL: double precision; see below). All GRASS modules are able to read both compressed and uncompressed raster maps.

Raster maps that are already compressed might be compressed again, either by setting a different method with `GRASS_COMPRESSOR` (supported methods: RLE, ZLIB, LZ4, BZIP2, ZSTD) or, for the case of ZLIB compression, by changing the compression level with the environment variable `GRASS_ZLIB_LEVEL`.

Compressed raster maps may be decompressed using *r.compress* with the **-u** flag. If a raster map was already decompressed and the **-u** flag is set, the module simply informs the user that the map is already decompressed and exits.

Information about the compression method and data type of the input raster map(s) can be printed in shell style with the **-g** flag. In this case, the module prints to `stdout` one line per input map with the fields "input map name", "data type", "name of data compression method", "NULL file compression" separated by the pipe character. NULL file compression is indicated with "YES" or "NO".

### <span id="terminology">TERMINOLOGY</span>

- INTEGER map (CELL data type): a raster map of INTEGER type (whole numbers only)
- FLOAT map (FCELL data type): a raster map of FLOAT type (4 bytes, 7-9 digits precision)
- DOUBLE map (DCELL data type): a raster map of DOUBLE type (8 bytes, 15-17 digits precision)
- NULL: represents "no data" in raster maps; to be distinguished from 0 (zero) data value

### <span id="overview-of-available-compression-algorithms">OVERVIEW OF AVAILABLE COMPRESSION ALGORITHMS</span>

The following compression methods are available (set by `export GRASS_COMPRESSOR=`*`method`*):

- `NONE` (uncompressed)
- `RLE` (generic Run-Length Encoding of single bytes; deprecated)
- `ZLIB` (DEFLATE, good speed and compression)
  - with zlib compression levels (`export GRASS_ZLIB_LEVEL=X`): -1..9 (-1 is default which corresponds to ZLIB level 6)
  - note: `export GRASS_ZLIB_LEVEL=0` is equal to copying the data as-is from source to destination
- `LZ4` (fastest, low compression)
- `BZIP2` (slowest, high compression)
- `ZSTD` (compared to ZLIB, faster and higher compression, much faster decompression - **default compression**)

Important: the NULL file compression can be turned off with `export GRASS_COMPRESS_NULLS=0`. Raster maps with NULL file compression can only be opened with GRASS GIS 7.2.0 or later. NULL file compression for a particular raster map can be managed with **r.null -z**. The NULL file compression is using the LZ4 method as being the best compromise between speed and compression rate.

### <span id="compression-algorithm-details">COMPRESSION ALGORITHM DETAILS</span>

All GRASS raster map types are by default ZSTD compressed if available, otherwise ZLIB compressed. Through the environment variable `GRASS_COMPRESSOR` the compression method can be set to RLE, ZLIB, LZ4, BZIP2, or ZSTD.

Integer (CELL type) raster maps can be compressed with RLE if the environment variable `GRASS_COMPRESSOR` exists and is set to RLE. However, this is not recommended.

Floating point (FCELL, DCELL) raster maps never use RLE compression; they are either compressed with ZLIB, LZ4, BZIP2, ZSTD or are uncompressed.

**RLE**  
**DEPRECATED** Run-Length Encoding, poor compression ratio but fast. It is kept for backwards compatibility to read raster maps created with GRASS 6. It is only used for raster maps of type CELL. FCELL and DCELL maps are never and have never been compressed with RLE.

**ZLIB**  
ZLIB's deflate is the default compression method for all raster maps, if ZSTD is not available. GRASS 8 uses by default 1 as ZLIB compression level which is the best compromise between speed and compression ratio, also when compared to other available compression methods. Valid levels are in the range \[1, 9\] and can be set with the environment variable `GRASS_ZLIB_LEVEL`.

**LZ4**  
LZ4 is a very fast compression method, about as fast as no compression. Decompression is also very fast. The compression ratio is generally higher than for RLE but worse than for ZLIB. LZ4 is recommended if disk space is not a limiting factor.

**BZIP2**  
BZIP2 can provide compression ratios much higher than the other methods, but only for large raster maps (\> 10000 columns). For large raster maps, disk space consumption can be reduced by 30 - 50% when using BZIP2 instead of ZLIB's deflate. BZIP2 is the slowest compression and decompression method. However, if reading from / writing to a storage device is the limiting factor, BZIP2 compression can speed up raster map processing. Be aware that for smaller raster maps, BZIP2 compression ratio can be worse than other compression methods.

**ZSTD**  
ZSTD (Zstandard) provides compression ratios higher than ZLIB but lower than BZIP2 (for large data). ZSTD compresses up to 4x faster than ZLIB, and usually decompresses 6x faster than ZLIB. ZSTD is the default compression method if available.

## <span id="notes">NOTES</span>

### <span id="compression-method-number-scheme">Compression method number scheme</span>

The used compression method is encoded with numbers. In the internal `cellhd` file, the value for "compressed" is 1 for RLE, 2 for ZLIB, 3 for LZ4, 4 for BZIP2, and 5 for ZSTD.

Obviously, decompression is controlled by the raster map's compression, not by the environment variable.

### <span id="formats">Formats</span>

Conceptually, a raster data file consists of rows of cells, with each row containing the same number of cells. A cell consists of one or more bytes. For CELL maps, the number of bytes per cell depends on the category values stored in the cell. Category values in the range 0-255 require 1 byte per cell, while category values in the range 256-65535 require 2 bytes, and category values in the range above 65535 require 3 (or more) bytes per cell.

FCELL maps always have 4 bytes per cell and DCELL maps always have 8 bytes per cell.

Since GRASS GIS 7.0.0, the default compression method for Integer (CELL) raster maps is ZLIB and no longer RLE.

### <span id="zlib-compression-levels">ZLIB compression levels</span>

If the environment variable `GRASS_ZLIB_LEVEL` exists and its value can be parsed as an integer, it determines the compression level used when newly generated raster maps are compressed using ZLIB compression. This applies to all raster map types (CELL, FCELL, DCELL).

If the variable does not exist, or the value cannot be parsed as an integer, ZLIB's compression level 1 will be used.

## <span id="examples">EXAMPLES</span>

*r.compress* works only on raster maps in the current mapset. With the North Carolina sample dataset, make a copy of the `elevation` map in the current mapset first:

<div class="code">

    g.copy raster=elevation,elevation_copy

</div>

### <span id="printing-of-current-compression-state">Printing of current compression state</span>

Print the compression method and the data type of the map with **-p**:

<div class="code">

    r.compress -p map=elevation_copy

</div>

<div class="code">

    <elevation_copy> is compressed (method 2: ZLIB). Data type: FCELL
    <elevation_copy> has an uncompressed NULL file

</div>

### <span id="uncompressing-and-compressing">Uncompressing and compressing</span>

Uncompress the map with **-u** and print its state again:

<div class="code">

    r.compress -u map=elevation_copy
    r.compress -p map=elevation_copy

</div>

<div class="code">

    <elevation_copy> is uncompressed (method 0: NONE). Data type: FCELL
    <elevation_copy> has a compressed NULL file

</div>

The NULL file is written again with the map and is compressed unless `GRASS_COMPRESS_NULLS=0` is set. Without `GRASS_COMPRESSOR`, *r.compress* uses the default method (ZSTD if available):

<div class="code">

    r.compress map=elevation_copy
    r.compress -p map=elevation_copy

</div>

<div class="code">

    <elevation_copy> is compressed (method 5: ZSTD). Data type: FCELL
    <elevation_copy> has a compressed NULL file

</div>

### <span id="selecting-the-compression-method">Selecting the compression method</span>

Set `GRASS_COMPRESSOR` to use another method, here only for one command:

<div class="code">

    GRASS_COMPRESSOR=ZLIB r.compress map=elevation_copy
    r.compress -p map=elevation_copy

</div>

<div class="code">

    <elevation_copy> is compressed (method 2: ZLIB). Data type: FCELL
    <elevation_copy> has a compressed NULL file

</div>

When `GRASS_COMPRESSOR` is set in the environment of the tools, they write raster maps with that method, for example after `export GRASS_COMPRESSOR=ZLIB`.

## <span id="see-also">SEE ALSO</span>

*[r.info](r.info.html), [r.null](r.null.html), [r.support](r.support.html)*

Compression algorithms: [bzip2](http://www.bzip.org/), [LZ4](https://lz4.org/), [zlib](https://zlib.net/), [zstd](https://facebook.github.io/zstd)

## <span id="authors">AUTHORS</span>

James Westervelt and Michael Shapiro, U.S. Army Construction Engineering Research Laboratory

Markus Metz

## SOURCE CODE

Available at: [r.compress source code](https://github.com/OSGeo/grass/tree/main/raster/r.compress) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.compress))

Latest change: Saturday Nov 28 08:25:39 2026 in commit: c1721d665b39371907799cd702837617a4b106bc

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
