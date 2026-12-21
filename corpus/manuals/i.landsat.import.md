<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.landsat.import*** - Imports Landsat satellite data downloaded using i.landsat.download.

## KEYWORDS

[imagery](imagery.html), [satellite](topic_satellite.html), [Landsat](keywords.html#Landsat), [import](keywords.html#import)

## SYNOPSIS

<div id="name">

**i.landsat.import**  

</div>

**i.landsat.import --help**  

<div id="synopsis">

**i.landsat.import** \[-**rlop**\] **input**=*name* \[**unzip_dir**=*name*\] \[**pattern**=*string*\] \[**pattern_file**=*string*\] \[**extent**=*string*\] \[**resample**=*string*\] \[**memory**=*integer*\] \[**register_output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Reproject raster data using r.import if needed

**-l**  
Link raster data instead of importing

**-o**  
Override projection check (use current location's projection)

**-p**  
Print raster data to be imported and exit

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
Name of input directory with downloaded Landsat data

**unzip_dir**=*name*  
Name of directory into which Landsat zip-files are extracted (default=input)

**pattern**=*string*  
Band name pattern to import

**pattern_file**=*string*  
File name pattern to import

**extent**=*string*  
Output raster map extent

Options: *input, region*

Default: *input*

**input**: extent of input map

**region**: extent of current region

**resample**=*string*  
Resampling method to use for reprojection

Options: *nearest, bilinear, bicubic, lanczos, bilinear_f, bicubic_f, lanczos_f*

Default: *nearest*

**nearest**: nearest neighbor

**bilinear**: bilinear interpolation

**bicubic**: bicubic interpolation

**lanczos**: lanczos filter

**bilinear_f**: bilinear interpolation with fallback

**bicubic_f**: bicubic interpolation with fallback

**lanczos_f**: lanczos filter with fallback

**memory**=*integer*  
Maximum memory to be used (in MB)

Cache size for raster rows

Default: *300*

**register_output**=*name*  
Name for output file to use with t.register

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#list-landsat-bands-to-import" class="toc">List Landsat bands to import</a>
  - <a href="#import-landsat-data" class="toc">Import Landsat data</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The *i.landsat.import* module allows importing Landsat 5, 7 and 8 products downloaded by the *[i.landsat.download](i.landsat.download.html)* module.

By default *i.landsat.import* imports all Landsat bands within the scene files found in the **input** directory. The number of scene files can be optionally reduced with the **pattern_file** option. In this option, a regular expression for filtering the file names can be given, e.g. '229083' for importing only scenes from path 229 and row 083.

By default *i.landsat.import* imports the full scene. Optionally, the import can be reduced to the computational region extent with **extent=region**.

Note that in case that the spatial reference system of the input data differs from that of the GRASS GIS target location, the input data will be reprojected internally by means of *[r.import](https://grass.osgeo.org/grass-stable/manuals/r.import.html)*. To speed up this process, a higher than default value can be specified for the **memory** option.

If the user wants to ignore an insignificant mismatch in the spatial reference system, the projection check can be suppressed with the **-o** flag and data will be imported directly.

Alternatively, input data can be linked by means of *[r.external](https://grass.osgeo.org/grass-stable/manuals/r.external.html)* using **-l** flag. Note that linking data requires that Landsat input data and GRASS location have the same spatial reference system (e.g., the same UTM zone). Take into account that USGS provides all Landsat products in UTM north zones whether they belong to North or South Hemisphere.

The number of Landsat bands to be imported can be optionally reduced by the **pattern** option. Below an overview of Landsat 5 TM, 7 ETM and 8 OLI band's spatial resolution:

| Spatial resolution \[m\] | L5 Bands               | L7 Bands               | L8 Bands                       |
|--------------------------|------------------------|------------------------|--------------------------------|
| 15                       | --                     | B8                     | B8                             |
| 30                       | B1, B2, B3, B4, B5, B7 | B1, B2, B3, B4, B5, B7 | B1, B2, B3, B4, B5, B6, B7, B9 |
| 60                       | --                     | B6                     | --                             |
| 100                      | --                     | --                     | B10, B11                       |
| 120                      | B6                     | --                     | --                             |

Note that while the original resolution of band 6 in Landsat 5 TM and Landsat 7 ETM is 120 and 60 m respectively, they are provided with a resampled resolution of 30 m. For further details about bands wavelength and scene size, visit the <a href="https://www.usgs.gov/faqs/what-are-band-designations-landsat-satellites?qt-news_science_products=0#qt-news_science_products" target="_blank">band designations</a> page at USGS website.

The file naming convention for Landsat scenes is found [here](https://www.usgs.gov/faqs/what-naming-convention-landsat-collections-level-1-scenes).

With the **register_output** option *i.landsat.import* allows to create a text file that can be used to register imported imagery data into a space-time raster dateset (STRDS) by means of *[t.register](https://grass.osgeo.org/grass-stable/manuals/t.register.html)*. A register file typically contains 2 or 3 columns with the map name and start time or the map name plus start and end time in the case of interval time type. Landsat data is considered to be of *instance* time type, i.e., we only have one point in time. Hence, the output register file will contain the map name and start time separated by `|` when using GRASS GIS stable version. In the case of GRASS GIS development version which supports the band reference concept (see *[i.band.library](https://grass.osgeo.org/grass-devel/manuals/i.band.library.html)* module for details), the output register file is extended by a third column containing the band reference information, see the examples below.

## <span id="examples">EXAMPLES</span>

### <span id="list-landsat-bands-to-import">List Landsat bands to import</span>

At first, print the list of raster files to be imported by **-p**. For each file also projection match with current location is printed including detected input data EPSG code:

<div class="code">

    i.landsat.import -p input=data

</div>

### <span id="import-landsat-data">Import Landsat data</span>

Limit import to only 4th and 5th bands:

<div class="code">

    i.landsat.import input=data pattern='B(4|5)'

</div>

Limit import to all bands with 30m resolution:

<div class="code">

    i.landsat.import input=data pattern='B(1|2|3|4|5|6|7|9)'

</div>

Link Landsat data:

<div class="code">

    i.landsat.import -l input=data

</div>

Link data from specific path and row while ignoring projection check

<div class="code">

    i.landsat.import -l -o input=data pattern_file='229083'

</div>

Limit import to bands 4 and 5 for path 229 and row 083 in 2019

<div class="code">

    i.landsat.import input=data pattern_file='229083_2019' pattern='B(4|5)'

</div>

Limit import to optical, NIR, thermal and QA_PIXEL using a regular expression (Landsat-8):

<div class="code">

    i.landsat.import input=data pattern='(B(2|3|4|5|6|7|8|10|11)|QA_PIXEL)'

</div>

Limit import to bands 4 and 5 for path 229 and row 083 in 2019 and get a txt file to use in *t.register*

<div class="code">

    i.landsat.import input=data pattern_file='229083_2019' pattern='B(4|5)' \
        register_output=t_register.txt

    # create a STRDS and register imported data
    t.create output=landsat_ts title="Landsat 8 time series" \
        description="Landsat 8 data, path-row 229-83, year 2020"
    t.register input=landsat_ts file=t_register.txt

</div>

## <span id="see-also">SEE ALSO</span>

*[Overview of i.landsat tools](i.landsat.html)*

*[i.landsat.download](i.landsat.download.html), [i.landsat.qa](i.landsat.qa.html), [i.landsat.toar](https://grass.osgeo.org/grass-stable/manuals/i.landsat.toar.html), [i.landsat8.swlst](https://grass.osgeo.org/grass-stable/manuals/addons/i.landsat8.swlst.html), [r.import](https://grass.osgeo.org/grass-stable/manuals/r.import.html), [r.external](https://grass.osgeo.org/grass-stable/manuals/r.external.html)*

## <span id="author">AUTHOR</span>

<a href="https://veroandreo.gitlab.io/" target="_blank">Veronica Andreo</a>, CONICET, Argentina.

## SOURCE CODE

Available at: [i.landsat.import source code](https://github.com/OSGeo/grass-addons/tree/imagery/i.landsat/i.landsat.import) ([history](https://github.com/OSGeo/grass-addons/commits/imagery/i.landsat/i.landsat.import))

Latest change: Tuesday Jan 06 21:39:11 2026 in commit: 22f101f1686a37f902e9631c79a905d905c66bf2

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
