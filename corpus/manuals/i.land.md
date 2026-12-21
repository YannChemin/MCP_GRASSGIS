<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.land*** - Simulates a land scene with civilian and military vehicles and generates VHR RGB, Sentinel-1 and Hyp4U-1 views with detection products.

## KEYWORDS

[imagery](imagery.html), [simulation](topic_simulation.html), [vehicle](keywords.html#vehicle), [hyperspectral](keywords.html#hyperspectral), [SAR](keywords.html#SAR), [detection](keywords.html#detection)

## SYNOPSIS

<div id="name">

**i.land**  

</div>

**i.land --help**  

<div id="synopsis">

**i.land** \[-**gmbl**\] **directory**=*name* \[**output**=*string*\] \[**scene**=*string*\] \[**scene_config**=*name*\] \[**civilian**=*name*\] \[**military**=*name*\] \[**n_civilian**=*integer*\] \[**n_military**=*integer*\] \[**basemap**=*name*\] \[**basemap_server**=*string*\] \[**basemap_zoom**=*string*\] \[**cache**=*name*\] \[**landcover**=*name*\] \[**landcover_collection**=*string*\] \[**landcover_start**=*string*\] \[**landcover_end**=*string*\] \[**shapes**=*string*\] \[**paints**=*string*\] \[**dbdata**=*string*\] \[**n**=*float*\] \[**s**=*float*\] \[**e**=*float*\] \[**w**=*float*\] \[**epsg**=*integer*\] \[**res_vhr**=*float*\] \[**res_hyp**=*float*\] \[**res_s1**=*float*\] \[**s1_source**=*string*\] \[**s1_input**=*name*\] \[**s1_start**=*string*\] \[**s1_end**=*string*\] \[**s1_collection**=*string*\] \[**s1_band**=*string*\] \[**seed**=*integer*\] \[**emit_input**=*name*\] \[**emit_raster**=*name*\] \[**emit_start**=*string*\] \[**emit_end**=*string*\] \[**emit_clouds**=*integer*\] \[**emit_n_endmembers**=*integer*\] \[**emit_background**=*string*\] \[**hyp_output_3d**=*string*\] \[**lulc_source**=*string*\] \[**cosia_period**=*string*\] \[**lulc**=*name*\] \[**lulc_res**=*float*\] \[**soil_source**=*string*\] \[**sensors**=*string*\[,*string*,...\]\] \[**texture_strength**=*float*\] \[**ir_texture**=*float*\] \[**ir_texture_scale**=*float*\] \[**ir_texture_records**=*integer*\] \[**gsd**=*float*\] \[**speclib**=*string*\] \[**lulc_spectra**=*string*\] \[**sensor_db**=*string*\] \[**class_spectra**=*string*\] \[**emit_calib_buffer**=*float*\] \[**emit_calib_res**=*float*\] \[**emit_prior**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-g**  
Do not import results into the current GRASS mapset (write files only)

**-m**  
Do not render PNG map figures

**-b**  
Do not fetch i.basemap; use simulated/synthetic VHR base

**-l**  
Do not fetch r.in.landcover; use uniform/default elements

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

**directory**=*name* **\[required\]**  
Directory for GeoTIFF, GeoJSON, CSV and map outputs

**output**=*string*  
Basename prefix for maps/vectors imported into the current GRASS mapset

Default: *iland*

**scene**=*string*  
Scene mode: auto (basemap+landcover, user/random vehicles), bundled Mleiha demo, or JSON config

Options: *auto, mleiha_demo, config*

Default: *auto*

**scene_config**=*name*  
JSON scene definition (used when scene=config): extent, epsg, vehicles, trees

**civilian**=*name*  
Name of input vector map

Vector point map of civilian vehicle positions (i.land conventions: optional columns shape,paint,heading/hd,vid,label,under_tree)

**military**=*name*  
Name of input vector map

Vector point map of military vehicle positions (i.land conventions: optional columns shape,paint,heading/hd,vid,label,under_tree)

**n_civilian**=*integer*  
Number of civilian vehicles when no civilian point map is given (default: random)

**n_military**=*integer*  
Number of military vehicles when no military point map is given (default: random)

**basemap**=*name*  
Existing RGB basemap raster to use as VHR basis (composite or \<name\>.red/green/blue). If not set, fetched via i.basemap in auto mode

**basemap_server**=*string*  
i.basemap server for the RGB basis and the visible texture of the sensor cubes (e.g. Google_Satellite, Bing_Aerial, ESRI_WorldImagery)

Default: *Google_Satellite*

**basemap_zoom**=*string*  
i.basemap tile zoom level (0-20), or auto to match the requested resolution

Each level down fetches four times fewer tiles (Google at 43 N: 18 = 0.43 m, 17 = 0.87 m, 16 = 1.7 m); servers stopping below this zoom use auto

Default: *17*

**cache**=*name*  
Directory where downloaded basemap and IGN tiles are kept for later runs (default: \<directory\>/cache)

**landcover**=*name*  
Existing land cover raster defining elements available for scene composition. If not set, fetched via r.in.landcover in auto mode

**landcover_collection**=*string*  
r.in.landcover collection when landcover is not provided

Default: *esa-worldcover*

**landcover_start**=*string*  
Start year/date for r.in.landcover

Default: *2021*

**landcover_end**=*string*  
End year/date for r.in.landcover

Default: *2021*

**shapes**=*string*  
Vehicle shapes database JSON (default: bundled vehicle_shapes.json)

**paints**=*string*  
Vehicle paints/materials database JSON (default: bundled vehicle_paints.json)

**dbdata**=*string*  
Root directory containing spectral libraries (e.g. usgs_splib07). Defaults to \$HOME/DBDATA

**n**=*float*  
Northern extent in map units (default: demo value or current region north)

**s**=*float*  
Southern extent in map units

**e**=*float*  
Eastern extent in map units

**w**=*float*  
Western extent in map units

**epsg**=*integer*  
EPSG code for the scene/output CRS (default: demo 32640 or current location CRS)

**res_vhr**=*float*  
VHR RGB ground sampling distance in map units

Default: *0.5*

**res_hyp**=*float*  
Hyp4U-1 VNIR ground sampling distance in map units

Default: *4.0*

**res_s1**=*float*  
Sentinel-1 pixel spacing in map units

Default: *10.0*

**s1_source**=*string*  
Sentinel-1 basis: simulated, real via r.in.sentinel, or auto (try real, fallback simulated)

Options: *simulated, sentinel1, auto*

Default: *simulated*

**s1_input**=*name*  
Existing Sentinel-1 backscatter raster (dB) to use as radar basis

**s1_start**=*string*  
Start date (YYYY-MM-DD) for Sentinel-1 search (default: 90 days before s1_end)

**s1_end**=*string*  
End date (YYYY-MM-DD) for Sentinel-1 search (default: today)

**s1_collection**=*string*  
STAC collection for Sentinel-1 download via r.in.sentinel

Default: *sentinel-1-rtc*

**s1_band**=*string*  
Sentinel-1 polarization band (e.g. vv, vh)

Default: *vv*

**seed**=*integer*  
Random seed for reproducible texture/speckle/noise and random placement

Default: *42*

**emit_input**=*name*  
Local EMIT L2A RFL .nc file to import (i.hyper.import) as spectral endmember source

**emit_raster**=*name*  
Existing EMIT reflectance 3D raster (i.hyper.import product=emit) to use as spectral endmember source

**emit_start**=*string*  
Start date (YYYY-MM-DD) for r.in.emit download search (latest cloud-free in range)

**emit_end**=*string*  
End date (YYYY-MM-DD) for r.in.emit download search (default: today)

**emit_clouds**=*integer*  
Maximum cloud cover percentage for r.in.emit search

Default: *20*

**emit_n_endmembers**=*integer*  
Number of endmembers to extract from EMIT (i.hyper.endmembers)

Default: *8*

**emit_background**=*string*  
Build the legacy Hyp4U-1 cube from EMIT pixels matched to the basemap colours

auto: only when sensors does not include hyp4u1 (then the hyp4u1 sensor cube replaces it); on: always, with its files and 3D raster suffixed \_legacy when hyp4u1 is also simulated

Options: *auto, on, off*

Default: *auto*

**hyp_output_3d**=*string*  
Name for the legacy Hyp4U-1 3D raster (default: \<output\>\_hyp4u1, or \<output\>\_hyp4u1_legacy when sensors includes hyp4u1)

**lulc_source**=*string*  
Source of the land-cover elements in auto mode

ign_cosia downloads the IGN CoSIA 1 m land cover (France) from the Geoplateforme and also feeds the sensor cubes

Options: *r.in.landcover, ign_cosia*

Default: *r.in.landcover*

**cosia_period**=*string*  
CoSIA period; latest fills each tile from the most recent period with coverage

Options: *latest, 2024-2026, 2021-2023, 2017-2020*

Default: *latest*

**lulc**=*name*  
Existing CoSIA-coded land-cover raster (codes 1-17, e.g. a previous \<output\>\_cosia) used instead of downloading CoSIA

**lulc_res**=*float*  
Resolution of the land-cover and soil grids in map units

Default: *1.0*

**soil_source**=*string*  
Soil map used to pick local soil spectra

inrae: harmonised INRAE/Gis Sol dominant soils (Geoplateforme WMS GetFeatureInfo); inrae_wfs: legacy WFS layer; none: nearest LUCAS samples only

Options: *inrae, inrae_wfs, none*

Default: *inrae*

**sensors**=*string\[,*string*,...\]*  
Imaging spectrometers to simulate from the land cover and the spectral libraries

One i.hyper.import-compatible 3D raster per sensor (\<output\>\_\<sensor\>), plus an ENVI cube in directory

Options: *hyp4u1, aviris_classic, aviris_ng, aviris_3, prisma, enmap, tanager1, emit, desis, hisui, zy1_ahsi, chime, wyvern_dragonette1, wyvern_dragonette2, wyvern_dragonette3, wyvern_dragonette4, pixxel_td1, pixxel_shakuntala, pixxel_firefly, pixxel_honeybee, iperlite, osk_ghost, sharjahsat2, kuva_hyperfield1, orbita_ohs, hj2_hsi, hysis, gf5_ahsi, iride_platino4, prisma2gen, sbg_vswir, hyperscout2*

**texture_strength**=*float*  
Strength of the basemap texture added to the visible bands of the sensor cubes

1 applies the basemap RGB contrast inside each land-cover class, 0 disables it (no basemap is then needed)

Default: *1.0*

**ir_texture**=*float*  
Strength of the synthetic near and short-wave infrared texture of the sensor cubes

Within-class brightness and recipe-mixing variation beyond 700 nm (0 disables it, at most 3)

Default: *1.0*

**ir_texture_scale**=*float*  
Correlation length of the infrared texture (m)

Standard deviation of the Gaussian smoothing of the random fields that drive the infrared texture

Default: *3.0*

**ir_texture_records**=*integer*  
Record modes per recipe component in the infrared texture

Principal modes of the spread of the library records (or soil samples) behind each component, each with its own random field (0: none)

Default: *8*

**gsd**=*float*  
Override the finest detector GSD of the sensors (coarser detectors keep their ratio), e.g. for airborne flight heights

**speclib**=*string*  
Spectral library store of the i.hyper.lib\_\* modules (default: \$HOME/grassdata/hyperspeclib)

**lulc_spectra**=*string*  
Land-cover class to spectral library mapping JSON (default: bundled lulc_spectra.json)

**sensor_db**=*string*  
Imaging spectrometer catalogue JSON (default: bundled sensors.json)

**class_spectra**=*string*  
Land-cover class spectra of the sensor cubes

library: lulc_spectra.json recipes; emit: recipes calibrated on the EMIT L2A scene of emit_input; auto: emit when emit_input is an EMIT NetCDF

Options: *auto, library, emit*

Default: *auto*

**emit_calib_buffer**=*float*  
Margin around the region over which EMIT pixels calibrate the class spectra (map units; 0 = region only, from the scene land cover)

Default: *600*

**emit_calib_res**=*float*  
Resolution of the land cover downloaded over the calibration margin (map units)

Default: *2.0*

**emit_prior**=*float*  
Weight of the library recipes in the EMIT calibration

0 fits the EMIT pixels only; larger values keep rarely seen classes closer to the library

Default: *0.1*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#vehicle-input-conventions" class="toc">VEHICLE INPUT CONVENTIONS</a>
- <a href="#vehicle-database" class="toc">VEHICLE DATABASE</a>
- <a href="#ign-land-cover-and-soils" class="toc">IGN LAND COVER AND SOILS</a>
- <a href="#simulated-imaging-spectrometer-cubes" class="toc">SIMULATED IMAGING SPECTROMETER CUBES</a>
- <a href="#class-spectra-calibrated-on-emit" class="toc">CLASS SPECTRA CALIBRATED ON EMIT</a>
- <a href="#hyp4u-1:-sensor-cube-and-legacy-cube" class="toc">HYP4U-1: SENSOR CUBE AND LEGACY CUBE</a>
- <a href="#download-speed" class="toc">DOWNLOAD SPEED</a>
- <a href="#scene-modes" class="toc">SCENE MODES</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.land* simulates a small georeferenced land scene containing civilian and military vehicles and generates three complementary sensor views together with vehicle detection products. The module follows the design spirit of *i.ocean* (reusable object database and simulated areas placed into a world/GRASS GIS project) and packages the generation method developed for the Mleiha (UAE) vehicle-detection study.

For a selected region (*scene=auto*, default), *i.land* can use *[i.basemap](i.basemap.html)* (default: `Google_Satellite`) as the VHR RGB basis and *[r.in.landcover](r.in.landcover.html)* to define the land elements available to scene composition (background materials, suitable placement areas, and tree/canopy elements). Existing basemap or landcover rasters may be supplied instead of being fetched.

Vehicles are instantiated from a JSON shape/part database and material/paint definitions. They may be provided by the user as point vector maps (one for civilians and/or one for military, following the *i.land* conventions below) or, for any class not provided, their number and placement are chosen randomly within suitable landcover elements (optionally controlled by **n_civilian** / **n_military**).

The module produces:

1.  **VHR RGB** (sub-metre, basemap or simulated base) as a GeoTIFF/PNG and vehicle footprint vectors.
2.  **Sentinel-1 SAR backscatter** (simulated, landcover/scene-informed) and probable vehicle-detection points.
3.  **Simulated Hyp4U-1 hyperspectral cube** (130 bands, 400–1700 nm, 4 m VNIR; bands at or above 1000 nm are synthesised at 8 m effective resolution and repeated on the 4 m grid) with per-pixel vehicle paint detections derived by spectral similarity.

Paint and background spectra are resampled from local laboratory spectra under **dbdata** (default: `$HOME/DBDATA`, e.g. USGS splib07 ASD) with robust fallbacks when a source file is unavailable. Tree crowns can occlude vehicles (partially or fully), affecting VHR appearance, SAR backscatter, and hyperspectral mixing.

## <span id="vehicle-input-conventions">VEHICLE INPUT CONVENTIONS</span>

User vehicles are supplied as point vector maps via **civilian** and/or **military**. Point geometry gives the vehicle position. Optional attribute columns (layer 1):

| column            | meaning                                                                                                                     | default           |
|-------------------|-----------------------------------------------------------------------------------------------------------------------------|-------------------|
| `shape`           | any id in `vehicle_shapes.json` (e.g. `sedan`/`pickup`/`vw_beetle` civilian, `mil_jeep`/`mil_truck`/`m1a1_abrams` military) | random from class |
| `paint`           | paint id from `vehicle_paints.json` (e.g. `white_civil`, `olive_mil`)                                                       | random from class |
| `heading` or `hd` | heading in degrees                                                                                                          | random            |
| `vid`             | vehicle identifier                                                                                                          | auto              |
| `label`           | descriptive label                                                                                                           | auto              |
| `under_tree`      | 0/1, placed under canopy                                                                                                    | 0                 |

If a class has no user-provided map, **n_civilian** / **n_military** vehicles are placed randomly in suitable landcover elements; if those counts are not given, the number is chosen randomly.

## <span id="vehicle-database">VEHICLE DATABASE</span>

Shapes are defined in *vehicle_shapes.json* (local metres, origin at vehicle centre, +y forward, +x starboard) with an outer rectangular footprint and labelled paint/glass parts. The bundled database includes the original generic archetypes plus museum-documented civilian and military vehicles. Entries added from museum collections carry **label**, **source**, **source_url** and, where needed, **dimensions_note**; dimensions are the museum's published exterior values. For tanks the footprint uses the hull/body footprint, not the gun-forward length.

Random selection (and validation of user `shape` values) uses the **class** field of the loaded shapes database, so a new vehicle becomes available to *civilian* / *military* placement by adding one entry with `class: civilian` or `class: military`. See the module README for the full shape list and museum sources.

## <span id="ign-land-cover-and-soils">IGN LAND COVER AND SOILS</span>

With **lulc_source**=*ign_cosia*, or whenever **sensors** is set, *i.land* downloads the IGN *CoSIA* land cover (Couverture du Sol par IA, 17 classes, produced at 0.2 m from the national orthophotography) from the Géoplateforme WMS (`data.geopf.fr/wms-r`) at **lulc_res** (default 1 m) over the computational region. The rendered tiles are decoded back to class codes from the official legend colours and warped to the project CRS. CoSIA is published by department and period; **cosia_period**=*latest* takes each tile from the most recent period (2024-2026, then 2021-2023, then 2017-2020) that covers it. Tiles are cached under **cache** (default `directory/cache`). CoSIA covers metropolitan France only; outside its coverage the module stops, and a CoSIA-coded raster can be given with **lulc**. With **lulc_source**=*ign_cosia* the CoSIA classes also replace *r.in.landcover* as the element map used to place vehicles.

The soil under each pixel comes from the INRAE / Gis Sol dominant soil map (Référentiel Régional Pédologique, 1:250 000), **soil_source**=*inrae* (harmonised map, read with WMS GetFeatureInfo) or *inrae_wfs* (legacy WFS layer, announced for withdrawal in December 2026). Each soil unit gives its dominant soil name in the French *Référentiel Pédologique* (CALCOSOL, BRUNISOL, LUVISOL, ...).

## <span id="simulated-imaging-spectrometer-cubes">SIMULATED IMAGING SPECTROMETER CUBES</span>

**sensors** lists the imaging spectrometers to simulate. For each one *i.land* builds a surface reflectance cube from the 1 m land cover:

1.  Every CoSIA class is a linear mixture of spectra drawn from the shared spectral library store of the *i.hyper.lib\_\** modules (**speclib**, default `$HOME/grassdata/hyperspeclib`): the median of the store records that a selector matches, plus soil and shade terms. The bundled *lulc_spectra.json* holds these recipes (roof materials, asphalt, conifer needles, broadleaf leaves, wheat and maize canopies, greenhouse film, ...); edit it, or pass another with **lulc_spectra**, to match the season and the region, or calibrate it on an EMIT scene (see below).
2.  The soil term is local: for each soil unit, the nearest LUCAS 2009 topsoil VisNIR samples (OSSL part of the store) whose measured properties fit the dominant soil (for example CaCO3 of 5 % or more for a CALCOSOL, pH below 5 and sand of 50 % or more for a PODZOSOL) are averaged, within growing radii up to 400 km. When too few samples fit, the nearest samples of any soil are used and a warning is printed. LUCAS spectra are measured on dried, sieved samples and are brighter than a field surface.
3.  Vehicles of the scene that are not under a crown are burnt into the 1 m grid with their paint spectrum.
4.  The visible range gets the texture of a true-colour basemap at 1 m (*i.basemap*, **basemap_server**: `Google_Satellite`, `Bing_Aerial`, `ESRI_WorldImagery`, ..., or the **basemap** raster). The scene basemap is reused, averaged to 1 m, when there is one; otherwise *i.basemap* is fetched at **lulc_res** (Google zoom 17 at mid latitudes). Each 1 m pixel gets one factor per channel: its linear (sRGB-decoded) blue, green and red over the mean of all pixels of the same class and soil unit, clipped to 0.33-3 and re-centred so that every class keeps its library mean. The factors multiply the spectrum before band convolution, interpolated between 470, 550 and 650 nm, and fade out between 680 and 750 nm, where the infrared texture (next step) takes over. **texture_strength** scales the deviations (0 disables the texture, and no basemap is then needed); simulated vehicles keep their paint spectrum. Basemaps are tone-mapped mosaics with shadows and a registration offset of a metre or more against CoSIA, so the texture carries realistic spatial structure rather than calibrated radiometry.
5.  The near and short-wave infrared get a synthetic texture, since the basemap says nothing beyond the red. It is built from the class recipes, with two kinds of modes:
6.  a brightness mode multiplies the spectrum by 1 + 0.1 z0 (moisture, roughness, illumination);
7.  for a recipe of several components, each component weight w_j becomes w_j (1 + 0.3 z_j) and the weights are renormalised, which gives more or less leaf, soil, shade or dry grass in the pixel. To first order this adds 0.3 w_j z_j (E_j - S), with E_j the component spectrum and S the class spectrum, so the class mean and the sum of the weights are kept;
8.  record modes: each component varies like the individual library records (or LUCAS soil samples) behind its median. The principal modes of their spread (**ir_texture_records**, 8 by default, at most 16) each get their own field, so that a Gaussian draw has the covariance of the records. Lab records differ more than 1 m pixels, which average many leaves or grains, so the modes of a component are scaled down to an RMS spread of at most 25 % of its median. This mode is what gives the background many independent spectral directions: brightness and mixing alone add a few directions per class, which detectors such as ACE and the matched filter whiten away.

The z are independent Gaussian random fields of unit variance (white noise smoothed over **ir_texture_scale**, 3 m by default, clipped at +-3, reproducible with **seed**). **ir_texture** scales all the modes (0 disables the texture). Each field takes 4 bytes per 1 m pixel, and only the fields that a class uses are drawn. With a visible texture the infrared texture fades in between 680 and 750 nm, as the basemap texture fades out; without one it covers the whole range. Vehicles are left untouched. The amplitudes are assumptions, not measurements, and the infrared variation is not correlated with the visible texture, which comes from the basemap. Without this texture every pixel of a class and soil unit has the same infrared spectrum, which makes blind target detection far too easy. 6. The 1 m endmember fractions are aggregated to the GSD of each detector, mixed linearly, and convolved with a Gaussian response of the band FWHM. A detector coarser than the finest one is computed at its own GSD and repeated on the finest grid.

The band centres, FWHM and GSD come from the bundled *sensors.json* (**sensor_db**). It holds HYP4U-1, AVIRIS-Classic, AVIRIS-NG, AVIRIS-3, PRISMA, EnMAP, Tanager-1, EMIT, DESIS, HISUI, ZY-1 02D AHSI, CHIME (planned), Wyvern Dragonette-1 to -4, Pixxel Tech Demo 1, Shakuntala, Firefly and Honeybee (planned), IPERLITE, Orbital Sidekick GHOSt, SharjahSat-2 (Simera Sense HyperScape100), Kuva Space Hyperfield-1, Zhuhai-1 OHS, HJ-2 HSI, HySIS, Gaofen-5 AHSI, IRIDE PLATiNO-4 (planned), PRISMA Second Generation (planned), SBG VSWIR (planned) and HyperScout-2, each with its sources. Entries marked `approximate` generate their band centres and FWHM from the published range, band count and bandwidth because the operator publishes no per-band table. **gsd** sets the finest detector GSD, for example for an airborne sensor flown at another height.

Sensors not added, for the reason given; they stay on this TODO list until their author removes them or public information defines them:

- **Esper Over the Rainbow 1 and 2** (Esper Satellites): about 400-1000 nm with more than 100 bands; eoPortal gives two GSDs (10 m and 4.75 m) without saying which satellite has which. The four-satellite Four Leaf Clover mission is due in 2026. Needs a datasheet.
- **Sejong-3** (Hancom InSpace, South Korea): 442 bands, no GSD published.
- **HYPSO-1 and HYPSO-2** (NTNU): the project pages give only "close to 150 m" resolution.
- **HyperSat** (QinetiQ) and **HySpecIQ**: nothing launched yet.
- **GISAT-1A / EOS-05** (ISRO): geostationary, with a resolution of hundreds of metres, too coarse for vehicles.

Each cube is written to **directory** as an ENVI BSQ file (`<output>_<sensor>.bsq/.hdr`, NULL as -9999) and, unless **-g** is given, imported with *i.hyper.import* **product**=*envi* as the 3D raster `<output>_<sensor>`, with the same `hyper.json` band metadata (wavelength, FWHM, validity) as a real import. The 1 m class and soil grids are imported as `<output>_cosia` and `<output>_soil`. The class shares, recipes with the store records used, soil units and the LUCAS samples behind every soil spectrum are listed under `sensor_cubes` in `scene_report.json`.

The cubes contain no atmosphere, noise, adjacency effect or BRDF: they are surface reflectance as the sensor would sample it.

Every sensor cube also gets the vehicle paint detector (cosine similarity of 0.985 or more to a paint of *vehicle_paints.json*, within 18 m of a scene vehicle), written as `<sensor>_paint_detections.geojson`, a true-colour quicklook `<sensor>_rgb.tif` and, unless **-m** is given, the map `map_<sensor>_paint.png`. `scene_report.json` gives, per cube, the number of detections and of finest-GSD pixels touched by each vehicle. A vehicle narrower than the GSD is only part of a pixel, and on a detector with a coarser GSD (the HYP4U-1 SWIR at 8 m) a smaller part again, so a paint detection is harder than in the legacy cube below, as it is for the real instrument.

## <span id="class-spectra-calibrated-on-emit">CLASS SPECTRA CALIBRATED ON EMIT</span>

With **class_spectra**=*emit*, or *auto* (the default) when **emit_input** is an EMIT L2A reflectance NetCDF, the class spectra are calibrated on that real scene before the cubes are synthesised:

1.  The EMIT pixels whose centre falls within **emit_calib_buffer** (600 m by default) of the region are read with their geolocation. Pixels with no data or a blue reflectance (450 nm) above 0.25 (cloud) are dropped.
2.  Each EMIT pixel footprint is an isotropic Gaussian whose FWHM is the local spacing of the pixel centres (about 60 m). The CoSIA classes inside it give its class fractions; CoSIA is downloaded over the margin at **emit_calib_res** (2 m by default), or the scene land cover is used when **emit_calib_buffer**=0 or **lulc** is given. Pixels with less than 90 % of their footprint on known land cover are left out.
3.  The class spectra that best reproduce the EMIT pixels as linear mixtures are solved band by band on the EMIT good bands, regularised towards the library recipe convolved to the EMIT bands (with the most common soil of the scene): **emit_prior** weights the recipe (0.1 by default; 0 fits the EMIT pixels only). Pixels with an outlying residual after a first fit (cloud edges, shadows, a field that changed since CoSIA) are dropped before the second.
4.  The fitted over the library spectrum gives a correction factor per class, bounded to 0.33-3, smoothed over five EMIT bands, interpolated across the bands EMIT leaves out (water vapour) and held flat beyond its range. The factor multiplies the library spectrum of the class, soil and shade terms included, so the library keeps its fine absorption features and the cube takes the level and shape of the real scene.

`class_calibration` in `scene_report.json` gives the pixels used and dropped, the RMSE of the EMIT pixels before and after calibration, and the correction factor of each class at 550, 860, 1650 and 2200 nm. The calibration takes the land cover and the season of the EMIT date: a CoSIA class such as *culture* holds every crop, so its calibrated spectrum is the mean crop state of that date. Classes seen in few EMIT pixels stay close to the library.

## <span id="hyp4u-1:-sensor-cube-and-legacy-cube">HYP4U-1: SENSOR CUBE AND LEGACY CUBE</span>

With **sensors** including *hyp4u1*, the HYP4U-1 sensor cube supplies the Hyp4U-1 products of the scene (`hyp4u1_paint_detections.geojson`, `hyp4u1_rgb.tif`, `map_hyp4u1_paint.png`, the `n_pix_hyp` column of `vehicles.csv`), and the legacy cube is not built. **emit_background**=*on* builds the legacy cube as well, with its files suffixed `_legacy` and its 3D raster named `<output>_hyp4u1_legacy` (or **hyp_output_3d**).

The legacy cube, the only Hyp4U-1 product when *hyp4u1* is not in **sensors**, takes for every cell the EMIT pixel spectrum whose colour best matches the basemap, computes all bands at **res_hyp**, and fills whole cells with the paint spectrum of a vehicle: a vehicle is therefore larger and purer than the instrument would record, and the SWIR finer than its 8 m.

## <span id="download-speed">DOWNLOAD SPEED</span>

Web basemap tiles are fetched by *i.basemap* at **basemap_zoom**, 17 by default: 0.87 m pixels for Google at 43 N, resampled to the 0.5 m VHR view and averaged to the 1 m texture grid. Each zoom level fetches four times the tiles of the level below: over 2 km x 2 km, Google took 46 s at zoom 16, 135 s at zoom 17 and 467 s at zoom 18. Set **basemap_zoom**=*18* for full detail in the VHR view and the SAM3 vehicle detection (a car is about 2 x 5 pixels at zoom 17), or *auto* to follow **res_vhr**. Servers whose highest zoom is below the requested one (USGS_Topo, Landsat, ...) use *auto*. Basemap and IGN tiles are kept in **cache** (default `directory/cache`), so a run over the same area reuses them; point several output directories at one **cache** to share it.

## <span id="scene-modes">SCENE MODES</span>

- **auto** (default): derive VHR basis from *i.basemap* (unless **basemap** is given or **-b**), derive elements from *r.in.landcover* (unless **landcover** is given or **-l**), and place vehicles from user point maps and/or randomly. Extent defaults to the current computational region unless overridden.
- **mleiha_demo**: reproduces the bundled Mleiha (UAE) study scene (600×600 m, EPSG:32640) with six vehicles and four tree crowns on the study's synthetic base, including one civilian and one military vehicle parked under a high crown (preserves the original generation method).
- **config**: load extent/CRS/vehicles/trees from a JSON file (**scene_config**).

## <span id="notes">NOTES</span>

- Run inside a GRASS GIS session. External products (GeoTIFF/GeoJSON/CSV/PNG maps and `scene_report.json`) are written to **directory**. Unless **-g** is given, rasters and vectors are imported into the current mapset with names prefixed by **output**.
- Fetching *i.basemap* / *r.in.landcover* requires network access and their respective dependencies (e.g. GDAL tile access, `cubo`/STAC for landcover). On failure the module warns and falls back to a simulated base / default elements.
- Spectral sources are resolved locally from **dbdata**; no spectral data are redistributed.

## <span id="examples">EXAMPLES</span>

Auto scene over the current region (Google Satellite basis, ESA WorldCover elements, random vehicles):

<div class="code">

    g.region n=... s=... e=... w=... res=0.5 -p
    i.land directory=/tmp/iland_auto output=auto

</div>

User-provided vehicle positions (i.land conventions) with explicit counts for the missing class:

<div class="code">

    i.land directory=/tmp/iland scene=auto civilian=civ_pts n_military=3 \
           basemap_server=Google_Satellite landcover_collection=esa-worldcover

</div>

Reproduce the Mleiha study demo:

<div class="code">

    i.land directory=/tmp/iland_mleiha scene=mleiha_demo output=demo

</div>

Write files only (no GRASS import):

<div class="code">

    i.land -g directory=/tmp/iland_scene scene=auto

</div>

IGN CoSIA land cover and INRAE soils over a French site, with vehicles placed in CoSIA elements, and the same scene as seen by HYP4U-1, PRISMA, EnMAP and a Wyvern Dragonette-1:

<div class="code">

    g.region n=4820731 s=4820331 e=721295 w=720895 res=1 -p
    i.land directory=/tmp/iland_fr output=fr lulc_source=ign_cosia \
           sensors=hyp4u1,prisma,enmap,wyvern_dragonette1 emit_background=off \
           basemap_server=Bing_Aerial
    r3.info fr_prisma
    r3.what input=fr_prisma coordinates=721095,4820531

</div>

AVIRIS-NG flown low (2 m GSD) over a CoSIA map imported by an earlier run, soil spectra from the legacy WFS soil layer:

<div class="code">

    i.land directory=/tmp/iland_avng output=avng lulc=fr_cosia \
           sensors=aviris_ng gsd=2 soil_source=inrae_wfs emit_background=off

</div>

HYP4U-1 and SharjahSat-2 over Plumergat with the class spectra calibrated on the EMIT scene of 14 June 2023 (the HYP4U-1 cube replaces the legacy one):

<div class="code">

    g.region n=6754800 s=6754200 e=255900 w=255300 res=1 -p
    i.land directory=/tmp/iland_plumergat output=plumergat \
           emit_input=EMIT_L2A_RFL_002_20230614T132548.nc \
           sensors=hyp4u1,sharjahsat2 class_spectra=emit

</div>

## <span id="see-also">SEE ALSO</span>

*[i.basemap](i.basemap.html)*, *[i.hyper.import](i.hyper.import.html)*, *[i.hyper.lib_ecosis](i.hyper.lib_ecosis.html)*, *[i.hyper.lib_ossl](i.hyper.lib_ossl.html)*, *[i.hyper.lib_usgs](i.hyper.lib_usgs.html)*, *[i.hyper.speclookup](i.hyper.speclookup.html)*, *[i.ocean](i.ocean.html)*, *[r.in.gdal](https://grass.osgeo.org/grass-stable/manuals/r.in.gdal.html)*, *[r.in.landcover](r.in.landcover.html)*, *[r3.what](https://grass.osgeo.org/grass-stable/manuals/r3.what.html)*, *[v.import](https://grass.osgeo.org/grass-stable/manuals/v.import.html)*

IGN CoSIA: <https://cartes.gouv.fr/rechercher-une-donnee/dataset/IGNF_COSIA>; INRAE dominant soils: <https://cartes.gouv.fr/rechercher-une-donnee/dataset/INRAE_CARTE-DES-SOLS>.

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.land source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/i.land) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/i.land))

Accessed: Wednesday Dec 02 18:26:53 2026

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
