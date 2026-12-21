# Online sources index — GRASS GIS recipes, tutorials and courses

Live online recipe/tutorial/guide pages for GRASS GIS 8.x, grouped by theme.
Every URL below was retrieved on **2026-12-20** (page fetched directly, or URL
confirmed in a returned search-result listing); nothing was marked `dead?`.
Entries marked "mirror" are the same material at a second stable host.
Local companion pages: this directory's `*.md` recipes.

## Import, export & data management

### Getting data into GRASS: building the North Carolina sample dataset
https://grass.osgeo.org/learn/tutorials/content/tutorials/import_data/import_data.html
teaches: every ingestion path — files, linking vs importing, on-the-fly reprojection, add-ons that talk to web services, Python fetchers.
best for: deciding r.in.gdal vs r.import vs r.external vs v.* for a new dataset; accessed 2026-12-20.

### Unleash the power of GRASS GIS at US-IALE 2017
https://grasswiki.osgeo.org/wiki/Unleash_the_power_of_GRASS_GIS_at_US-IALE_2017
teaches: database/project/mapset structure, shapefile import, computational region, Python and R scripting, spatio-temporal basics, lidar binning.
best for: one-workshop fundamentals of import + region discipline with runnable exercise data; accessed 2026-12-20.

### GRASS GIS for ArcGIS users
https://grasswiki.osgeo.org/wiki/GRASS_GIS_for_ArcGIS_users
teaches: mapping ArcGIS data-model operations and cartography habits onto GRASS equivalents.
best for: translating a known ArcGIS workflow (incl. hardcopy cartography) into modules; accessed 2026-12-20.

### Basic Vector Data Analysis with GRASS
https://grass.osgeo.org/learn/tutorials/content/tutorials/vector_analysis/vector_analysis.html
teaches: attribute exploration, select by attribute/location, buffering, overlay, counting features per area.
best for: post-import vector hygiene and analysis in Python; accessed 2026-12-20.

## Imagery & remote sensing

### Introduction to Remote Sensing with GRASS
https://grass.osgeo.org/learn/tutorials/content/tutorials/remote_sensing_visualization/GRASS_remotesensing.html
teaches: multi-band analysis and visualization — image fusion, environmental indices, PCA dimensionality reduction.
best for: first RS product line from a multispectral scene (GUI-first); accessed 2026-12-20.

### SENTINEL — GRASS-Wiki
https://grasswiki.osgeo.org/wiki/SENTINEL
teaches: the i.sentinel add-on family (search, download, import, preproc, mask, coverage) and data-source options.
best for: orientation + pitfalls of Copernicus access (accounts, LTA/archive policies); accessed 2026-12-20.

### Toolset for download and processing of Copernicus Sentinel products (i.sentinel)
https://grass.osgeo.org/grass-stable/manuals/addons/i.sentinel.html
teaches: authoritative module-by-module reference for i.sentinel.download/import/preproc/mask.
best for: exact option semantics when automating Sentinel-2 pipelines; accessed 2026-12-20.

### Ejercicio: Datos satelitales en GRASS GIS (Spanish)
https://veroandreo.github.io/curso-grass-gis/unidad_2/exercise_sentinel2.html
teaches: full S2 chain in notebooks — search/download/import (with patterns and `-j` metadata), L1C vs L2A handling, cloud and shadow masking with i.sentinel.mask + r.mask, semantic labels via r.support, indices, segmentation and supervised classification.
best for: the most complete worked Sentinel-2 solving chain available; accessed 2026-12-20.

### GISMentors — GRASS GIS Workshop Jena, Unit 20: Sentinel downloader
https://gismentors.github.io/grass-gis-workshop-jena/units/20.html
teaches: CDSE account/settings setup, query filters (area_relation, clouds, producttype), import with pattern + link (`-l`) + cloud mask flags.
best for: current best-practice Sentinel-2 acquisition commands incl. i.eodag/eodag note; accessed 2026-12-20.

