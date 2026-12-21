<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hyper.export*** - Export 3D hyperspectral raster map as multi-band GeoTIFF, HDF5, Zarr, or native .ihyper gzip archive.

## KEYWORDS

[raster3d](raster3d.html), [export](topic_export.html), [output](keywords.html#output), [voxel](keywords.html#voxel)

## SYNOPSIS

<div id="name">

**i.hyper.export**  

</div>

**i.hyper.export --help**  

<div id="synopsis">

**i.hyper.export** \[-**c**\] **input**=*name* **output**=*name* \[**format**=*string*\] \[**chunks**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Include existing related composites in .ihyper export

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
Input 3D raster map

**output**=*name* **\[required\]**  
Output file name

**format**=*string*  
Export format

Options: *gtiff, ihyper, h5, zarr*

Default: *ihyper*

**chunks**=*string*  
Chunk sizes in band,row,col order (first value is the spectral axis; used only for h5 and zarr, 0 = automatic)

Default: *0,0,0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#functionality" class="toc">FUNCTIONALITY</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#options" class="toc">OPTIONS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#output" class="toc">OUTPUT</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.hyper.export* exports a hyperspectral 3D raster map (`raster_3d`) from GRASS to an external file. By default, the module writes a native `.ihyper` gzip archive. It also supports export to **compressed multi-band GeoTIFF**, **HDF5**, or **Zarr**.

The export process converts the 3D raster map into 2D raster slices using `r3.to.rast`, creates a temporary imagery group, and writes all bands into a single multi-band GeoTIFF file with `r.out.gdal`. All temporary rasters and groups are automatically removed after export.

*i.hyper.export* can also write a native `.ihyper` gzip archive for exact transfer of a hyperspectral `raster_3d` (inspired by `r.pack`). This stores the full map in native GRASS form together with `hyper.json`; related composites can be included optionally, but are not exported by default. HDF5 and Zarr exports write the cube in `(band,row,col)` order, where the first axis is the spectral axis.

## <span id="functionality">FUNCTIONALITY</span>

- Exports the complete hyperspectral 3D raster map as a single multi-band GeoTIFF, HDF5 cube, Zarr cube, or native `.ihyper` archive.
- Preserves the spectral band order and spatial alignment of the input map.
- Uses **DEFLATE** compression with **PREDICTOR=3** for efficient floating-point storage.
- Handles null values as `-9999`.
- Automatically sets the computational region to match the input 3D raster map.

## <span id="notes">NOTES</span>

- Native `.ihyper` export stores the complete `grid3` map directory together with `hyper.json`.
- All intermediate rasters and imagery groups are temporary and removed automatically after export.
- The exported GeoTIFF keeps spatial georeferencing and embeds hyperspectral dataset metadata together with per-band wavelength, FWHM, and validity metadata from `hyper.json`.
- HDF5 and Zarr exports store the full hyperspectral cube in `(band,row,col)` order and include both the full `hyper.json` metadata payload and spatial metadata needed to interpret the cube.
- The output file can be opened in software such as QGIS, ENVI, or Python libraries (`rasterio`, `gdal`, `h5py`, `zarr`).
- Existing related composites can be included in `.ihyper` export optionally with the `-c` flag.

## <span id="options">OPTIONS</span>

- `input` – Input 3D raster map (required).
- `output` – Output file name (required). Example: `output=prisma_3d.ihyper`.
- `format` – Export format: `ihyper` (default), `gtiff`, `h5`, or `zarr`.
- `chunks` – Chunk sizes in `band,row,col` order. The first value is the spectral axis. This option is shown for all formats but used only for `h5` and `zarr`. Use `0,0,0` for automatic chunk sizes.

## <span id="examples">EXAMPLES</span>

<div class="code">

    # Example 1: Export PRISMA 3D raster map to native .ihyper archive (default)
    i.hyper.export input=prisma@PERMANENT \
                   output=/data/prisma_3d.ihyper

</div>

<div class="code">

    # Export native hyperspectral archive
    i.hyper.export input=p2ld \
                   output=/data/hyperspectral_data.ihyper \
                   format=ihyper

    # Export native hyperspectral archive and include existing composites
    i.hyper.export input=p2ld \
                   output=/data/hyperspectral_data.ihyper \
                   format=ihyper -c

    # Export as HDF5 cube with explicit chunk sizes in band,row,col order
    i.hyper.export input=p2ld \
                   output=/data/hyperspectral_data.h5 \
                   format=h5 \
                   chunks=8,256,256

    # Export as Zarr cube with automatic chunk sizes
    i.hyper.export input=p2ld \
                   output=/data/hyperspectral_data.zarr \
                   format=zarr \
                   chunks=0,0,0

</div>

## <span id="output">OUTPUT</span>

The output is a native `.ihyper` archive by default, or a **multi-band GeoTIFF**, **HDF5**, or **Zarr** dataset when `format=` is set explicitly. GeoTIFF uses compression (**DEFLATE** + **PREDICTOR=3**) and stores per-band hyperspectral metadata. HDF5 and Zarr store the full cube in `(band,row,col)` order together with embedded metadata.

## <span id="see-also">SEE ALSO</span>

[i.hyper.import](i.hyper.import.html), [i.hyper.preproc](i.hyper.preproc.html), [i.hyper.metadata](i.hyper.metadata.html), [i.hyper.explore](i.hyper.explore.html), [r.pack](https://grass.osgeo.org/grass-stable/manuals/r.pack.html)

## <span id="authors">AUTHORS</span>

Alen Mangafić and Tomaž Žagar, Geodetic Institute of Slovenia

## SOURCE CODE

Available at: [i.hyper.export source code](https://github.com/OSGeo/grass-addons/tree/imagery/i.hyper/i.hyper.export) ([history](https://github.com/OSGeo/grass-addons/commits/imagery/i.hyper/i.hyper.export))

Latest change: Wednesday Sep 16 14:49:52 2026 in commit: 9b0a4cb558447a91cfe9f598fe6f0f1a20013b93

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
