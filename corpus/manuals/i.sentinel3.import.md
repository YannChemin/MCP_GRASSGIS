<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.sentinel3.import*** - Import and pre-process Sentinel-3 data from the Copernicus program

## KEYWORDS

[imagery](imagery.html), [satellite](topic_satellite.html), [Sentinel](keywords.html#Sentinel), [import](keywords.html#import), [optical](keywords.html#optical), [thermal](keywords.html#thermal)

## SYNOPSIS

<div id="name">

**i.sentinel3.import**  

</div>

**i.sentinel3.import --help**  

<div id="synopsis">

**i.sentinel3.import** \[-**cdenjkopr**\] **input**=*string*\[,*string*,...\] **product_type**=*string* **bands**=*string*\[,*string*,...\] \[**ancillary_bands**=*string*\[,*string*,...\]\] \[**flag_bands**=*string*\[,*string*,...\]\] \[**basename**=*string*\] \[**register_output**=*name*\] \[**metadata**=*name*\] \[**maximum_solar_angle**=*float*\] \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Import LST in degree celsius (default is kelvin)

**-d**  
Import data with decimals as double precision

**-e**  
Import also elevation from the geolocation of the product

**-n**  
Import data at native resolution of the bands (default is use current region)

**-j**  
Write metadata json for each band to LOCATION/MAPSET/cell_misc/BAND/description.json

**-k**  
Keep original cell values during interpolation (see: r.fill.stats)

**-o**  
Process oblique view (default is nadir)

**-p**  
Print names of the maps that would be imported and exit

**-r**  
Rescale radiance bands to reflectance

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

**input**=*string\[,*string*,...\]* **\[required\]**  
Sentinel-3 input data

Either a (commaseparated list of) path(s) to Sentinel-3 zip files or a textfile with such paths (one per row)

**product_type**=*string* **\[required\]**  
Sentinel-3 product type to import (currently, only S3SL1RBT and S3SL2LST are supported)

Options: *S3SL1RBT, S3SL2LST*

Default: *S3SL2LST*

**bands**=*string\[,*string*,...\]* **\[required\]**  
Data bands to import (e.g. LST, default is all available)

Default: *all*

**ancillary_bands**=*string\[,*string*,...\]*  
Ancillary data bands to import (e.g. biome, default is None, use "all" to import all available)

**flag_bands**=*string\[,*string*,...\]*  
Quality flag bands to import (e.g. bayes_in, default is None, use "all" to import all available)

**basename**=*string*  
Basename used as prefix for map names (default is derived from the input file(s))

**register_output**=*name*  
Name for output file to use with t.register

**metadata**=*name*  
Name of directory into which Sentinel metadata json dumps are saved

**maximum_solar_angle**=*float*  
Import only pixels where solar angle is lower than the given maximum

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#print-maps-to-be-imported" class="toc">Print maps to be imported</a>
  - <a href="#metadata-storage" class="toc">Metadata storage</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#import-sentinel-3-data" class="toc">Import Sentinel-3 data</a>
  - <a href="#register-imported-sentinel-3-data-into-strds" class="toc">Register imported Sentinel-3 data into STRDS</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

The *i.sentinel3.import* module allows importing [Copernicus Sentinel-3 products](https://sentinels.copernicus.eu/web/sentinel/missions/sentinel-3).

The Sentinel-3 product types are provided in different formats. Not all of them are currently directly supported by GDAL. Some, like the SLSTR products, consist of several netCDF4 files, where geometry and image information are stored in different files. Therefore, a GRASS specific import routine has been implemented for those formats. This routine imports the data pixel-wise after transforming the coordinates from WGS84 into the projection of the current project. *[r.in.xyz](https://grass.osgeo.org/grass-stable/manuals/r.in.xyz.html)* is then used to read the values into a raster map. Thus, *the user has to set the computational region extent to import the data of interest*. The resolution is set from the resolution of the input bands and cells are aligned to the cells of the current region.

Currently, only import of the following **product_type**s is implemented:

- S3SL1RBT: SL_1_RBT\_\_ products from Sentinel-3 SLSTR
- S3SL2LST: SL_2_LST\_\_ products from Sentinel-3 SLSTR

All Sentinel-3 scene files provided in the **input** option are mosaicked into one resulting granule with one map for each imported band. The **input** option accepts either one or many path(s) to Sentinel-3 archives (.zip) separated by comma or a text file with one Sentinel-3 archive per row. The module is designed to produce temporally non-overlapping mosaics along the tracks of the satellite. Input should therefore not mix data from different tracks, sensing periods, or missions (Sentinel-3A / Sentinel-3B). Scenes from different relative orbits cannot be merged and result in an error. The module gives a warning if scenes differ in other track properties (e.g. cycle or mission).

Users can provide a custom **basename**, to which band names are appended. Otherwise, the basename is constructed from the input scenes following the Sentinel-3 file naming convention. Here, the frame id is stripped from the resulting basename, the start of sensing time is set to the start of sensing time of the first input scene and the end of sensing time is set to the end of the last input scene.

Ancillary data and quality flag data can be imported as well using the **ancillary_bands** and **flag_bands** options. Here, the user has to specify the product specific band names or *all* to import all available bands of the given of the given product type and processing baseline. Quality flags are imported as categorical maps with the flag meanings as category labels. The same applies to categorical ancillary bands like *biome*, whose class codes differ between processing baselines. The *elevation* of the pixels from the geolocation of the product (available for both product types) can be imported with the **-e** flag.

The available bands depend on the processing baseline of a product. For example, baseline 005 provides *counter_water* instead of *probability_cloud_dual*, *probability_cloud_single* and (RBT only) *bayes*, and adds the *LST_uncertainty\_\** components as LST ancillary bands. In baseline 003, the RBT band F1 is provided on the 1 km grid (*F1_BT_in* instead of *F1_BT_fn*). Bands that are not available in a product are skipped, with a warning if the band was requested by name and only reported in verbose mode if it was requested with *all*. The **-p** flag lists the bands that may be available. Scenes that provide different bands (e.g. because of different processing baselines) cannot be merged and result in an error. The module has been tested with processing baselines 003, 004 and 005 and gives a warning for other (or undetectable) baselines.

For each imported band both scene and band specific metadata are written into the map history (*[r.support](https://grass.osgeo.org/grass-stable/manuals/r.support.html)*). Also, sensing time is written into the timestamp of the map. After import, the metadata can be retrieved with *r.info -e*.

*i.sentinel3.import* imports the selected bands with the resolution and extent of the current region (except for the solar bands), unless the **-n** flag is used to import bands with their native resolution (usually 500m or 1000m).

Pixels flagged as invalid in the product are not imported. Missing pixels are interpolated with *[r.fill.stats](https://grass.osgeo.org/grass-stable/manuals/r.fill.stats.html)*, which smooths the data unless the **-k** flag is used to keep the original values.

With the **-r** flag, radiance bands are rescaled to reflectance (this requires the solar angle bands, which are imported as well). The **maximum_solar_angle** option limits the import to pixels with a solar zenith angle lower than the given value. Both are only available for product type S3SL1RBT.

With the **-c** flag, the land surface temperature (*LST*) is imported in degree celsius instead of kelvin. The *LST_uncertainty* is a temperature difference, which has the same values in kelvin and degree celsius, so only its unit is set accordingly.

By default the nadir view is processed. With the **-o** flag the oblique view is processed instead (only available for product type S3SL1RBT).

## <span id="notes">NOTES</span>

*i.sentinel3.import* does ONLY support projected coordinate systems and assumes map units to be meter.

By means of the **register_output** option *i.sentinel3.import* allows creating a file which can be used to register imported imagery data into a space-time raster dataset (STRDS) with *[t.register](https://grass.osgeo.org/grass-stable/manuals/t.register.html)*. See examples below.

### <span id="print-maps-to-be-imported">Print maps to be imported</span>

With the **-p** flag the names of the maps that would be imported are printed and the module exits without importing anything. This can be used to check the result of a given combination of options, before importing large amounts of data.

### <span id="metadata-storage">Metadata storage</span>

By using the **-j** flag the band metadata are additionally stored in JSON format (in the current mapset under `cell_misc`).

## <span id="examples">EXAMPLES</span>

### <span id="import-sentinel-3-data">Import Sentinel-3 data</span>

Import all Sentinel-3B RBT data of a given start date and track found in the `data` directory, store metadata as JSON files within the GRASS database directory, keep pixel values during interpolation (no smoothing), import bands at native resolution and rescale radiance bands to reflectance:

<div class="code">

    i.sentinel3.import -k -n -r -j \
        input="$(find data/ -iname "S3B*RBT*____20240129*_089_094_*.zip" | tr '\n' ',' | sed 's/,$/\n/')" \
        product_type=S3SL1RBT register_output=data/reg.txt nprocs=8 --v --o

    # register imported data into existing STRDS
    t.register input=Sentinel_3 file=data/reg.txt

</div>

### <span id="register-imported-sentinel-3-data-into-strds">Register imported Sentinel-3 data into STRDS</span>

<div class="code">

    i.sentinel3.import -k -n -c -j \
        input="$(find data/ -iname "S3B*LST*____20240129*_089_094_*.zip" | tr '\n' ',' | sed 's/,$/\n/')" \
        product_type=S3SL2LST register_output=data/reg.txt nprocs=8 --v --o

    # register imported data into existing STRDS
    t.register input=Sentinel_3_LST file=data/reg.txt

</div>

A register file contains the following columns, separated by `|`: imported raster map name, start and end timestamp as well as the semantic label, see the example below:

<div class="code">

    S3B_SL_2_LST_20240129205026_20240129205326_089_094_ESA_O_NT_004_LST@PERMANENT|2024-01-29 20:50:26|2024-01-29 20:53:26|S3_LST
    S3B_SL_2_LST_20240129205026_20240129205326_089_094_ESA_O_NT_004_LST_uncertainty@PERMANENT|2024-01-29 20:50:26|2024-01-29 20:53:26|S3_LST_uncertainty

</div>

## <span id="requirements">REQUIREMENTS</span>

The following Python libraries are required:

- GDAL (install through system software management)
- numpy
- netcdf4
- cf-units (for unit conversion)

## <span id="see-also">SEE ALSO</span>

*[Overview of i.sentinel toolset](i.sentinel.html)*

*[i.sentinel.download](i.sentinel.download.html), [r.fill.stats](https://grass.osgeo.org/grass-stable/manuals/r.fill.stats.html), [r.in.xyz](https://grass.osgeo.org/grass-stable/manuals/r.in.xyz.html), [t.register](https://grass.osgeo.org/grass-stable/manuals/t.register.html)*

## <span id="authors">AUTHORS</span>

Stefan Blumentrath, Norway

## SOURCE CODE

Available at: [i.sentinel3.import source code](https://github.com/OSGeo/grass-addons/tree/imagery/i.sentinel/i.sentinel3.import) ([history](https://github.com/OSGeo/grass-addons/commits/imagery/i.sentinel/i.sentinel3.import))

Latest change: Thursday Nov 26 15:45:05 2026 in commit: 1e97369e000dc440840433de4521306c73108600

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