### GRASS GIS 8 (Part 2): Processing multitemporal EO data (video lecture)
https://av.tib.eu/media/55239
teaches: multitemporal EO processing with the t.* framework and the i.sentinel toolset (download, atmospheric/topographic correction, cloud/shadow masking).
best for: seeing the whole EO time-series workflow narrated by upstream developers (Neteler/Landa era material); accessed 2026-12-20.

### Procesamiento digital de imágenes satelitales y SIG — MAIE course (Spanish)
https://gitlab.com/veroandreo/maie-procesamiento
teaches: OBIA and time-series classes with a curated add-on list (i.landsat, i.fusion.hpf, r.learn.ml, i.wi, i.superpixels.slic, i.segment.uspo, r.hants, r.seasons, ...), SPOT object-based classification exercises.
best for: knowing which add-ons a professional RS course standardises on; accessed 2026-12-20.

## Temporal (TGRASS)

### Category:Temporal — GRASS-Wiki
https://grasswiki.osgeo.org/wiki/Category:Temporal
teaches: entry point to all wiki temporal pages (temporal algebra GSoC notes, R time-series bridges, seasonal aggregation).
best for: mapping the temporal documentation landscape; accessed 2026-12-20.

### Time series management and visualization
https://grass.osgeo.org/learn/tutorials/content/tutorials/time_series/time_series_management_and_visualization.html
teaches: STRDS concepts, t.create/t.register, listing/querying, g.gui.tplot and animation.
best for: correct registration semantics (instances vs intervals, absolute vs relative); accessed 2026-12-20.

### Time series gap filling
https://grass.osgeo.org/learn/tutorials/content/tutorials/time_series/time_series_gap_filling.html
teaches: multiple gap-filling methods for raster time series and when each is defensible.
best for: cloud-gap repair strategy beyond "run the interpolation module"; accessed 2026-12-20.

### Temporal algebra (anomalies and phenology)
https://grass.osgeo.org/learn/tutorials/content/tutorials/time_series/time_series_algebra.html
teaches: t.rast.algebra expressions to derive anomalies and phenology metrics.
best for: learning the `{op,topology}` algebra syntax on real problems; accessed 2026-12-20.

### Time series querying with vector data
https://grass.osgeo.org/learn/tutorials/content/tutorials/time_series/time_series_query_with_vector.html
teaches: querying raster STRDS with vector geometries and working with vector time series.
best for: zonal time-series extraction and STVDS workflows; accessed 2026-12-20.

## Hydrology

### Creating watersheds — GRASS-Wiki
https://grasswiki.osgeo.org/wiki/Creating_watersheds
teaches: classic watershed delineation sequence with r.watershed/r.water.outlet.
best for: the minimal correct basin delineation recipe and its historical pitfalls; accessed 2026-12-20.

### R.stream.* modules — GRASS-Wiki
https://grasswiki.osgeo.org/wiki/R.stream.*_modules
teaches: stream network analysis family — ordering (Strahler/Horton/Shreve/Hack), basins from outlets, distance/slope along streams.
best for: choosing between r.stream.extract outputs and the r.stream.* add-ons; accessed 2026-12-20.

### Physically-based hydrologic modeling using GRASS r.topmodel (workshop)
https://workshop.isnew.info/nsf-pose-2025-r.topmodel/
teaches: preparing GRASS hydrological outputs as TOPMODEL inputs, Bash+R driven modelling.
best for: linking GRASS watershed outputs to a real rainfall-runoff model; accessed 2026-12-20.

### Hydro-flattening a Digital Elevation Model
https://grass.osgeo.org/learn/tutorials/content/tutorials/hydro_flattening/hydro_flatenning.html
teaches: enforcing hydrologically correct water surfaces on LiDAR DEMs (burning, leveling, breaklines).
best for: DEM post-processing for hydro apps — the step everyone skips; accessed 2026-12-20.

