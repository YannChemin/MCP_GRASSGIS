<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.modis.import*** - Import single or multiple tiles of MODIS products using pyModis.

## KEYWORDS

[raster](raster.html), [import](topic_import.html), [MODIS](keywords.html#MODIS)

## SYNOPSIS

<div id="name">

**i.modis.import**  

</div>

**i.modis.import --help**  

<div id="synopsis">

**i.modis.import** \[-**mtqwalg**\] \[**input**=*name*\] \[**files**=*name*\] \[**method**=*resampling*\] \[**mrtpath**=*name*\] \[**spectral**=*spectral subset*\] \[**outfile**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-m**  
Create a mosaic for each date

**-t**  
Preserve temporary files (TIF and HDF mosaic)

**-q**  
Ignore the QA map layer

**-w**  
Create a text file to use with t.register

**-a**  
Append new file to existing file to use with t.register

**-l**  
List more info about the supported MODIS products

**-g**  
Print output message in shell script style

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
Full path to single HDF file

**files**=*name*  
Full path to file with list of HDF files

**method**=*resampling*  
Name of spatial resampling method

Options: *nearest, bilinear, cubic*

Default: *nearest*

**mrtpath**=*name*  
Full path to MRT directory

**spectral**=*spectral subset*  
String of the form "( 1 0 1 0 )" to choose a subset of HDF layers to import

**outfile**=*name*  
Full path to output file to use with t.register

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#default-subset-of-layers-to-import" class="toc">Default subset of layers to import</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#general-examples" class="toc">General examples</a>
  - <a href="#import-of-global-modis-ndvi-data" class="toc">Import of global MODIS NDVI data</a>
  - <a href="#example-of-a-complete-workflow" class="toc">Example of a complete workflow</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.modis.import* imports Level-3 MODIS (Moderate Resolution Imaging Spectroradiometer, flown on the two NASA spacecrafts Terra and Aqua) products into GRASS GIS.

## <span id="notes">NOTES</span>

The *i.modis* modules need the [pyModis](https://www.pymodis.org) library. Please install it beforehand.

The input file is given as a list of full paths to the MODIS HDF files, one per line. The input file(s) have to be inside the folder where the HDF files are stored.

**If *mrtpath* is not used, pyModis will use GDAL to convert HDF files to TIF (which is faster).**

The *mrtpath* option is the path to the main folder of the MODIS Reprojection Tools (MRT) binaries, i.e. the folder which contains the bin/ and the data/ folder, since these two folders are essential for obtaining a successful result.

**Warning**:

- When using the MODIS Reprojection Tools to convert HDF files, only the following projection systems are supported: Lambert Azimuthal Equal Area, Lambert Conformal Conic, Mercator, Polar Stereographic, Transverse Mercator, Universal Transverse Mercator.
- Using GDAL allows to handle all projections supported by Proj4.

NOTE: In order to work with the temporal framework of GRASS GIS the flag *w* must be set during the import with *i.modis.import*.

### <span id="default-subset-of-layers-to-import">Default subset of layers to import</span>

User-defined subset of layers can be specified by **spectral** option. If not given, default values are applied.

#### MODIS AOD - Aerosol Optical Depth

|                                                                              |          |             |
|------------------------------------------------------------------------------|----------|-------------|
| SDS layer                                                                    | Spectral | Spectral QA |
| Aerosol Optical Depth at 047 micron                                          | 0        | 0           |
| Aerosol Optical Depth at 055 micron                                          | 1        | 1           |
| AOD Uncertainty at 047 micron                                                | 0        | 0           |
| Fine-Mode Fraction for Ocean                                                 | 0        | 0           |
| Column Water Vapor in cm liquid water                                        | 0        | 0           |
| AOD QA                                                                       | 0        | 1           |
| AOD Model (Regional background model used)                                   | 0        | 0           |
| Injection Height (Smoke injection height over local surface height) Grid 5km | 0        | 0           |
| Cosine of Solar Zenith Angle                                                 | 0        | 0           |
| Cosine of View Zenith Angle                                                  | 0        | 0           |
| Relative Azimuth Angle                                                       | 0        | 0           |
| Scattering Angle                                                             | 0        | 0           |
| Glint Angle                                                                  | 0        | 0           |

## <span id="examples">EXAMPLES</span>

### <span id="general-examples">General examples</span>

Import of a single file with all the subsets (QA layers included) using GDAL:

<div class="code">

    i.modis.import input=/path/to/file

</div>

Import of files from a list with all the subsets using MRT (if mrtpath is not provided, GDAL is used):

<div class="code">

    i.modis.import files=/path/to/listfile mrtpath=/path/to/mrt

</div>

Import of files from a list as mosaics per date without QA layers using MRT:

<div class="code">

    i.modis.import -mq files=/path/to/listfile mrtpath=/path/to/mrt

</div>

Import of a single file with user-specific subset of layers using GDAL:

<div class="code">

    i.modis.import input=/path/to/file spectral="( 1 0 1 0 )"

</div>

Import of files from a list with user-specific subset of layers and without QA layer using MRT:

<div class="code">

    i.modis.import -q files=/path/to/listfile mrtpath=/path/to/mrt spectral="( 1 )"

</div>

Import of a single subset of layers (i.e.: spectral="( 1 )") from each file of a list and write an *outfile* to be used with *t.register* to assign timestamps to maps in the temporal database and register them in a spacetime dataset. This option uses GDAL:

<div class="code">

    i.modis.import -wq files=/path/to/listfile spectral="( 1 )" outfile=/path/to/list_for_tregister.csv

</div>

### <span id="import-of-global-modis-ndvi-data">Import of global MODIS NDVI data</span>

The MOD13C1 is a global NDVI/EVI 16 days map product which can be downloaded and imported as follows in a latitude-longitude GRASS GIS location:

<div class="code">

    # download the two years worth of data
    i.modis.download settings=~/.rmodis product=ndvi_terra_sixteen_5600 \
      startday=2015-01-01 endday=2016-12-31 folder=$USER/data/ndvi_MOD13C1.061
    # import band 1 = NDVI
    i.modis.import files=$USER/data/ndvi_MOD13C1.061/listfileMOD13C1.061.txt spectral="( 1 )" \
      method=bilinear outfile=$USER/data/ndvi_MOD13C1.061/list_for_tregister.csv -w
    # create empty temporal DB
    t.create type=strds temporaltype=absolute output=ndvi_16_5600m title="Global NDVI 16 days MOD13C1" \
      description="MOD13C1 Global NDVI 16 days" semantictype=mean
    # register maps within spacetime datasets (the file name is provided by
    # i.modis.import using -w flag and outfile option)
    t.register input=ndvi_16_5600m file=$USER/data/ndvi_MOD13C1.061/list_for_tregister.csv

    # verify and visualize timeline
    t.rast.list ndvi_16_5600m
    g.gui.timeline ndvi_16_5600m

</div>

### <span id="example-of-a-complete-workflow">Example of a complete workflow</span>

Download the data: MOD11A1 from 2016-12-23 to 2016-12-31, tiles h18v04,h18v05

<div class="code">

    i.modis.download settings=$HOME/SETTING product=lst_terra_eight_1000 \
     tiles=h18v04,h18v05 startday=2016-12-23 endday=2016-12-31

</div>

Import mosaics of LST Day and QC Day bands for all dates in the list of files:

<div class="code">

    i.modis.import -m files=$HOME/listfileMOD11A1.061.txt \
     spectral="( 1 1 0 0 0 0 0 0 0 0 0 0 )"

</div>

Extract and apply the mandatory QA band (for more details see [i.modis.qc](https://grass.osgeo.org/grass-stable/manuals/i.modis.qc.html)):

<div class="code">

    for map in `g.list type=raster pattern="*_QC_Day"` ; do
     i.modis.qc input=${map} output=${map}_mandatory_qa \
      productname=mod11A1 qcname=mandatory_qa_11A1
    done

    for m in `g.list rast pat=*2016*LST_Day_1km` ; do
     # get name of product and date from filenames
     i=`echo $m | cut -c 1-16`
     # apply qa flags
     r.mapcalc --o expression="${m} = if(${i}_mosaic_QC_Day_mandatory_qa < 2, ${m}, null())"
    done

</div>

Create the time series (i.e.: spacetime dataset) and register maps in it:

<div class="code">

    t.create type=strds temporaltype=absolute output=LST_Day_daily \
     title="Daily LST Day 1km" \
     description="Daily LST Day 1km MOD11A1.061, December 2016"
    t.register -i input=LST_Day_daily \
     maps=`g.list type=raster pattern="*2016*LST_Day_1km" separator=comma` \
     start="2016-12-23" increment="1 day"

</div>

Verify list of maps and dates and visualize timeline:

<div class="code">

    t.rast.list LST_Day_daily
    g.gui.timeline LST_Day_daily

</div>

It is also possible to create a time series using the list of maps with start and end time written by *i.modis.import* with the *w* flag and outfile option.

<div class="code">

    # Import mosaics of LST Day for all dates using the list of downloaded files from
    # i.modis.download (see above) and get a list of the imported files along with
    # dates to use with t.register in the temporal framework
    i.modis.import -mw files=$HOME/listfileMOD11A1.061.txt \
     spectral="( 1 0 0 0 0 0 0 0 0 0 0 0 )" outfile=$HOME/list_for_tregister.csv

    # Create time series and register maps
    t.create type=strds temporaltype=absolute output=LST_Day_daily \
     title="Daily LST Day 1km" \
     description="Daily LST Day 1km MOD11A1.061, December 2016"
    t.register input=LST_Day_daily file=$HOME/list_for_tregister.csv

</div>

## <span id="see-also">SEE ALSO</span>

*[i.modis](i.modis.html), [i.modis.download](i.modis.download.html), [i.modis.qc](https://grass.osgeo.org/grass-stable/manuals/i.modis.qc.html)*

[GRASS GIS Wiki: temporal data processing](https://grasswiki.osgeo.org/wiki/Temporal_data_processing)

[Map of MODIS Land products' Sinusoidal grid tiling system](https://lpdaac.usgs.gov/dataset_discovery/modis)

## <span id="author">AUTHOR</span>

Luca Delucchi, Google Summer of Code 2011; subsequently updated.

## SOURCE CODE

Available at: [i.modis.import source code](https://github.com/OSGeo/grass-addons/tree/imagery/i.modis/i.modis.import) ([history](https://github.com/OSGeo/grass-addons/commits/imagery/i.modis/i.modis.import))

Latest change: Thursday Mar 05 14:47:35 2026 in commit: 4c42dd04e997b9d499eadc436b12d18c1083a461

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
