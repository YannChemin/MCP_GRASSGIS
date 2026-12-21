# Addon overview (local harvest)

584 addon modules harvested from `/home/yann/dev` and installed folders; 86 of them are **local-only** (no grass-addons mirror on this machine, so treat their docs as the authoritative source).
Details per module: `corpus/addons/<name>.md`; registry: `src/grassgis/data/addons.json`.

## family _array_api

- **_array_api** [local-only] - 

## family backend_pgf

- **backend_pgf** [local-only] - 

## family biomasfor

- **biomasfor.technical** [in grass-addons] - Assess the technical biomass availability

## family ch4_unit_spectrum

- **ch4_unit_spectrum** [local-only] - Generate a physically-based CH4 unit absorption spectrum for i.hyper.methane via libRadtran uvspec

## family d

- **d.explanation.plot** [in grass-addons] - Draw a plot of multiple rasters to explain a raster operation for example a + b = c
- **d.frame** [in grass-addons] - Manages display frames on the user's graphics monitor.
- **d.mon2** [in grass-addons] - Starts a graphics display monitor which can be controlled from the command line.
- **d.osint** [local-only] - Query and display OSINT geographic observations from the local OSINTDB GeoPackage.
- **d.osm** [local-only] - Fetch OSM features (military installations, checkpoints, power infrastructure, communications towers) from Overpass for 
- **d.region.grid** [in grass-addons] - Plots a grid defined by the computational region or by a raster map.
- **d.vect.thematic2** [in grass-addons] - Displays thematic map created from vector features and numeric attributes.

## family db

- **db.csw.admin** [in grass-addons] - CSW database manager
- **db.csw.harvest** [in grass-addons] - CSW database manager
- **db.csw.run** [in grass-addons] - CSW wsgi handler
- **db.join** [in grass-addons] - Joins a database table to another database table.

## family g

- **g.citation** [in grass-addons] - Provide scientific citation for GRASS modules and add-ons.
- **g.compare.md5** [in grass-addons] - Checks if two GRASS GIS maps are identical.
- **g.copyall** [in grass-addons] - Copies all or a filtered subset of files of selected type from another mapset to the current working mapset.
- **g.download.location** [in grass-addons] - Get GRASS Location from an URL or file path
- **g.extension.github** [in grass-addons] - Downloads and installs extensions from GRASS Addons repository using g.extension
- **g.gui.cswbrowser** [in grass-addons] - Graphical CSW metadata browser.
- **g.gui.metadata** [in grass-addons] - Graphical ISO/INSPIRE metadata editor.
- **g.gui.mwprecip** [in grass-addons] - The module for processing row data of microwave links to precipitation.
- **g.isis3mt** [in grass-addons] - Generates an ISIS3 map template file according to the current GRASS GIS coordinate reference system.
- **g.message.stdout** [in grass-addons] - This module writes a message to stdout.
- **g.proj.all** [in grass-addons] - Reprojects raster and vector maps from given location and mapset to current mapset.
- **g.proj.identify** [in grass-addons] - Autoidentifies EPSG code from WKT CRS definition.
- **g.projpicker** [in grass-addons] - Queries projection information spatially.
- **g.region.area** [in grass-addons] - Computes the current region extent or the size of the map in square meters and compares it with the user defined maximum
- **g.rename.many** [in grass-addons] - Renames multiple maps in the current mapset.

## family hd

- **hd.db.connect** [in grass-addons] - Connection manager for Hive and Hadoop database
- **hd.esri2vector** [in grass-addons] - Module for conversion Esri GeoJson to GRASS vector
- **hd.hdfs.in.fs** [in grass-addons] - Module for transfer file to HDFS
- **hd.hdfs.in.vector** [in grass-addons] - Module for export vector feature to hdfs(JSON)
- **hd.hdfs.info** [in grass-addons] - Module for geting metadata of tables in hive
- **hd.hdfs.out.vector** [in grass-addons] - Module for creting map from HIVE table. Module convert esri GeoJson to Grass map
- **hd.hive.csv.table** [in grass-addons] - Hive table creator
- **hd.hive.execute** [in grass-addons] - Execute HIVEsql command
- **hd.hive.info** [in grass-addons] - Module for geting metadata of tables in hive
- **hd.hive.json.table** [in grass-addons] - Creating Hive spatial tables for storing Json map
- **hd.hive.load** [in grass-addons] - Load data to Hive table
- **hd.hive.select** [in grass-addons] - Execute HIVEsql command

## family hyper_meta_create

- **hyper_meta_create** [local-only] - Create hyperspectral metadata for a 3D raster that has none.

## family hyper_meta_derive_file

- **hyper_meta_derive_file** [local-only] - Derive hyperspectral metadata for a 3D raster from a hyper.json file.

## family i

