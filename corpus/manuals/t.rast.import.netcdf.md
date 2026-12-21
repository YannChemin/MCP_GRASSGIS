<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.rast.import.netcdf*** - Import netCDF files that adhere to the CF convention as STRDS.

## KEYWORDS

[temporal](temporal.html), [import](topic_import.html), [raster](keywords.html#raster), [time](keywords.html#time), [netcdf](keywords.html#netcdf)

## SYNOPSIS

<div id="name">

**t.rast.import.netcdf**  

</div>

**t.rast.import.netcdf --help**  

<div id="synopsis">

**t.rast.import.netcdf** \[-**airlfeo**\] **input**=*Input file(s) ("-" = stdin)* \[**semantic_labels**=*Input file with configuration for semantic labels ("-" = stdin)*\] \[**output**=*name*\] \[**end_time**=*string*\] \[**start_time**=*string*\] \[**temporal_relations**=*string*\[,*string*,...\]\] \[**resample**=*string*\] \[**print**=*string*\] \[**color**=*style*\] \[**memory**=*memory in MB*\] \[**default_crs**=*Default CRS (EPSG code)*\] \[**nprocs**=*integer*\] \[**separator**=*character*\] \[**nodata**=*Source nodata*\[,*Source nodata*,...\]\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-a**  
Append to STRDS

**-i**  
Allow incomplete CF-dimensions (XY instead of XYT)

**-r**  
Import only within current region

**-l**  
Link the raster files using r.external

**-f**  
Link the raster files in a fast way, without reading metadata using r.external

**-e**  
Extend location extents based on new dataset

**-o**  
Override projection check (use current location's projection)

Assume that the dataset has same projection as the current location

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

**input**=*Input file(s) ("-" = stdin)* **\[required\]**  
URL or name of input netcdf-file ("-" = stdin)

**semantic_labels**=*Input file with configuration for semantic labels ("-" = stdin)*  
File with mapping of variables or subdatasets to semantic labels

**output**=*name*  
Name of the output space time raster dataset

**end_time**=*string*  
Latest timestamp of temporal extent to include in the output

Timestamp of format "YYYY-MM-DD HH:MM:SS"

**start_time**=*string*  
Earliest timestamp of temporal extent to include in the output

Timestamp of format "YYYY-MM-DD HH:MM:SS"

**temporal_relations**=*string\[,*string*,...\]*  
Allowed temporal relation for temporal filtering

Allowed temporal relation between time dimension in the netCDF file and temporal window defined by start_time and end_time

Options: *equal, during, contains, overlaps, overlapped, starts, started, finishes, finished*

Default: *equal,during,contains,overlaps,overlapped,starts,started,finishes,finished*

**resample**=*string*  
Resampling method when data is reprojected

Options: *nearest, bilinear, bicubic, cubicspline, lanczos, average, mode, max, min, med, Q1, Q3*

Default: *nearest*

**print**=*string*  
Print metadata and exit

Options: *extended, grass*

**color**=*style*  
Color table to assign to imported datasets

Options: *aspect, aspectcolr, bcyr, bgyr, blues, byg, byr, celsius, corine, curvature, differences, elevation, etopo2, evi, fahrenheit, forest_cover, gdd, grass, greens, grey, grey.eq, grey.log, grey1.0, grey255, gyr, haxby, inferno, kelvin, magma, ndvi, ndwi, nlcd, oranges, plasma, population, population_dens, precipitation, precipitation_daily, precipitation_monthly, rainbow, ramp, random, reds, roygbiv, rstcurv, ryb, ryg, sepia, slope, soilmoisture, srtm, srtm_percent, srtm_plus, terrain, viridis, water, wave*

Default: *viridis*

**<img src="colortables/aspect.png" style="max-width: 80;" height="12" alt="aspect" /> aspect**: aspect oriented grey colors \[range: map values\]

**<img src="colortables/aspectcolr.png" style="max-width: 80;" height="12" alt="aspectcolr" /> aspectcolr**: aspect oriented rainbow colors \[range: 0 to 360\]

**<img src="colortables/bcyr.png" style="max-width: 80;" height="12" alt="bcyr" /> bcyr**: blue through cyan through yellow to red \[range: map values\]

**<img src="colortables/bgyr.png" style="max-width: 80;" height="12" alt="bgyr" /> bgyr**: blue through green through yellow to red \[range: map values\]

**<img src="colortables/blues.png" style="max-width: 80;" height="12" alt="blues" /> blues**: white to blue \[range: map values\]

**<img src="colortables/byg.png" style="max-width: 80;" height="12" alt="byg" /> byg**: blue through yellow to green \[range: map values\]

**<img src="colortables/byr.png" style="max-width: 80;" height="12" alt="byr" /> byr**: blue through yellow to red \[range: map values\]

**<img src="colortables/celsius.png" style="max-width: 80;" height="12" alt="celsius" /> celsius**: blue to red for degree Celsius temperature \[range: -80 to 80\]

**<img src="colortables/corine.png" style="max-width: 80;" height="12" alt="corine" /> corine**: EU Corine land cover colors \[range: 111 to 995\]

**<img src="colortables/curvature.png" style="max-width: 80;" height="12" alt="curvature" /> curvature**: for terrain curvatures (from v.surf.rst and r.slope.aspect) \[range: map values\]

**<img src="colortables/differences.png" style="max-width: 80;" height="12" alt="differences" /> differences**: differences oriented colors \[range: map values\]

**<img src="colortables/elevation.png" style="max-width: 80;" height="12" alt="elevation" /> elevation**: maps relative ranges of raster values to elevation color ramp \[range: map values\]

**<img src="colortables/etopo2.png" style="max-width: 80;" height="12" alt="etopo2" /> etopo2**: colors for ETOPO2 worldwide bathymetry/topography \[range: -11000 to 8850\]

**<img src="colortables/evi.png" style="max-width: 80;" height="12" alt="evi" /> evi**: enhanced vegetative index colors \[range: -1 to 1\]

**<img src="colortables/fahrenheit.png" style="max-width: 80;" height="12" alt="fahrenheit" /> fahrenheit**: blue to red for Fahrenheit temperature \[range: -112 to 176\]

**<img src="colortables/forest_cover.png" style="max-width: 80;" height="12" alt="forest_cover" /> forest_cover**: percentage of forest cover \[range: 0 to 100\]

**<img src="colortables/gdd.png" style="max-width: 80;" height="12" alt="gdd" /> gdd**: accumulated growing degree days \[range: 0 to 6000\]

**<img src="colortables/grass.png" style="max-width: 80;" height="12" alt="grass" /> grass**: GRASS green (perceptually uniform) \[range: map values\]

**<img src="colortables/greens.png" style="max-width: 80;" height="12" alt="greens" /> greens**: white to green \[range: map values\]

**<img src="colortables/grey.png" style="max-width: 80;" height="12" alt="grey" /> grey**: grey scale \[range: map values\]

**<img src="colortables/grey.eq.png" style="max-width: 80;" height="12" alt="grey.eq" /> grey.eq**: histogram-equalized grey scale \[range: map values\]

**<img src="colortables/grey.log.png" style="max-width: 80;" height="12" alt="grey.log" /> grey.log**: histogram logarithmic transformed grey scale \[range: map values\]

**<img src="colortables/grey1.0.png" style="max-width: 80;" height="12" alt="grey1.0" /> grey1.0**: grey scale for raster values between 0.0-1.0 \[range: 0 to 1\]

**<img src="colortables/grey255.png" style="max-width: 80;" height="12" alt="grey255" /> grey255**: grey scale for raster values between 0-255 \[range: 0 to 255\]

**<img src="colortables/gyr.png" style="max-width: 80;" height="12" alt="gyr" /> gyr**: green through yellow to red \[range: map values\]

**<img src="colortables/haxby.png" style="max-width: 80;" height="12" alt="haxby" /> haxby**: relative colors for bathymetry or topography \[range: map values\]

**<img src="colortables/inferno.png" style="max-width: 80;" height="12" alt="inferno" /> inferno**: perceptually uniform sequential color table inferno \[range: map values\]

**<img src="colortables/kelvin.png" style="max-width: 80;" height="12" alt="kelvin" /> kelvin**: blue to red for temperature in Kelvin scale \[range: 193.15 to 353.15\]

**<img src="colortables/magma.png" style="max-width: 80;" height="12" alt="magma" /> magma**: perceptually uniform sequential color table magma \[range: map values\]

**<img src="colortables/ndvi.png" style="max-width: 80;" height="12" alt="ndvi" /> ndvi**: Normalized Difference Vegetation Index colors \[range: -1 to 1\]

**<img src="colortables/ndwi.png" style="max-width: 80;" height="12" alt="ndwi" /> ndwi**: Normalized Difference Water Index colors \[range: -200 to 200\]

**<img src="colortables/nlcd.png" style="max-width: 80;" height="12" alt="nlcd" /> nlcd**: US National Land Cover Dataset colors \[range: 0 to 95\]

**<img src="colortables/oranges.png" style="max-width: 80;" height="12" alt="oranges" /> oranges**: white to orange \[range: map values\]

**<img src="colortables/plasma.png" style="max-width: 80;" height="12" alt="plasma" /> plasma**: perceptually uniform sequential color table plasma \[range: map values\]

**<img src="colortables/population.png" style="max-width: 80;" height="12" alt="population" /> population**: color table covering human population classification breaks \[range: 0 to 2e+09\]

**<img src="colortables/population_dens.png" style="max-width: 80;" height="12" alt="population_dens" /> population_dens**: color table covering human population density classification breaks \[range: 0 to 1e+09\]

**<img src="colortables/precipitation.png" style="max-width: 80;" height="12" alt="precipitation" /> precipitation**: precipitation color table (0..2000mm) \[range: 0 to 7000\]

**<img src="colortables/precipitation_daily.png" style="max-width: 80;" height="12" alt="precipitation_daily" /> precipitation_daily**: precipitation color table (0..1000mm) \[range: 0 to 10000\]

**<img src="colortables/precipitation_monthly.png" style="max-width: 80;" height="12" alt="precipitation_monthly" /> precipitation_monthly**: precipitation color table (0..1000mm) \[range: 0 to 1000\]

**<img src="colortables/rainbow.png" style="max-width: 80;" height="12" alt="rainbow" /> rainbow**: rainbow color table \[range: map values\]

**<img src="colortables/ramp.png" style="max-width: 80;" height="12" alt="ramp" /> ramp**: color ramp \[range: map values\]

**<img src="colortables/random.png" style="max-width: 80;" height="12" alt="random" /> random**: random color table \[range: map values\]

**<img src="colortables/reds.png" style="max-width: 80;" height="12" alt="reds" /> reds**: white to red \[range: map values\]

**<img src="colortables/roygbiv.png" style="max-width: 80;" height="12" alt="roygbiv" /> roygbiv**: \[range: map values\]

**<img src="colortables/rstcurv.png" style="max-width: 80;" height="12" alt="rstcurv" /> rstcurv**: terrain curvature (from r.resamp.rst) \[range: map values\]

**<img src="colortables/ryb.png" style="max-width: 80;" height="12" alt="ryb" /> ryb**: red through yellow to blue \[range: map values\]

**<img src="colortables/ryg.png" style="max-width: 80;" height="12" alt="ryg" /> ryg**: red through yellow to green \[range: map values\]

**<img src="colortables/sepia.png" style="max-width: 80;" height="12" alt="sepia" /> sepia**: yellowish-brown through to white \[range: map values\]

**<img src="colortables/slope.png" style="max-width: 80;" height="12" alt="slope" /> slope**: r.slope.aspect-type slope colors for raster values 0-90 \[range: 0 to 90\]

**<img src="colortables/soilmoisture.png" style="max-width: 80;" height="12" alt="soilmoisture" /> soilmoisture**: soilmoisture color table (0.0-1.0) \[range: 0 to 1\]

**<img src="colortables/srtm.png" style="max-width: 80;" height="12" alt="srtm" /> srtm**: color palette for Shuttle Radar Topography Mission elevation \[range: -11000 to 8850\]

**<img src="colortables/srtm_percent.png" style="max-width: 80;" height="12" alt="srtm_percent" /> srtm_percent**: color palette for Shuttle Radar Topography Mission using relative elevation \[range: map values\]

**<img src="colortables/srtm_plus.png" style="max-width: 80;" height="12" alt="srtm_plus" /> srtm_plus**: color palette for Shuttle Radar Topography Mission elevation (with seafloor colors) \[range: -11000 to 8850\]

**<img src="colortables/terrain.png" style="max-width: 80;" height="12" alt="terrain" /> terrain**: global elevation color table covering -11000 to +8850m \[range: -11000 to 8850\]

**<img src="colortables/viridis.png" style="max-width: 80;" height="12" alt="viridis" /> viridis**: perceptually uniform sequential color table viridis \[range: map values\]

**<img src="colortables/water.png" style="max-width: 80;" height="12" alt="water" /> water**: water depth \[range: map values\]

**<img src="colortables/wave.png" style="max-width: 80;" height="12" alt="wave" /> wave**: color wave \[range: map values\]

**memory**=*memory in MB*  
Maximum memory to be used (in MB)

Cache size for raster rows

Default: *300*

**default_crs**=*Default CRS (EPSG code)*  
Default Coordinate Reference System (EPSG code)

EPSG code to assume if a (sub-) dataset has no CRS defined

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *1*

**separator**=*character*  
Field separator

Special characters: pipe, comma, space, tab, newline

Default: *pipe*

**nodata**=*Source nodata\[,*Source nodata*,...\]*  
Comma separated list of values representing nodata in the input dataset

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#known-issues" class="toc">KNOWN ISSUES</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#link-sentinel-2-scenes-from-the-norwegian-ground-segment" class="toc">Link Sentinel-2 scenes from the Norwegian Ground Segment</a>
  - <a href="#import-norwegian-climate-data" class="toc">Import Norwegian Climate data</a>
  - <a href="#append-to-strds-from-previous-imports" class="toc">Append to STRDS from previous imports</a>
- <a href="#todo" class="toc">TODO</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*t.rast.import.netcdf* imports content of one or more NetCDF files into a GRASS GIS Space Time Raster Dataset (STRDS). NetCDF files are expected to follow the [CF-convention](https://cfconventions.org/). Files not adhering to those standards may fail to import.

Input URL(s) to NetCDF files can be provided in the **input** option as either a file, with one URL to a dataset per line, a comma-separated list of URLs or a single URL. "-" causes input to be taken from stdin.

The module works for both local and remote data (e.g. on a Thredds Server). Data can be imported via *r.in.gdal* or linked with *r.external*.

*t.rast.import.netcdf* uses GDALs Virtual Raster format (VRT) if data's Coordinate Reference system differs from the one of the current location where they are supposed to be imported.

Reprojection on import is done using GDAL warp if necessary. In that case, users should be aware of the extent and resolution of the data to import and the current computational region. Import is limited to and aligned with the current computational region, if the **r-flag** is set. Otherwise, extent and resolution in the target CRS is guessed by GDAL. Import of global data to coordinate systems that do not support that extent will thus fail.

Starting with GRASS GIS version 8.0, different variables or subdatasets in a NetCDF file can be imported as "semantic_label" into one STRDS. To achieve this, a configuration file has to be provided in the **semantic_labels** option. That configuration file maps subdatasets in the NetCDF file to GRASS GIS semantic_labels. Each line in that file must have the following format: ` input_netcdf_subdataset=grass_gis_semantic_label ` The equal sign *=* is required. If a semantic_labels configuration file is provided, the import of subdatasets is limited to those subdatasets listed in the file. Hence, it can be used to filter variables of interest.

## <span id="known-issues">KNOWN ISSUES</span>

The VRT format is also used when linking NetCDF data that contains subdatasets, as subdatasets are currently not supported in *r.external*.

Reading NetCDF files directly via HTTP protocol (like in the examples below) is currently not supported on MS Windows.

GDAL versions prior to 3.4.1 do not support reading NetCDF files directly via HTTP protocol on newer Linux kernels either. Please make sure to have at least GDAL version 3.4.1 on recent Linux systems. See posts on the [GDAL-dev mailing list](https://www.mail-archive.com/gdal-dev@lists.osgeo.org/msg37419.html). for reference.

## <span id="requirements">REQUIREMENTS</span>

Support of semantic_labels is only available with GRASS GIS 8.0 or later. *t.rast.import.netcdf* uses the following non-standard Python modules:

- [numpy](https://pypi.org/project/numpy)
- [GDAL](https://pypi.org/project/GDAL) (preferably version \>= 3.4.1)
- [cf-units](https://pypi.org/project/cf-units)

## <span id="examples">EXAMPLES</span>

### <span id="link-sentinel-2-scenes-from-the-norwegian-ground-segment">Link Sentinel-2 scenes from the Norwegian Ground Segment</span>

<div class="code">

    # Choose Scenes to import (see also m.crawl.thredds module)
    echo "https://nbstds.met.no/thredds/fileServer/NBS/S2A/2021/02/28/S2A_MSIL1C_20210228T103021_N0202_R108_T35WPU_20210228T201033_DTERRENGDATA.nc
    https://nbstds.met.no/thredds/fileServer/NBS/S2A/2021/02/28/S2A_MSIL1C_20210228T103021_N0202_R108_T32VNL_20210228T201033_DTERRENGDATA.nc" > nc.txt

    # Create a semantic_label configuration file
    echo "B1=S2_1
    B2=S2_2" > semantic_labels.conf

    # Import data (link NetCDF files without downloading them)
    t.rast.import.netcdf -l input=nc.txt output=S2A semantic_labels=semantic_labels.conf \
    memory=2048 nprocs=2 nodata="-1"

</div>

### <span id="import-norwegian-climate-data">Import Norwegian Climate data</span>

<div class="code">

    # Create a semantic_label configuration file
    echo "tg=temperature_avg
    tn=temperature_min" > semantic_labels.conf

    # Import data within a selected time window
    t.rast.import.netcdf output=SeNorge semantic_labels=semantic_labels.conf \
    memory=2048 nprocs=2 start_time="2020-08-01" end_time="2021-08-01" \
    input=https://thredds.met.no/thredds/fileServer/senorge/seNorge_2018/Archive/seNorge2018_2020.nc

</div>

### <span id="append-to-strds-from-previous-imports">Append to STRDS from previous imports</span>

<div class="code">

    # Choose dataset to import (see also m.crawl.thredds module)

    # Create a semantic_label configuration file
    echo "tg=temperature_avg
    tn=temperature_min" > semantic_labels.conf

    # Import data within a selected time window
    t.rast.import.netcdf output=SeNorge semantic_labels=semantic_labels.conf \
    memory=2048 nprocs=2 -a start_time="2020-08-01" end_time="2021-08-01" \
    input=https://thredds.met.no/thredds/fileServer/senorge/seNorge_2018/Archive/seNorge2018_2021.nc

</div>

## <span id="todo">TODO</span>

1.  Capture and store extended metadata in a way that allows for filtering of relevant maps.
2.  Improve printing of metadata and file structure
3.  Support more options of Virtual Raster files (data type, ...)

## <span id="see-also">SEE ALSO</span>

*[t.rast.import](https://grass.osgeo.org/grass-stable/manuals/t.rast.import.html), [r3.out.netcdf](https://grass.osgeo.org/grass-stable/manuals/r3.out.netcdf.html), [r.semantic_labels](https://grass.osgeo.org/grass-stable/manuals/r.semantic_labels.html), [i.bands_library](https://grass.osgeo.org/grass-stable/manuals/i.bands_library.html), [r.support](https://grass.osgeo.org/grass-stable/manuals/r.support.html) [m.crawl.thredds](https://grass.osgeo.org/grass-stable/manuals/addons/m.crawl.thredds.html),*

## <span id="authors">AUTHORS</span>

Stefan Blumentrath, [Norwegian Institute for Nature Research (NINA), Oslo](https://www.nina.no/Kontakt/Ansatte/Ansattinformasjon.aspx?AnsattID=14230)

## SOURCE CODE

Available at: [t.rast.import.netcdf source code](https://github.com/OSGeo/grass-addons/tree/src/temporal/t.rast.import.netcdf) ([history](https://github.com/OSGeo/grass-addons/commits/src/temporal/t.rast.import.netcdf))

Latest change: Thursday Nov 19 16:51:29 2026 in commit: f4835c858ba0d5d3f1ca769825eff80787c56acb

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