### Parallelization of overland flow and sediment transport simulation (SIMWE)
https://grass.osgeo.org/learn/tutorials/content/tutorials/parallelization/SIMWE_parallelization.html
teaches: splitting SIMWE runs by subwatershed and running them in parallel.
best for: task-level parallelism patterns (also template for other whole-region modules); accessed 2026-12-20.

## Python scripting & automation

### GRASS Python Scripting Library — GRASS-Wiki
https://grasswiki.osgeo.org/wiki/GRASS_Python_Scripting_Library
teaches: the *_command() family, parse/pipe/feed idioms, NumPy interfacing, temporary regions, NULL handling, cleanup patterns.
best for: the definitive grass.script idiom reference with worked examples; accessed 2026-12-20.

### Get started with GRASS & Python in Jupyter Notebooks
https://grass.osgeo.org/learn/tutorials/content/tutorials/get_started/fast_track_grass_and_python.html
teaches: grass.jupyter setup and rendering maps/plots from notebooks.
best for: new Python users bootstrapping GRASS in Jupyter; accessed 2026-12-20.

### GRASS for Remote Sensing data processing with Jupyter Notebooks (FOSS4G workshop)
https://grass.osgeo.org/learn/tutorials/content/tutorials/external/GRASS_for_EO_in_Jupyter.html
teaches: EO processing driven from notebooks/Colab — download, preprocess, indices, classification, time series.
best for: scripted RS production patterns in Python (incl. Colab constraints); accessed 2026-12-20.

### Machine Learning in GRASS GIS using Python (r.learn.ml2)
https://stevenpawley.github.io/r.learn.ml2/
teaches: scikit-learn train/predict split (r.learn.train/r.learn.predict), feature importance, Python quickstart with RasterStack.
best for: production ML model persistence and reuse across projects; accessed 2026-12-20.

### Random Forest Classification tutorial (Brendan Harmon)
https://baharmon.github.io/tutorials/ecology/random-forest.html
teaches: end-to-end RF classification in notebooks using grass.tools: digitize training, group building, train/predict, legend and categories.
best for: compact modern Python style (bare `tools.g_region(...)`) for classification; accessed 2026-12-20.

### SDM1: Montane woodcreper — Random Forest model with GRASS
https://www.spatial-ecology.net/docs/build/html/GRASS/SDM1_MWood_GRASSmodel.html
teaches: species-distribution modelling chain — presence/absence import, group stacking from patterns, r.learn.ml with cv and probability output, export with compress options.
best for: a full scientific solving chain with honest parameter choices; accessed 2026-12-20.

## Visualization & cartography

### Cartography in GRASS GIS — Brendan Harmon
https://baharmon.github.io/cartography-in-grass
teaches: map composition with d.* commands, legends/north arrows/scale bars, Cartographic Composer (g.gui.psmap) and m.printws for print output.
best for: making publication-grade maps without leaving GRASS; accessed 2026-12-20.

### Ps.map scripts — GRASS-Wiki
https://grasswiki.osgeo.org/wiki/Ps.map_scripts
teaches: instruction-file driven PostScript cartography, multi-raster workarounds, EPS panels, fixed-scale centring.
best for: scripted print maps and understanding ps.map's one-raster-per-frame limit; accessed 2026-12-20.

### Making Thematic Maps
https://grass.osgeo.org/learn/tutorials/content/tutorials/thematic_maps/thematic_maps.html
teaches: multiple ways of building thematic maps with raster and vector data (GUI-centric).
best for: legend/classification styling choices for thematic products; accessed 2026-12-20.

### d.mon — GRASS 8 manual (display monitors)
https://grass.osgeo.org/grass-stable/manuals/d.mon.html
teaches: monitor lifecycle (wx/png/ps/html/cairo), `output=`, and the note that non-interactive scripts should use `GRASS_RENDER_IMMEDIATE` instead of monitors.
best for: exact display-driver/session semantics for batch rendering; accessed 2026-12-20.