- **i.ai** [local-only] - AI assistant for GRASS: answers questions and plans validated commands with every installed tool.
- **i.ann.maskrcnn.detect** [in grass-addons] - Detect features in images using a Mask R-CNN model
- **i.ann.maskrcnn.train** [in grass-addons] - Train your Mask R-CNN network
- **i.atcorr2** [local-only] - Atmospheric correction using libsixsv Python bindings (6SV2.1 LUT-based)
- **i.basemap** [local-only] - Import basemaps from various web map services
- **i.cutlines** [in grass-addons] - Creates semantically meaningful tile borders
- **i.cva** [in grass-addons] - Performs Change Vector Analysis (CVA) in two dimensions.
- **i.eodag** [in grass-addons] - Downloads imagery scenes from various providers through the EODAG API.
- **i.fusion.hpf** [in grass-addons] - Fusing high resolution panchromatic and low resolution multi-spectral data based on the High-Pass Filter Addition techni
- **i.gabor** [in grass-addons] - Creates Gabor filter bank for a 2-dimensional image
- **i.histo.match** [in grass-addons] - Calculate histogram matching of several images.
- **i.hyper.albedo** [local-only] - Calculate broadband albedo from hyperspectral imagery using spectral distance-weighted integration
- **i.hyper.beetroot** [local-only] - Sugar beet soilborne disease characterisation (ICQP) from a hyperspectral 3D raster: identification, disease type classi
- **i.hyper.cannabis** [local-only] - Cannabis sativa compendium detection — abundance map from 800-spectrum multispectral database match in a hyperspectral 3
- **i.hyper.cloudremoval** [local-only] - Removes clouds, cloud shadows, cirrus and haze from hyperspectral imagery
- **i.hyper.composite** [in grass-addons] - Create RGB/CIR/SWIR and custom false color composites from a hyperspectral 3D raster map.
- **i.hyper.continuum** [local-only] - Apply continuum removal to hyperspectral imagery for absorption feature analysis
- **i.hyper.cropname** [local-only] - Classify hyperspectral imagery and name agricultural crop types
- **i.hyper.endmembers** [local-only] - Extract spectral endmembers from a hyperspectral 3D raster (PPI, N-FINDR, FIPPI, ATGP) and optionally map their abundanc
- **i.hyper.explore** [in grass-addons] - Visualize spectra from hyperspectral 3D raster maps.
- **i.hyper.export** [in grass-addons] - Export 3D hyperspectral raster map as multi-band GeoTIFF, HDF5, Zarr, or native .ihyper gzip archive.
- **i.hyper.geology** [local-only] - Geological rock family classification, weathering grade and alteration type mapping from hyperspectral imagery
- **i.hyper.import** [in grass-addons] - Hyperspectral imagery import.
- **i.hyper.indices** [local-only] - Calculates spectral indices from hyperspectral/multispectral imagery
- **i.hyper.lib_ecosis** [local-only] - Harvest EcoSIS spectra (live API or local JSON cache) into a shared local spectral database for use by i.hyper.* modules
- **i.hyper.lib_gsti** [local-only] - Harvest a local GSTI (Global Spectra-Trait Initiative) leaf spectroscopy/trait database download into the shared local s
- **i.hyper.lib_ossl** [local-only] - Harvest the Open Soil Spectral Library (OSSL) soil spectra and paired soil properties into the shared local spectral dat
- **i.hyper.lib_relab** [local-only] - Harvest a local RELAB (Brown University Keck/NASA) spectral library download into the shared local spectral database use
- **i.hyper.lib_server** [local-only] - Build, serve and query a resident nearest-neighbour index over an OpenSpecLib spectral library
- **i.hyper.lib_usgs** [local-only] - Harvest the USGS Spectral Library Version 7 (splib07a) ASCII data release into the shared local spectral database used b
- **i.hyper.lib_zenodo** [local-only] - Harvest curated spectral libraries published on Zenodo into the shared local spectral database used by i.hyper.* modules
- **i.hyper.metadata** [in grass-addons] - View and manage hyperspectral metadata for 3D raster maps.
- **i.hyper.methane** [local-only] - Compute a methane (CH4) matched-filter enhancement map from hyperspectral SWIR bands
- **i.hyper.poppy** [local-only] - Opium poppy (Papaver somniferum) detection — max-abundance map from built-in multi-stage spectral reference match in a h
- **i.hyper.preproc** [in grass-addons] - General hyperspectral data preprocessing
- **i.hyper.ree** [local-only] - Estimate dissolved rare earth element (REE) concentration in water from the depth of the diagnostic REE absorption featu
- **i.hyper.rgb** [local-only] - Creates RGB or CMYK composites from a hyperspectral 3D raster map.
- **i.hyper.sensorsim** [local-only] - Simulates an imaging spectrometer from a finer reflectance cube (spectral response, blur, aggregation, misregistration, 
- **i.hyper.sleuth** [local-only] - Spectral target detection — find pixels matching a reference spectrum in a hyperspectral 3D raster
- **i.hyper.smac** [local-only] - Apply SMAC atmospheric correction to hyperspectral imagery
- **i.hyper.speclookup** [local-only] - Query/search the shared spectral library built by i.hyper.lib_* harvesters, by metadata and/or by spectral similarity to
- **i.hyper.specresamp** [in grass-addons] - Spectral resampling of hyperspectral imagery.
- **i.hyper.spectroscopy** [local-only] - Per-pixel spectral feature interpretation of hyperspectral imagery (400–2500 nm)
- **i.hyper.targetdetect** [local-only] - Detects known target spectra in a hyperspectral cube (matched filter, ACE, CEM, SAM) and scores detection against false 
- **i.hyper.traficability** [local-only] - Vehicle trafficability and sinkage risk mapping from hyperspectral imagery
- **i.hyper.vegcamopaint** [local-only] - Detects vegetation, vehicle-paint and plastic camouflage-net endmembers in a hyperspectral cube and maps their abundance
- **i.hyper.vessel** [local-only] - Finds vessels in an imaging spectrometer cube and reconstructs their azimuth and speed by the strategy that suits the se
- **i.hypro.L2b.ortho** [local-only] - Orthorectifies an L2a reflectance cube and its atmosphere maps: the L2b product.
- **i.hypro.pipeline** [local-only] - Runs the i.hypro chain of a HySpex flight, from the raw images to L2b.
- **i.image.bathymetry** [in grass-addons] - Estimates Satellite Derived Bathymetry (SDB) from multispectral images.
- **i.in.probav** [in grass-addons] - Imports PROBA-V NDVI data in netCDF format into a raster map with real NDVI data range.
- **i.land** [local-only] - Simulates a land scene with civilian and military vehicles and generates VHR RGB, Sentinel-1 and Hyp4U-1 views with dete
- **i.landsat.download** [in grass-addons] - Downloads Landsat TM, ETM and OLI data from EarthExplorer using landsatxplore library
- **i.landsat.import** [in grass-addons] - Imports Landsat satellite data downloaded using i.landsat.download.
- **i.landsat.qa** [in grass-addons] - Reclassifies Landsat QA band according to acceptable pixel quality as defined by the user.
- **i.landsat8.swlst** [in grass-addons] - Practical split-window algorithm estimating Land Surface Temperature from Landsat 8 OLI/TIRS imagery (Du, Chen; Ren, Hua
- **i.lswt** [in grass-addons] - Computes Lake Surface Water Temperatures (inland water bodies) from TOA Brightness Temperatures.
- **i.modis.download** [in grass-addons] - Download single or multiple tiles of MODIS products using pyModis.
- **i.modis.import** [in grass-addons] - Import single or multiple tiles of MODIS products using pyModis.
- **i.nightlights.intercalibration** [in grass-addons] - Performs inter-satellite calibration on DMSP-OLS Nighttime Lights Time Series
- **i.omnicloudmask** [in grass-addons] - Predict cloud and cloud-shadow classes with OmniCloudMask from GRASS rasters or a multiband GeoTIFF.
- **i.ortho.corr** [in grass-addons] - Corrects orthophoto taking part of the adjacent orthophotos using a camera angle map.
- **i.pysptools.unmix** [in grass-addons] - Extract endmembers from imagery group and perform spectral unmixing using pysptools
- **i.rescale.rgb** [in grass-addons] - Rescales raster values for optimized RGB visualization.
- **i.s2_id.download** [in grass-addons] - Download S2scene from Copernicus Data Space by given scene ID.
- **i.s2_id.filter** [in grass-addons] - Filter S2 scenes by time range, AOI, tile ID and cloud cover.
- **i.sam2** [in grass-addons] - Integrates SAMGeo model with text prompt for segmentation in GRASS GIS.
- **i.sar.coregistration** [local-only] - Coregisters a Sentinel-1 TOPS SLC image onto a reference SLC image (geometric coregistration and ESD).
- **i.sar.interferometry** [local-only] - Computes the interferogram and coherence of a coregistered Sentinel-1 TOPS SLC pair.
- **i.sar.speckle** [in grass-addons] - Remove speckle from SAR image
- **i.segment.hierarchical** [in grass-addons] - Hierarchical segmentation
- **i.segment.stats** [in grass-addons] - Calculates statistics describing raster areas.
- **i.segment.uspo** [in grass-addons] - Unsupervised segmentation parameter optimization
- **i.sen2bathy** [local-only] - Generates satellite-derived bathymetry from Sentinel-2 imagery using Stumpf and Lyzenga methods (Saeed et al. 2026).
- **i.sentinel.coverage** [in grass-addons] - Checks the area coverage of Sentinel-1 or Sentinel-2 scenes selected by filters.
- **i.sentinel.download** [in grass-addons] - Downloads Sentinel satellite data from Copernicus Open Access Hub, USGS Earth Explorer, or Google Cloud Storage.
- **i.sentinel.import** [in grass-addons] - Imports Sentinel satellite data downloaded from Copernicus Open Access Hub using i.sentinel.download.
- **i.sentinel.import.worker** [in grass-addons] - Imports Sentinel-2 data into a new mapset, and optionally resamples bands to 10m.
- **i.sentinel.mask** [in grass-addons] - Creates clouds and shadows masks for Sentinel-2 images.
- **i.sentinel.mask.worker** [in grass-addons] - Runs i.sentinel.mask as a worker in different mapsets usually called by t.sentinel.mask.
- **i.sentinel.parallel.download** [in grass-addons] - Downloads Sentinel-2 images in parallel using i.sentinel.download.
- **i.sentinel.preproc** [in grass-addons] - Imports and performs atmospheric correction of Sentinel-2 images.
- **i.sentinel1.preproc** [local-only] - Calibrates Sentinel-1 GRD to sigma0, beta0 or gamma0, removes thermal noise and geocodes it to the current GRASS region.
- **i.sentinel3.import** [in grass-addons] - Import and pre-process Sentinel-3 data from the Copernicus program
- **i.sentinel_1.change** [in grass-addons] - Extracts changes from Sentinel-1 Scenes from two dates.
- **i.sentinel_1.download_asf** [in grass-addons] - Searches and downloads SAR data from the Alaska Satellite Facility.
- **i.sentinel_1.forest.mask** [in grass-addons] - Creates Sentinel-1 monthly mosaic based forest mask
- **i.sentinel_1.import** [in grass-addons] - Uses snappy (SNAP ESA) to preprocess and import Sentinel 1 GRD data.
- **i.sentinel_1.mosaic** [in grass-addons] - Searches for Sentinel-1 scenes based on current region, downloads, preprocesses, imports and patches.
- **i.sentinel_1.water** [in grass-addons] - Automatic thresholding and region growing to detect water areas in S1 GRD scenes.
- **i.sentinel_1.water.worker** [in grass-addons] - i.sentinel_1.water.worker is a worker addon for the parallel processing of i.sentinel_1.water.
- **i.sentinel_2.autotraining** [in grass-addons] - Automatically generates training data from input bands and indices a reference classification and treecover map. Creates
- **i.sentinel_2.ndvidiff** [in grass-addons] - Calculates NDVI difference maps from Sentinel-2 data.
- **i.sentinel_2.parallel.index** [in grass-addons] - Calculates different indices and texture measures in parallel.
- **i.sentinel_2.sen2cor** [in grass-addons] - Runs atmospheric correction on a single Sentinel-2 L1C scene using sen2cor.
- **i.signature.copy** [in grass-addons] - Copies signature file from a group/subgroup to another group/subgroup.
- **i.signature.list** [in grass-addons] - Lists signature file of a group/subgroup.
- **i.up42.import** [in grass-addons] - Imports Pléiades data using the Python SDK from UP42.
- **i.variance** [in grass-addons] - Analyses variation of variance with variation of resolution
- **i.vessel.velocity** [local-only] - Estimates vessel speed and heading from the inter-band displacement of a multispectral push-broom image (Sentinel-2 MSI 
- **i.zero2null** [in grass-addons] - Replaces zero values with null at edges, otherwise replaces zero values with appropriate neighboring values.

## family m

- **m.cdo.download** [in grass-addons] - Downloads data from NCEI's Climate Data Online (CDO) using their v2 API.
- **m.crawl.thredds** [in grass-addons] - List dataset urls from a Thredds Data Server (TDS) catalog.
- **m.csv.clean** [in grass-addons] - Creates CSV files which are ready to used in GRASS GIS
- **m.csw.update** [in grass-addons] - Update catalogue service for the web connections resources candidates.
- **m.neural_network.apply** [in grass-addons] - Applies a neural network for semantic segmentation.
- **m.neural_network.postprocessing.patch** [in grass-addons] - Patches tiles resulting from neural network inference.
- **m.neural_network.postprocessing.snapref** [in grass-addons] - Merges classification vector with reference data.
- **m.neural_network.postprocessing.vectorize** [in grass-addons] - Vectorizes classification raster output and clean up results.
- **m.neural_network.preparedata_part1** [in grass-addons] - Prepare data for creating a neuronal network or applying a neuronal network
- **m.neural_network.preparedata_part1.worker_export** [in grass-addons] - Worker module for m.neural_network.preparedata_part1 to export data.
- **m.neural_network.preparedata_part2** [in grass-addons] - Prepares tiled imagery and labelled data for training and application in a Neural Network (NN).
- **m.neural_network.preparedata_part2.worker_label** [in grass-addons] - Worker module for m.neural_network.preparedata_part2 to check and rasterize label data
- **m.neural_network.test** [in grass-addons] - Tests a U-Net for a binary tree/ no-tree classification and provides statistical validation parameters.
- **m.neural_network.tindex** [in grass-addons] - Create tile index for data preparation as first step for the process of creating a neural network
- **m.neural_network.train** [in grass-addons] - Trains a neural network for semantic segmentation including the steps for initial training and finetuning.
- **m.neural_network.worker_nullcells** [in grass-addons] - Worker module for m.neural_network.preparedata_part1 to check null cells.
- **m.printws** [in grass-addons] - Opens a workspace file and creates a map sheet according to its visible contents.
- **m.prism.download** [in grass-addons] - Downloads data from the PRISM Climate Group.
- **m.tnm.download** [in grass-addons] - Downloads data for specified polygon codes from The National Map (TNM).

## family main

- **main** [in grass-addons] - Atmospheric correction using grass_sixsv (6SV2.1 LUT-based).

## family neighbour_mesh

- **neighbour_mesh** [local-only] - 

## family plume_artifact_check

- **plume_artifact_check** [local-only] - Flag i.hyper.methane hotspots that spatially coincide with POME ponds (Sentinel-2 water classification), a signature of 

## family plume_wind

- **plume_wind** [local-only] - Image-derived plume direction and IME-based flux estimate (ERA5 wind speed via t.in.era5) for an i.hyper.methane hotspot

## family r

- **r.agent.aco** [in grass-addons] - Agents wander around on the terrain, marking paths to new locations.
- **r.agent.rand** [in grass-addons] - Agents wander around on the terrain, marking paths to new locations.
- **r.area.createweight** [in grass-addons] - Create a dasymetric weighting layer with Random Forest
- **r.barplot** [in grass-addons] - Draws a barplot or piechart of a statistic per category of a zonal raster.
- **r.basin** [in grass-addons] - Morphometric characterization of river basins
- **r.bioclim** [in grass-addons] - Calculates bioclimatic indices.
- **r.boxplot** [in grass-addons] - Draws the boxplot of raster values. Optionally, this is done per category of a zonal raster layer
- **r.buildvrt.gdal** [in grass-addons] - Build GDAL Virtual Rasters (VRT) over GRASS GIS raster maps
- **r.catchment** [in grass-addons] - Creates a raster buffer of specified area around vector points using cost distances using r.walk.
- **r.category.trim** [in grass-addons] - Export categories and corresponding colors as QGIS color file or csv file. Non-existing categories and their color defin
- **r.cell.area** [in grass-addons] - Calculates the area of each raster cell for the computational region
- **r.centroids** [in grass-addons] - Creates vector map of centroids from raster of "clumps".
- **r.change.stats** [in grass-addons] - Computes the pixelwise change from two input classifications. Optionally outputs spatial statistics of class changes cal
- **r.clip** [in grass-addons] - Extracts portion of the input raster map which is in the current computational region
- **r.colors.cubehelix** [in grass-addons] - Create or apply a cubehelix color table to a GRASS raster map
- **r.colors.lc** [in grass-addons] - Sets the colors for a land cover classification.
- **r.colors.matplotlib** [in grass-addons] - Convert or apply a Matplotlib color table to a GRASS raster map
- **r.colors.out_sld** [in grass-addons] - Exports the color table associated with a raster map layer in SLD format.
- **r.colors.qml** [in grass-addons] - Applies GRASS raster colors and category labels from a QGIS .qml style file. Supports paletted and singleband pseudocolo
- **r.colors.toqml** [in grass-addons] - Exports GRASS raster colors and category labels to a QGIS .qml style file. Optionally exports the raster to GeoTIFF with
- **r.confusionmatrix** [in grass-addons] - Calculates a confusion matrix and accuracies for a given classification using r.kappa.
- **r.connectivity.corridors** [in grass-addons] - Compute corridors between habitat patches of an input-layer based on (cost) distance raster maps
- **r.connectivity.distance** [in grass-addons] - Compute cost-distances between patches of an input vector map
- **r.connectivity.network** [in grass-addons] - Compute connectivity measures for a set of habitat patches based on graph-theory
- **r.cpt2grass** [in grass-addons] - Convert or apply a GMT color table to a GRASS raster map
- **r.dem.bias** [in grass-addons] - Remove terrain-correlated systematic bias from a DoD
- **r.dem.change** [in grass-addons] - DoD computation with cleanup, LoD masking, and volumetric summary
- **r.dem.coregister** [in grass-addons] - Co-register post-event DSM to reference DEM using PGCPs
- **r.dem.dod** [in grass-addons] - Computes a DEM of Difference (DoD)
- **r.dem.errprop** [in grass-addons] - Propagate DEM uncertainty into a DoD and derive significance
- **r.dem.lod** [in grass-addons] - Compute Level of Detection (LoD) for DEM difference maps
- **r.dem.screen** [in grass-addons] - Regional screening: fuse topographic and spectral change
- **r.dem.stats** [in grass-addons] - Compute terrain surface metrics used as DoD predictors
- **r.dem.wcs.worker** [in grass-addons] - Imports single Digital Elevation Models (DEMs) via WCS
- **r.denoise** [in grass-addons] - r.denoise - denoise topographic data
- **r.divergence** [in grass-addons] - Computes divergence of a vector field defined by magnitude and direction
- **r.diversity** [in grass-addons] - Calculate diversity indices based on a moving window using r.li packages
- **r.dop.import** [in grass-addons] - Downloads and imports DOPs for specified federal state and AOI
- **r.dop.import.bb.be** [in grass-addons] - Downloads DOPs for Brandenburg/Berlin and AOI.
- **r.dop.import.bw** [in grass-addons] - Downloads DOPs for Baden-Württemberg and AOI.
- **r.dop.import.by** [in grass-addons] - Downloads DOPs for Bayern and AOI.
- **r.dop.import.hb** [in grass-addons] - Downloads DOPs for Bremen, Bremerhaven and AOI.
- **r.dop.import.he** [in grass-addons] - Downloads DOPs for Hessen and aoi.
- **r.dop.import.hh** [in grass-addons] - Downloads DOPs for Hamburg and aoi.
- **r.dop.import.mv** [in grass-addons] - Downloads DOPs for Mecklenburg-Vorpommern and AOI.
- **r.dop.import.ni** [in grass-addons] - Downloads DOPs for Niedersachsen and AOI.
- **r.dop.import.nw** [in grass-addons] - Downloads DOPs for Nordrhein-Westfalen and AOI.
- **r.dop.import.rp** [in grass-addons] - Downloads DOPs for Rhineland-Palatine and AOI.
- **r.dop.import.sl** [in grass-addons] - Downloads DOPs for Saarland and AOI.
- **r.dop.import.sn** [in grass-addons] - Downloads DOPs for Sachsen and aoi.
- **r.dop.import.st** [in grass-addons] - Downloads DOPs for Sachsen-Anhalt and AOI.
- **r.dop.import.th** [in grass-addons] - Downloads DOPs for Thüringen and AOI.
- **r.dop.import.worker** [in grass-addons] - Downloads and imports single Digital Orthophotos (DOPs) in Schleswig-Holstein
- **r.dop.import.worker.bb.be** [in grass-addons] - Downloads and imports single Digital Orthophotos (DOPs) in Brandenburg
- **r.dop.import.worker.bw** [in grass-addons] - Downloads and imports single Digital Orthophotos (DOPs) in Baden-Württemberg
- **r.dop.import.worker.by** [in grass-addons] - Downloads and imports single Digital Orthophotos (DOPs) in Bayern
- **r.dop.import.worker.hb** [in grass-addons] - Downloads and imports single Digital Orthophotos (DOPs) in Bremen and Bremerhaven
- **r.dop.import.worker.he** [in grass-addons] - Downloads and imports single Digital Orthophotos (DOPs) in Hessen
- **r.dop.import.worker.hh** [in grass-addons] - Downloads and imports single Digital Orthophotos (DOPs) in Hamburg
- **r.dop.import.worker.mv** [in grass-addons] - Downloads and imports single Digital Orthophotos (DOPs) in Mecklenburg-Vorpommern
- **r.dop.import.worker.ni** [in grass-addons] - Downloads and imports single Digital Orthophotos (DOPs) in Niedersachsen
- **r.dop.import.worker.nw** [in grass-addons] - Downloads and imports single Digital Orthophotos (DOPs) in Nordrhein-Westfalen
- **r.dop.import.worker.rp** [in grass-addons] - Downloads and imports single Digital Orthophotos (DOPs) in Rhineland-Palatine
- **r.dop.import.worker.sl** [in grass-addons] - Downloads and imports single Digital Orthophotos (DOPs) in Saarland
- **r.dop.import.worker.sn** [in grass-addons] - Downloads and imports single Digital Orthophotos (DOPs) in Sachsen
- **r.dop.import.worker.st** [in grass-addons] - Downloads and imports single Digital Orthophotos (DOPs) in Sachsen-Anhalt
- **r.dop.import.worker.th** [in grass-addons] - Downloads and imports single Digital Orthophotos (DOPs) in Thüringen
- **r.droka** [in grass-addons] - Calculates run-out distance of a falling rock mass
- **r.dsm.import** [in grass-addons] - Downloads DSM for specified federal state and aoi.
- **r.dsm.import.be** [in grass-addons] - Downloads DSM for Berlin and aoi.
- **r.dsm.import.bw** [in grass-addons] - Downloads DSM for Baden-Württemberg and aoi.
- **r.dsm.import.by** [in grass-addons] - Downloads DSM for Bayern and aoi.
- **r.dsm.import.hb** [in grass-addons] - Downloads DSM for Bremen, Bremerhaven and aoi.
- **r.dsm.import.he** [in grass-addons] - Downloads DSM for Hessen and aoi.
- **r.dsm.import.ni** [in grass-addons] - Downloads DSM for Niedersachsen and aoi.
- **r.dsm.import.sn** [in grass-addons] - Downloads DSM for Sachsen and aoi.
- **r.dsm.import.st** [in grass-addons] - Downloads DSM for Sachsen-Anhalt
- **r.dsm.import.th** [in grass-addons] - Downloads DSM for Thüringen and aoi.
- **r.dtm.import** [in grass-addons] - Downloads and imports DTM for specified federal state and aoi.
- **r.dtm.import.bb** [in grass-addons] - Downloads and imports DTM for Brandenburg and aoi.
- **r.dtm.import.be** [in grass-addons] - Downloads and imports DTM for Berlin and aoi.
- **r.dtm.import.bw** [in grass-addons] - Downloads DTM for Baden-Württemberg
- **r.dtm.import.by** [in grass-addons] - Downloads DTM for Bayern and aoi.
- **r.dtm.import.hb** [in grass-addons] - Downloads DTM for Bremen, Bremerhaven and aoi.
- **r.dtm.import.he** [in grass-addons] - Downloads DTM for Hessen and aoi.
- **r.dtm.import.hh** [in grass-addons] - Downloads DTM for Hamburg and aoi.
- **r.dtm.import.mv** [in grass-addons] - Downloads DTM for Mecklenburg-Vorpommern and aoi.
- **r.dtm.import.ni** [in grass-addons] - Downloads DTM for Niedersachsen and aoi.
- **r.dtm.import.nw** [in grass-addons] - Downloads DTM for Nordrhein-Westfalen and aoi.
- **r.dtm.import.rp** [in grass-addons] - Downloads DTM for Rheinland-Pfalz and aoi.
- **r.dtm.import.sl** [in grass-addons] - Downloads DTM for Saarland and aoi.
- **r.dtm.import.sn** [in grass-addons] - Downloads DTM for Sachsen and aoi.
- **r.dtm.import.st** [in grass-addons] - Downloads DTM for Sachsen-Anhalt
- **r.dtm.import.th** [in grass-addons] - Downloads DTM for Thüringen and aoi.
- **r.earthworks** [in grass-addons] - Terrain modeling with cut and fill operations
- **r.edm.eval** [in grass-addons] - Computes evaluation statistics for a given prediction layer
- **r.estimap.recreation** [in grass-addons] - Implementation of ESTIMAP to support mapping and modelling of ecosystem services (Zulian, 2014)
- **r.euro.ecosystem** [in grass-addons] - Sets colors and categories of European ecosystem raster data set
- **r.exdet** [in grass-addons] - Quantification of novel uni- and multi-variate environments
- **r.extract** [in grass-addons] - Extracts specified categories of an integer input map.
- **r.fidimo** [in grass-addons] - Calculating fish dispersal in a river network from source populations with species specific dispersal parameters
- **r.fill.category** [in grass-addons] - Replaces the values of pixels of a given category with values of the surrounding pixels.
- **r.flexure** [in grass-addons] - Computes lithospheric flexural isostasy
- **r.flowfill** [in grass-addons] - Moves water downhill into pools or the ocean/map edge
- **r.forcircular** [in grass-addons] - Evaluation of circular bioeconomy level of forest ecosystems
- **r.forestfrag** [in grass-addons] - Computes the forest fragmentation index (Riitters et al. 2000)
- **r.fusion** [in grass-addons] - image fusion, generalized pan-sharpening
- **r.futures.calib** [in grass-addons] - Module for calibrating patch characteristics used as input to r.futures.simulation
- **r.futures.demand** [in grass-addons] - Script for creating demand table which determines the quantity of land change expected.
- **r.futures.devpressure** [in grass-addons] - Module for computing development pressure
- **r.futures.gridvalidation** [in grass-addons] - Module for validating land change simulation on a grid
- **r.futures.parallelpga** [in grass-addons] - Module uses Patch-Growing Algorithm (PGA) to simulate urban-rural landscape structure development.
- **r.futures.pga** [in grass-addons] - Simulates landuse change using FUTure Urban-Regional Environment Simulation (FUTURES).
- **r.futures.potential** [in grass-addons] - Module for computing development potential as input to r.futures.pga
- **r.futures.potsurface** [in grass-addons] - Module for computing development potential surface from CSV file created by r.futures.potential and predictors
- **r.futures.simulation** [in grass-addons] - Simulates landuse change using FUTure Urban-Regional Environment Simulation (FUTURES).
- **r.futures.validation** [in grass-addons] - Module for land change simulation validation and accuracy assessment
- **r.geoserver.publish** [in grass-addons] - Publishes a raster map or STRDS set through the geoserver-grass-raster-datastore.
- **r.geoserver.style** [in grass-addons] - Publishes a map style based on GRASS GIS map and attaches it to a layer in GeoServer.
- **r.gradient** [in grass-addons] - Create a gradient map
- **r.gravity.terrain** [in grass-addons] - A GRASS tool to calculate gravity terrain corrections
- **r.green.biomassfor.co2** [in grass-addons] - Calculates impact and multifunctionality values
- **r.green.biomassfor.financial** [in grass-addons] - Estimates bioenergy that can be collected to supply heating plants or biomass logistic centres and that is associated wi
- **r.green.biomassfor.impact** [in grass-addons] - Calculates impact and multifunctionality values
- **r.green.biomassfor.legal** [in grass-addons] - Estimates potential bioenergy depending on forest increment, forest management and forest treatment
- **r.green.biomassfor.recommended** [in grass-addons] - Estimates potential bioenergy according to environmental restriction
- **r.green.biomassfor.technical** [in grass-addons] - Estimates the quantity of woody biomass obtained from a forest surface where extraction is possible given a particular l
- **r.green.biomassfor.theoretical** [in grass-addons] - Estimates potential bioenergy depending on forest increment, forest management and forest treatment
- **r.green.gshp.technical** [in grass-addons] - Calculate the Ground Source Heat Pump technical potential using the ASHRAE method.
- **r.green.gshp.theoretical** [in grass-addons] - Calculate the Ground Source Heat Pump potential
- **r.green.hydro.closest** [in grass-addons] - Move points to the closest vector map
- **r.green.hydro.delplants** [in grass-addons] - Delete segments where there is an existing plant
- **r.green.hydro.discharge** [in grass-addons] - Calculate average natural discharge and minimum flow following regional law an
- **r.green.hydro.financial** [in grass-addons] - Assess the financial costs and values
- **r.green.hydro.optimal** [in grass-addons] - Detect the position of the potential hydropower plants that can produce the highest possible power
- **r.green.hydro.planning** [in grass-addons] - Calculate hydropower energy potential with user's recommendations
- **r.green.hydro.recommended** [in grass-addons] - Calculate hydropower energy potential with user's recommendations
- **r.green.hydro.structure** [in grass-addons] - Compute channels and penstocks
- **r.green.hydro.technical** [in grass-addons] - Hydropower potential with technical constraints
- **r.green.hydro.theoretical** [in grass-addons] - Calculate the hydropower energy potential for each basin starting from discharge and elevation data. If existing plants 
- **r.green.install** [in grass-addons] - Check if everything of r.green is correctly installed and configured
- **r.gsflow.hydrodem** [in grass-addons] - Creates hydrologically correct MODFLOW DEM from higher-res DEM
- **r.hand** [in grass-addons] - Performs Height Above Nearest Drainage (HAND) analysis and flood inundation mapping with HAND method.
- **r.hazard.flood** [in grass-addons] - Fast procedure to detect flood prone areas.
- **r.histogram** [in grass-addons] - Draws a histogram of raster values.
- **r.hydro.flatten** [in grass-addons] - Derive elevation of water bodies for hydro-flattening
- **r.hydro.hbv.basins** [local-only] - Delineates lumped sub-basins from a DEM and outlet points, and writes area/forest-field-fraction/station-elevation-diffe
- **r.hydro.hbv.forcing** [local-only] - Reduces a climate STRDS (ERA5/ERA5-Land, MODIS, or any other daily raster time series) to a per-basin daily long-format 
- **r.hydro.swap** [local-only] - Runs a per-pixel 1-D Richards-equation soil water balance (SWAP Phase 1 port) over space-time raster datasets.
- **r.hypso** [in grass-addons] - Outputs a hypsometric and hypsographic graph.
- **r.idsm.import** [in grass-addons] - Downloads iDSM (bDOM) for specified federal state and aoi.
- **r.idsm.import.bb** [in grass-addons] - Downloads iDSM for Brandenburg and aoi.
- **r.idsm.import.hh** [in grass-addons] - Downloads iDSM for Hamburg and aoi.
- **r.idsm.import.mv** [in grass-addons] - Downloads iDSM for Mecklenburg-Vorpommern and aoi.
- **r.idsm.import.nw** [in grass-addons] - Downloads iDSM for Nordrhein-Westfalen and aoi.
- **r.idsm.import.rp** [in grass-addons] - Downloads iDSM for Rheinland-Pfalz and aoi.
- **r.import.ghs** [in grass-addons] - Downloads and imports Global Human Settlement data (provided by the JRC, European Commission).
- **r.import.gong_lc** [in grass-addons] - Downloads and imports Gong et al. global land cover raster map.
- **r.import.probav_lc** [in grass-addons] - Downloads and imports PROBA-V land cover raster maps from https://zenodo.org/record/3939050.
- **r.import.worker** [in grass-addons] - Runs r.import as a worker in different mapsets.
- **r.in.ahn** [in grass-addons] - Imports dtm, dsm or chm from the AHN (Actueel Hoogtebestand Nederland (AHN), versions 2–6.
- **r.in.ahn.laz** [in grass-addons] - Downloads LAZ tiles from the AHN (Actueel Hoogtebestand Nederland (AHN), versions 2–6, and optionally processes each til
- **r.in.dem** [local-only] - Imports a DEM covering the current region (or an explicit area) from the Copernicus GLO-30/GLO-90 global DEM (public, no
- **r.in.ecostress** [local-only] - Downloads ECOSTRESS thermal imagery (land surface temperature, radiance, evapotranspiration and derived products) from N
- **r.in.emit** [local-only] - Downloads NASA EMIT L2A Surface Reflectance or L2B methane/carbon dioxide granules via NASA CMR/LP DAAC and optionally i
- **r.in.etopo** [local-only] - Downloads NOAA ETOPO 2022 global topography and bathymetry (15, 30 or 60 arc-second) for an area and imports it.
- **r.in.geoglam** [local-only] - Lists and downloads GEOGLAM Crop Monitor raster maps from the GEOGLAM ArcGIS WMTS tile service.
- **r.in.landcover** [local-only] - Downloads and imports land cover / land use rasters from Microsoft Planetary Computer or Google Earth Engine using the c
- **r.in.landsat** [local-only] - Downloads and imports Landsat Collection 2 Level-2 (surface reflectance + surface temperature) imagery using the cubo li
- **r.in.lidarhd** [local-only] - Downloads and imports IGN LiDAR HD GeoTIFF tiles (MNT/MNS/MNH) covering the current region.
- **r.in.modis** [local-only] - Downloads and imports any MODIS product available on the Microsoft Planetary Computer STAC catalogue (surface reflectanc
- **r.in.nasadem** [in grass-addons] - Creates a DEM from 1 arcsec NASADEM tiles.
- **r.in.ogc.coverages** [in grass-addons] - Downloads and imports data from OGC API Coverages server.
- **r.in.s1_scl** [local-only] - Downloads successive Sentinel-1 SLC images of one track for temporal coherence mapping.
- **r.in.s1slc** [local-only] - Imports Sentinel-1 SLC (Single Look Complex) SAFE products in radar geometry.
- **r.in.sen2gri** [local-only] - Downloads and imports Sentinel-2 GRI L1C tiles from the Copernicus Data Space Ecosystem STAC catalogue; matching tiles a
- **r.in.sentinel** [local-only] - Downloads and imports Sentinel-1 SAR and Sentinel-2 optical imagery using the cubo library via Microsoft Planetary Compu
- **r.in.srtm.region** [in grass-addons] - Creates a DEM from 3 arcsec SRTM v2.1 or 1 arcsec SRTM v3 tiles.
- **r.in.ssurgo** [in grass-addons] - Download and import SSURGO data from the USDA for a specified soil survey area.
- **r.in.usgs** [in grass-addons] - Download user-requested products through the USGS TNM API
- **r.in.vect** [in grass-addons] - Converts an external vector layer to a raster layer using gdal.Rasterize and imports this raster layer.
- **r.in.viirs** [local-only] - Queries, downloads and imports VIIRS Day/Night Band radiance (Suomi-NPP, NOAA-20, NOAA-21) from the NOAA Open Data Disse
- **r.in.wcs** [in grass-addons] - Downloads and imports coverage from WCS server.
- **r.incora.change** [in grass-addons] - Runs r.change.stats and does post processing for incora.
- **r.incora.postproc** [in grass-addons] - Postprocesses classification maps containing a mixed pixels class.
- **r.info.iso** [in grass-addons] - Creates metadata based on ISO standard for specified raster map.
- **r.lake.series** [in grass-addons] - Fills lake at given point(s) to given levels.
- **r.landscape.evol** [in grass-addons] - Simulates the cumulative effect of erosion and deposition on a landscape over time.
- **r.landscape.evol.old** [in grass-addons] - Simulates the cumulative effect of erosion and deposition on a landscape over time.
- **r.learn.ml** [in grass-addons] - Supervised classification and regression of GRASS rasters using the python scikit-learn package
- **r.learn.predict** [in grass-addons] - Apply a fitted scikit-learn estimator to rasters in a GRASS GIS imagery group.
- **r.learn.train** [in grass-addons] - Supervised classification and regression of GRASS rasters using the python scikit-learn package.
- **r.local.relief** [in grass-addons] - Creates a local relief model from elevation map.
- **r.manning** [in grass-addons] - Converts land cover raster to Manning's roughness coefficient raster.
- **r.mapcalc.tiled** [in grass-addons] - Runs r.mapcalc in parallel over tiles.
- **r.mapcalc.worker** [in grass-addons] - Runs r.mapcalc as a worker in different mapsets.
- **r.maxent.lambdas** [in grass-addons] - Computes raw or logistic prediction maps from MaxEnt lambdas files
- **r.maxent.predict** [in grass-addons] - Use a Maxent model to create a suitability distribution layer
- **r.maxent.setup** [in grass-addons] - Helper module to install Maxent to the addon directory
- **r.maxent.train** [in grass-addons] - Create and train a Maxent model
- **r.mblend** [in grass-addons] - Blends two rasters of different spatial resolution.
- **r.mcda.ahp** [in grass-addons] - Generates a raster map classified with analytic hierarchy process (AHP).
- **r.mcda.input** [in grass-addons] - Generates a raster map classified with Dominance Rough Set Approach. Use *.rls file from JAMM, 4eMka2 etc.
- **r.mcda.output** [in grass-addons] - Exports criteria raster maps and decision raster map in a *.isf file (e.g. 4eMka2, jMAF) for dominance rough set approac
- **r.mcda.roughset** [in grass-addons] - Generates a MCDA map from several criteria maps using Dominance Rough Set Approach.
- **r.mcda.topsis** [in grass-addons] - Generates a MCDA map based on TOPSIS algorthm.
- **r.meb** [in grass-addons] - Compute the multivariate environmental bias (MEB)
- **r.mess** [in grass-addons] - Computes multivariate environmental similarity surface (MES)
- **r.mregression.series** [in grass-addons] - Calculates multiple regression between time series: Y(t) = b1*X1(t) + ... + bn*Xn(t).
- **r.mwprecip** [in grass-addons] - Module for working with microwave links
- **r.ndsm.import** [in grass-addons] - Downloads DSM and DTM for specified federal state and aoi and creates a single file of a normalised DSM.
- **r.ndsm.import.nw** [in grass-addons] - Downloads DSM for Nordrhein-Westfalen and aoi.
- **r.niche.similarity** [in grass-addons] - Computes niche overlap or similarity
- **r.noaa.atlas14** [in grass-addons] - Downloads and imports NOAA Atlas 14 precipitation-frequency data from the PFDS point service or official GIS grid packag
- **r.northerness.easterness** [in grass-addons] - Calculation of northerness, easterness and the interaction between northerness and slope
- **r.null.all** [in grass-addons] - Manages NULL values of raster maps in a mapset or their subset.
- **r.object.activelearning** [in grass-addons] - Active learning for classifying raster objects
- **r.object.spatialautocor** [in grass-addons] - Spatial autocorrelation of raster objects
- **r.object.thickness** [in grass-addons] - Evaluates minimum, maximum and mean thickness of objects of a given category on a raster map.
- **r.out.3mf** [in grass-addons] - Exports a raster DEM to 3MF or STL format for 3D printing, with optional hollow mold and multi-color output.
- **r.out.kde** [in grass-addons] - Exports raster with variable transparency into an image file
- **r.out.legend** [in grass-addons] - Create an image file showing the legend of a raster map
- **r.out.maxent_swd** [in grass-addons] - Exports map data as input to MaxEnt in SWD format
- **r.out.ntv2** [in grass-addons] - Exports NTv2 datum transformation grid
- **r.out.rgb** [in grass-addons] - Exports a RGB raster scene as multilayer GeoTiff and returns a SLD for the RGB composite.
- **r.patch.smooth** [in grass-addons] - Module for patching rasters with smoothing along edges
- **r.popgrowth** [in grass-addons] - Set of population models (fisheries science)
- **r.random.walk** [in grass-addons] - Performs a 2D random walk inside the computational region and returns the resulting walk.
- **r.random.weight** [in grass-addons] - Generates a binary raster layer with a random selection of raster cells depending on the weight of each cell in the inpu
- **r.recode.attr** [in grass-addons] - Recode raster based on the values in one or more columns in a csv file.
- **r.richdem** [in grass-addons] - Collection of terrain-analysis modules wrapping RichDEM.
- **r.richdem.breachdepressions** [in grass-addons] - Breach depressions in a DEM using RichDEM
- **r.richdem.dephier** [in grass-addons] - Compute the depression hierarchy of a DEM using RichDEM
- **r.richdem.filldepressions** [in grass-addons] - Fill depressions in a DEM using RichDEM
- **r.richdem.flowaccumulation** [in grass-addons] - Calculate flow accumulation using RichDEM
- **r.richdem.fsm** [in grass-addons] - Apply one Fill-Spill-Merge step to redistribute surface water using RichDEM
- **r.richdem.resolveflats** [in grass-addons] - Resolve flat areas in a DEM by imposing a local gradient using RichDEM
- **r.richdem.terrainattribute** [in grass-addons] - Calculate terrain attributes using RichDEM
- **r.rock.stability** [in grass-addons] - A tool for preliminary rock failure susceptibility mapping.
- **r.roughness.vector** [in grass-addons] - Calculates surface roughness in a moving-window, as the orientation of vectors normal to surface planes.
- **r.runoff** [in grass-addons] - Computes runoff depth, volume and peak discharge for each cell using SCS Curve Number method.
- **r.sample.category** [in grass-addons] - Create sampling points from each category in a raster map
- **r.series.boxplot** [in grass-addons] - Draws the boxplot of raster values of a series of input rasters.
- **r.series.decompose** [in grass-addons] - Calculates decomposition of time series X.
- **r.series.diversity** [in grass-addons] - Compute diversity indici over input layers
- **r.series.filter** [in grass-addons] - Performs filtering of raster time series X (in time domain).
- **r.shaded.pca** [in grass-addons] - The combined shades highlight terrain features which wouldn't be visible using standard shading technique.
- **r.shalstab** [in grass-addons] - A model for shallow landslide susceptibility.
- **r.sim.terrain** [in grass-addons] - Dynamic landscape evolution model
- **r.skyview** [in grass-addons] - Computes skyview factor visualization technique.
- **r.slope.direction** [in grass-addons] - Calculates slope following a direction raster.
- **r.slopeunits.clean** [in grass-addons] - Clean results of r.slopeunits.create
- **r.slopeunits.create** [in grass-addons] - Create a raster layer of slope units
- **r.slopeunits.metrics** [in grass-addons] - Create metrics for slope units
- **r.slopeunits.optimize** [in grass-addons] - Optimize inputs for slope units
- **r.soillossbare** [in grass-addons] - Calculates annual soil loss [t/(ha*a)] for bare soil. Use r.soillosscropland.py afterwards for grown soil.
- **r.soils.rosetta** [in grass-addons] - Estimate van Genuchten soil hydraulic parameters from soil texture using the ROSETTA pedotransfer model.
- **r.stream.variables** [in grass-addons] - Calculation of contiguous stream-specific variables that account for the upstream environment (based on r.stream.watersh
- **r.stream.watersheds** [in grass-addons] - Sub-watershed and sub-stream delineation based on the drainage direction and a gridded stream network.
- **r.subdayprecip.design** [in grass-addons] - Computes subday design precipitation totals.
- **r.suitability.regions** [in grass-addons] - From suitability map to suitable regions
- **r.sun.daily** [in grass-addons] - Runs r.sun for multiple days in loop (mode 2)
- **r.sun.hourly** [in grass-addons] - Runs r.sun in loop for given time range within one day (mode 1 or 2)
- **r.surf.nnbathy** [in grass-addons] - Interpolates a raster map using the nnbathy natural neighbor interpolation program.
- **r.surf.volcano** [in grass-addons] - Creates an artificial surface resembling a seamount or cone volcano.
- **r.survey** [in grass-addons] - Returns maps of visibility indexes from multiple survey points
- **r.terrain.texture** [in grass-addons] - Unsupervised nested-means algorithm for terrain classification
- **r.texture.tiled** [in grass-addons] - Runs r.texture in parallel over tiles
- **r.threshold** [in grass-addons] - Find optimal threshold for stream extraction
- **r.timeofconcentration** [in grass-addons] - Computes per-cell time of concentration (Tc) using the Kirpich equation from longest upstream flow-path length and path-
- **r.to.vect.lines** [in grass-addons] - Convert raster rows to vector lines.
- **r.to.vect.tiled** [in grass-addons] - Converts a raster map into vector tiles.
- **r.tpi** [in grass-addons] - Calculates the multiscale topographic position index
- **r.tri** [in grass-addons] - Computes the Terrain Ruggedness Index.
- **r.univar_main** [in grass-addons] - Calculates univariate statistics from the
- **r.valley.bottom** [in grass-addons] - Calculation of Multi-resolution Valley Bottom Flatness (MrVBF) index
- **r.vect.stats** [in grass-addons] - Bins vector points into a raster map.
- **r.vector.ruggedness** [in grass-addons] - Vector Ruggedness Measure
- **r.viewshed.cva** [in grass-addons] - Undertakes a "cumulative viewshed analysis" using a vector points map as input "viewing" locations, using r.viewshed to 
- **r.viewshed.exposure** [in grass-addons] - Computes visual exposure to defined exposure source using weighted parametrised cumulative viewshed analysis.
- **r.vif** [in grass-addons] - To calculate the stepwise variance inflation factor.
- **r.water.validate** [in grass-addons] - Compares estimated watermap with raster reference.
- **r.width.funct** [in grass-addons] - Calculates the Width Function of a watershed basin.
- **r.windfetch** [in grass-addons] - Computes wind fetch which is the length of water over which winds blow without obstruction
- **r.zonal.classes** [in grass-addons] - Calculates zonal classes proportion describing raster areas's composition, e.g., in terms of land-cover classes.

## family r3

- **r3.count.categories** [in grass-addons] - Count categories in vertical direction
- **r3.forestfrag** [in grass-addons] - Computes the forest fragmentation index (Riitters et al. 2000)
- **r3.to.group** [in grass-addons] - Convert a 3D raster map to imagery group

## family t

- **t.basgra** [local-only] - Runs the BASGRA_N grassland model (growth, nitrogen, snow, soil frost, winter survival, forage quality) on every pixel f
- **t.crop.ef** [local-only] - Computes evaporative fraction (and optionally actual ET) per date from a land surface temperature STRDS, using an automa
- **t.crop.season** [local-only] - Derives crop development stage and irrigation status from Sentinel-1/Sentinel-2 time series (STRDS) over a period of int
- **t.crop.stage** [local-only] - Estimates per-pixel crop growth stage (A-E) from an NDVI space time raster dataset.
- **t.crop.yield** [local-only] - Estimates crop yield at harvest, using climate-responsive light-use efficiency and Harvest Index derived from a crop tra
- **t.drought** [local-only] - Computes gridded drought indices (SPI, SPEI) as space-time raster datasets, from precipitation/PET STRDS imported via t.
- **t.geoserver.publish** [in grass-addons] - Exports GRASS GIS STRDS to GeoServer and styles it.
- **t.graminr** [local-only] - Runs the GraMinR grassland growth models over every grassland pixel of a region and writes one space-time raster dataset
- **t.in.ecmwf** [local-only] - Downloads ECMWF open-data forecasts (IFS 0.25 or 0.1 degree, AIFS 0.25 degree) and imports them as space-time raster dat
- **t.in.eoarchive** [in grass-addons] - Imports an EO collection from an archive as STRDS
- **t.in.era5** [local-only] - Imports ERA5-Land (falling back to plain ERA5, by default via the public ARCO-ERA5 Google Cloud archive) daily climate v
- **t.in.hycom** [local-only] - Downloads HYCOM global ocean analyses and forecasts (currents, temperature, salinity, sea surface height) and imports th
- **t.in.rainfall** [local-only] - Downloads rainfall (GPM IMERG, ERA5, TerraClimate) from the Microsoft Planetary Computer and imports it as space-time ra
- **t.info.iso** [in grass-addons] - Lists information about space time datasets and maps.
- **t.oil.drift** [local-only] - Lagrangian drift of surface oil driven by current and wind space-time raster datasets, forwards or backwards in time, on
- **t.rast.aggregate.seasons** [in grass-addons] - Calculates seasonal data according to astronomical seasons.
- **t.rast.boxplot** [in grass-addons] - Draws the boxplot of the raster maps of a space-time raster dataset
- **t.rast.climatologies** [in grass-addons] - Calculates climatologies from a space time raster dataset of absolute temporal type
- **t.rast.import.netcdf** [in grass-addons] - Import netCDF files that adhere to the CF convention as STRDS.
- **t.rast.kappa** [in grass-addons] - Calculate kappa parameter in a space time raster dataset
- **t.rast.line** [in grass-addons] - Draws line plots of the raster maps in a space-time raster dataset
- **t.rast.mosaic** [in grass-addons] - Removes clouds, try to fill raster gaps using r.series and r.series.lwr and aggregates temporally the maps of a space ti
- **t.rast.null** [in grass-addons] - Manages NULL-values of a given space time raster dataset.
- **t.rast.out.xyz** [in grass-addons] - Export space time raster dataset to a CSV file.
- **t.rast.patch** [in grass-addons] - Patches multiple space time raster maps into a single raster map using r.patch.
- **t.rast.stl** [in grass-addons] - STL decomposition (seasonal/trend/remainder) of time series of selected point
- **t.rast.vi** [in grass-addons] - Calculate vegetation indices for temporal datasets
- **t.rast.what.aggr** [in grass-addons] - Sample a space time raster dataset at specific vector point map returning aggregate values and write the output to stdou
- **t.rast.whatcsv** [in grass-addons] - Sample a space time raster dataset at specific space-time point coordinates from a csv file and write the output to stdo
- **t.sentinel.import** [in grass-addons] - Downloads and imports multiple Sentinel-2 scenes in parallel and creates a STRDS.
- **t.sentinel.mask** [in grass-addons] - Creates a space time raster data set of cloud masks and shadow masks by running i.sentinel.mask parallelized.
- **t.sentinel_1.watermasks** [in grass-addons] - Calculates water masks from Sentinel-1 scenes and registers them in a space time dataset.
- **t.spei** [local-only] - Computes an EDO/EFFIS-style monthly SPEI drought-monitoring STRDS from precipitation and min/max temperature (via t.in.e
- **t.stac.catalog** [in grass-addons] - Get STAC API Catalog metadata
- **t.stac.collection** [in grass-addons] - Get STAC API collection metadata
- **t.stac.item** [in grass-addons] - Downloads and imports data from a STAC API server.
- **t.water.hazard** [in grass-addons] - Takes an input watermask STRDS generated by t.sentinel_1.watermasks and calculates flood frequency and flood depth maps 

## family v

- **v.area.weigh** [in grass-addons] - Rasterize vector areas using weights
- **v.boxplot** [in grass-addons] - Draws a boxplot of values from a specified attribute column in a vector dataset, with an optional grouping based on cate
- **v.build.pg** [in grass-addons] - Builds PostGIS topology for vector map linked via v.external.
- **v.centerline** [in grass-addons] - Creates a central line of a map of lines
- **v.check.federal_state** [in grass-addons] - Checks in which German federal state an area of interest is located.
- **v.civil** [in grass-addons] - Generates a alignment for designing roads, channels, and ports in civil engineering
- **v.class.ml** [in grass-addons] - Classification of a vector maps based on the values in attribute tables
- **v.class.mlR** [in grass-addons] - Provides supervised support vector machine classification
- **v.class.mlpy** [in grass-addons] - Vector supervised classification tool which uses attributes as classification parametres (order of columns matters, name
- **v.clean.ogr** [in grass-addons] - Imports vector data into a GRASS vector map, cleans the data topologically, and exports them again using OGR library.
- **v.colors2** [in grass-addons] - Sets color rules for features in a vector map using a numeric attribute column.
- **v.concave.hull** [in grass-addons] - Creates a concave hull around points.
- **v.convert.all** [in grass-addons] - Converts all older versions of GRASS vector maps in current mapset to current format.
- **v.db.pyupdate** [in grass-addons] - Updates a column in a vector attribute table using Python code
- **v.disaggregate.population** [in grass-addons] - Disaggregates population based on vector admin areas, vector urban areas and a high resolution population raster data.
- **v.divide.training_validation** [in grass-addons] - divides data into training and validation data.
- **v.example** [in grass-addons] - {SHORT DESCRIPTION}.
- **v.explode** [in grass-addons] - "Explode" polylines, splitting them to separate lines (uses v.split + v.category)
- **v.external.all** [in grass-addons] - Links all OGR layers available in given OGR datasource.
- **v.faultdirections** [in grass-addons] - Creates a polar plot of fault directions
- **v.fixed.segmentpoints** [in grass-addons] - segment points along a vector line with fixed distances
- **v.flexure** [in grass-addons] - Lithospheric flexure: gridded deflections from scattered point loads
- **v.gsflow.export** [in grass-addons] - Export databse tables and pour point for GSFLOW input and control files
- **v.gsflow.gravres** [in grass-addons] - Set parameters for GSFLOW Hydrologic Response Units (HRUs)
- **v.gsflow.grid** [in grass-addons] - Builds grid for the MODFLOW component of GSFLOW
- **v.gsflow.hruparams** [in grass-addons] - Set parameters for GSFLOW Hydrologic Response Units (HRUs)
- **v.gsflow.mapdata** [in grass-addons] - Upload data to PRMS data
- **v.gsflow.reaches** [in grass-addons] - Build stream "reaches" that link PRMS segments to MODFLOW cells
- **v.gsflow.segments** [in grass-addons] - Prepares stream segments for PRMS and GSFLOW
- **v.habitat.dem** [in grass-addons] - Calculates DEM derived characteristics of habitats.
- **v.histogram** [in grass-addons] - Draws the histogram of values in a vector attribute column
- **v.in.ags** [in grass-addons] - Downloads features from an ArcGIS Server REST API endpoint \
- **v.in.area** [in grass-addons] - Checks if the input vector map (geometry type is points or polygons) is partly located inside a given area.
- **v.in.coastline** [local-only] - Downloads the OpenStreetMap coastline for the computational region and optionally builds land areas.
- **v.in.csv** [in grass-addons] - 
- **v.in.gadm** [local-only] - Downloads GADM global administrative boundaries and imports them.
- **v.in.gazetteer** [local-only] - Downloads named inhabited places within the current region from OpenStreetMap and classifies them by cartographic symbol
- **v.in.gbif** [in grass-addons] - importing of GBIF species distribution data
- **v.in.geopaparazzi** [in grass-addons] - Imports data from Geopaparazzi database.
- **v.in.gns** [in grass-addons] - Imports US-NGA GEOnet Names Server (GNS) country files into a GRASS vector points map.
- **v.in.gps** [in grass-addons] - Import waypoints, routes, and tracks from a GPS receiver or GPS download file into a vector map.
- **v.in.gsriver** [local-only] - Downloads and imports the GSriver global river vector dataset.
- **v.in.natura2000** [in grass-addons] - importing of Natura 2000 spatial data of protected areas
- **v.in.ogc.features** [in grass-addons] - Downloads and imports data from OGC API Features server.
- **v.in.osm** [in grass-addons] - Imports OpenStreetMap data into GRASS GIS.
- **v.in.pygbif** [in grass-addons] - Search and import GBIF species distribution data
- **v.in.redlist** [in grass-addons] - importing of IUCN Red List Spatial Data
- **v.in.survey** [in grass-addons] - Creates multiple vector layers from just one textfile
- **v.in.warspotting** [local-only] - Imports material losses from the WarSpotting API (ukr.warspotting.net) as points.
- **v.in.wfs2** [in grass-addons] - Downloads and imports data from WFS server.
- **v.incora.training_data** [in grass-addons] - Creates a vector map containing training points from a set of rules.
- **v.info.iso** [in grass-addons] - Creates metadata based on ISO standard for specified vector map.
- **v.isochrones** [in grass-addons] - Creates isochrones from a road map and starting points
- **v.krige** [in grass-addons] - Performs ordinary or block kriging for vector maps.
- **v.lidar.mcc** [in grass-addons] - Reclassifies points of a LiDAR point cloud as ground / non-ground using a multiscale curvature based classification algo
- **v.link.precip** [in grass-addons] - Links time-windows to vector link map.
- **v.mapcalc** [in grass-addons] - Vector map calculator.
- **v.maxent.swd** [in grass-addons] - Export raster values at given point locations as text file in SWD format for input in Maxent. In addition, the addon can
- **v.median** [in grass-addons] - Return the barycenter of a cloud of point.
- **v.mrmr** [in grass-addons] - Perform Minimum Redundancy Maximum Relevance Feature Selection on a GRASS Attribute Table
- **v.multi2singlepart** [in grass-addons] - Split multi-part polygons into single-part polygons.
- **v.neighborhoodmatrix** [in grass-addons] - Exports the neighborhood matrix of polygons in a vector map
- **v.net.curvedarcs** [in grass-addons] - Draws curved arcs between points (e.g. flows)
- **v.out.geojson** [in grass-addons] - Exports vector map to GeoJSON format into projection with given EPSG code.
- **v.out.gps** [in grass-addons] - Exports a vector map to a GPS receiver or file format supported by GPSBabel.
- **v.out.png** [in grass-addons] - Export vector map as PNG
- **v.photo.geometry** [in grass-addons] - Derives camera pose, ground sample distance, image footprints, flight path, and overlap from a directory of aerial photo
- **v.ply.rectify** [in grass-addons] - Imports PLY points, georeferences and exports them.
- **v.profile.points** [in grass-addons] - Creates a profile (transect) from points
- **v.rast.bufferstats** [in grass-addons] - 
- **v.rast.move** [in grass-addons] - Move vertices by distance specified in a raster
- **v.scatterplot** [in grass-addons] - Plots the values of two columns in the attribute table of an input vector layer in a scatterplot.
- **v.sort.points** [in grass-addons] - Sorts a vector point map according to a numeric column
- **v.stats** [in grass-addons] - Calculates vector statistics
- **v.strds.stats** [in grass-addons] - Calculates univariate statistics from given space-time raster datasets based on a vector map
- **v.stream.inbasin** [in grass-addons] - Subset a stream network into just one of its basins
- **v.stream.network** [in grass-addons] - Build a linked stream network: each link knows its downstream link
- **v.stream.order** [in grass-addons] - Compute the stream order of stream networks stored in a vector map at specific outlet vector points
- **v.stream.profiler** [in grass-addons] - Build a linked stream network: each link knows its downstream link
- **v.surf.icw** [in grass-addons] - IDW interpolation, but distance is cost to get to any other site.
- **v.surf.nnbathy** [in grass-addons] - Interpolates a raster map using the nnbathy natural neighbor interpolation program.
- **v.surf.rst.cv** [in grass-addons] - Performs a cross-validation procedure to optimize the parameterization of v.surf.rst.
- **v.tin.to.rast** [in grass-addons] - Converts (rasterize) a TIN map into a raster map
- **v.to.rast.multi** [in grass-addons] - Create raster maps for multiple numeric attribute columns of a vector map
- **v.tonlesap.model** [local-only] - Multi-criteria pairwise-comparison outranking model for site suitability (Tonle Sap villages)
- **v.transects** [in grass-addons] - Creates transect lines or quadrilateral areas at regular intervals perpendicular to a polyline.
- **v.vect.stats.multi** [in grass-addons] - Computes isochrones from collection point in a sewershed
- **v.what.rast.label** [in grass-addons] - Uploads raster values and labels to vector point layer
- **v.what.rast.multi** [in grass-addons] - Uploads values of multiple rasters at positions of vector points to the table.
- **v.what.spoly** [in grass-addons] - Queries vector map with overlapping "spaghetti" polygons (e.g. Landsat footprints) at given location. Polygons must have
- **v.what.strds.timestamp** [in grass-addons] - Uploads space time raster dataset values to the attribute table at positions of vector points in space and time.