## Performance & big data

### Large raster data processing — GRASS-Wiki
https://grasswiki.osgeo.org/wiki/Large_raster_data_processing
teaches: pre-selection with gdaltindex, VRT mosaics, r.external linking, precision types (CELL/FCELL/DCELL), r.tile, open-files limits, LFS.
best for: the canonical checklist when a dataset exceeds RAM or disk comfort; accessed 2026-12-20.

### GRASS GIS Performance — GRASS-Wiki
https://grasswiki.osgeo.org/wiki/GRASS_GIS_Performance
teaches: memory-profile classes of algorithms, benchmarks (9e9-cell r.watershed, 24 GB GeoTIFF imports, exa-cell r.stream.extract limits), parallelization status.
best for: sizing expectations and picking `memory=` values from real numbers; accessed 2026-12-20.

### Large Grass Raster Notes (OSGeo Discourse)
https://discourse.osgeo.org/t/grass-user-large-grass-raster-notes/143126
teaches: field report on multi-teracell rasters — where r.external mosaics *don't* help (r.resample I/O), SSD vs HDD measurements.
best for: reality-checking link-everything advice before big imports; accessed 2026-12-20.

### Significant r.in.gdal speed-up: 300 MiB default cache (OSGeo list archive)
https://discourse.osgeo.org/t/grass-dev-significant-r-in-gdal-speed-up-predefined-300-mib-as-default-cache-size/78975
teaches: why `memory=` dominates import time (77 h → 1.5 h on EU-DEM 25 m) and the GDAL_CACHEMAX connection.
best for: quantifying the import-cache effect with a documented benchmark; accessed 2026-12-20.

## Special data: LiDAR, point clouds, terrain-from-points

### LIDAR and Multi-beam Swath bathymetry data — GRASS-Wiki
https://grasswiki.osgeo.org/wiki/LIDAR
teaches: LAS import matrix (r.in.lidar/v.in.lidar/r.in.pdal vs r.in.xyz/v.in.ascii), the v.lidar.* filtering chain, interpolation options.
best for: choosing a point-cloud processing architecture and understanding build flags (libLAS/PDAL); accessed 2026-12-20.

### Processing lidar and UAV point clouds in GRASS GIS (FOSS4G Boston 2017 workshop)
https://grasswiki.osgeo.org/wiki/Processing_lidar_and_UAV_point_clouds_in_GRASS_GIS_(workshop_at_FOSS4G_Boston_2017)
teaches: module alternatives matrix, binning statistics (n as density), decimation choices, DSM/DTM/CHM derivation.
best for: the binning-vs-interpolation decision with UAV-scale data; accessed 2026-12-20.

### r.in.pdal — GRASS manual (PDAL-based LiDAR import)
https://grass.osgeo.org/grass-stable/manuals/r.in.pdal.html
teaches: binning statistics list with use-cases per method, class/return/z filters, memory behaviour per statistic, extent/resolution management (`-e`, `-g`, `resolution=`).
best for: exact filter/stat semantics and the south/east bound quirk; accessed 2026-12-20.

### Unit 18 — Lidar, DTM interpolation (GRASS GIS Workshop Jena)
https://training.gismentors.cz/grass-gis-workshop-jena/units/18.html
teaches: LAS/LAZ import and DTM interpolation workflow with r.in.lidar/v.in.lidar and the PDAL successors.
best for: a short, current, exercise-based lidar ingestion recipe; accessed 2026-12-20.

### Geohazard Change Detection for Emergency Management with GRASS (FOSS4G NA 2026)
https://grass.osgeo.org/learn/tutorials/content/tutorials/external/geohazards_workshop.html
teaches: uncertainty-aware LiDAR change detection for a burned watershed (terrain, hydrology coupling).
best for: modern, research-grade differencing workflows and uncertainty treatment; accessed 2026-12-20.
