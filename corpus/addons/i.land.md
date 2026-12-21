# i.land

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/i.land_backup_20261201`
> **Language**: python. Entry point: `pre_ir_texture/i.land.py`.
> **Status**: local source; not necessarily published online.

Simulates a land scene with civilian and military vehicles and generates VHR RGB, Sentinel-1 and Hyp4U-1 views with detection products.

## Interface (from parser directives / C definitions)

Flags:

- `-g` Do not import results into the current GRASS mapset (write files only)
- `-m` Do not render PNG map figures
- `-b` Do not fetch i.basemap; use simulated/synthetic VHR base
- `-l` Do not fetch r.in.landcover; use uniform/default elements

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| directory |  | yes |  |  | Directory for GeoTIFF, GeoJSON, CSV and map outputs |
| output | string | no |  | iland | Basename prefix for maps/vectors imported into the current GRASS mapset |
| scene | string |  |  | auto | Scene mode: auto (basemap+landcover, user/random vehicles), bundled Mleiha demo, or JSON config |
| scene_config |  | no |  |  | JSON scene definition (used when scene=config): extent, epsg, vehicles, trees |
| civilian |  | no |  |  | Vector point map of civilian vehicle positions (i.land conventions: optional columns shape,paint,heading/hd,vid,label,under_tree) |
| military |  | no |  |  | Vector point map of military vehicle positions (i.land conventions: optional columns shape,paint,heading/hd,vid,label,under_tree) |
| n_civilian | integer | no |  |  | Number of civilian vehicles when no civilian point map is given (default: random) |
| n_military | integer | no |  |  | Number of military vehicles when no military point map is given (default: random) |
| basemap |  | no |  |  | Existing RGB basemap raster to use as VHR basis (composite or <name>.red/green/blue). If not set, fetched via i.basemap in auto mode |
| basemap_server | string | no |  | Google_Satellite | i.basemap server for the RGB basis and the visible texture of the sensor cubes (e.g. Google_Satellite, Bing_Aerial, ESRI_WorldImagery) |
| basemap_zoom | string | no |  | 17 | Each level down fetches four times fewer tiles (Google at 43 N: 18 = 0.43 m, 17 = 0.87 m, 16 = 1.7 m); servers stopping below this zoom use auto |
| cache |  | no |  |  | Directory where downloaded basemap and IGN tiles are kept for later runs (default: <directory>/cache) |
| landcover |  | no |  |  | Existing land cover raster defining elements available for scene composition. If not set, fetched via r.in.landcover in auto mode |
| landcover_collection | string | no |  | esa-worldcover | r.in.landcover collection when landcover is not provided |
| landcover_start | string | no |  | 2021 | Start year/date for r.in.landcover |
| landcover_end | string | no |  | 2021 | End year/date for r.in.landcover |
| shapes | string | no |  |  | Vehicle shapes database JSON (default: bundled vehicle_shapes.json) |
| paints | string | no |  |  | Vehicle paints/materials database JSON (default: bundled vehicle_paints.json) |
| dbdata | string | no |  |  | Root directory containing spectral libraries (e.g. usgs_splib07). Defaults to $HOME/DBDATA |
| n | double | no |  |  | Northern extent in map units (default: demo value or current region north) |
| s | double | no |  |  | Southern extent in map units |
| e | double | no |  |  | Eastern extent in map units |
| w | double | no |  |  | Western extent in map units |
| epsg | integer | no |  |  | EPSG code for the scene/output CRS (default: demo 32640 or current location CRS) |
| res_vhr | double |  |  | 0.5 | VHR RGB ground sampling distance in map units |
| res_hyp | double |  |  | 4.0 | Hyp4U-1 VNIR ground sampling distance in map units |
| res_s1 | double |  |  | 10.0 | Sentinel-1 pixel spacing in map units |
| s1_source | string |  |  | simulated | Sentinel-1 basis: simulated, real via r.in.sentinel, or auto (try real, fallback simulated) |
| s1_input |  | no |  |  | Existing Sentinel-1 backscatter raster (dB) to use as radar basis |
| s1_start | string | no |  |  | Start date (YYYY-MM-DD) for Sentinel-1 search (default: 90 days before s1_end) |
| s1_end | string | no |  |  | End date (YYYY-MM-DD) for Sentinel-1 search (default: today) |
| s1_collection | string | no |  | sentinel-1-rtc | STAC collection for Sentinel-1 download via r.in.sentinel |
| s1_band | string | no |  | vv | Sentinel-1 polarization band (e.g. vv, vh) |
| seed | integer |  |  | 42 | Random seed for reproducible texture/speckle/noise and random placement |
| emit_input |  | no |  |  | Local EMIT L2A RFL .nc file to import (i.hyper.import) as spectral endmember source |
| emit_raster |  | no |  |  | Existing EMIT reflectance 3D raster (i.hyper.import product=emit) to use as spectral endmember source |
| emit_start | string | no |  |  | Start date (YYYY-MM-DD) for r.in.emit download search (latest cloud-free in range) |
| emit_end | string | no |  |  | End date (YYYY-MM-DD) for r.in.emit download search (default: today) |
| emit_clouds | integer | no |  | 20 | Maximum cloud cover percentage for r.in.emit search |
| emit_n_endmembers | integer | no |  | 8 | Number of endmembers to extract from EMIT (i.hyper.endmembers) |
| emit_background | string |  |  | auto | auto: only when sensors does not include hyp4u1 (then the hyp4u1 sensor cube replaces it); on: always, with its files and 3D raster suffixed _legacy when hyp4u1 is also simulated |
| hyp_output_3d | string | no |  |  | Name for the legacy Hyp4U-1 3D raster (default: <output>_hyp4u1, or <output>_hyp4u1_legacy when sensors includes hyp4u1) |
| lulc_source | string |  |  | r.in.landcover | ign_cosia downloads the IGN CoSIA 1 m land cover (France) from the Geoplateforme and also feeds the sensor cubes |
| cosia_period | string |  |  | latest | CoSIA period; latest fills each tile from the most recent period with coverage |
| lulc |  | no |  |  | Existing CoSIA-coded land-cover raster (codes 1-17, e.g. a previous <output>_cosia) used instead of downloading CoSIA |
| lulc_res | double |  |  | 1.0 | Resolution of the land-cover and soil grids in map units |
| soil_source | string |  |  | inrae | inrae: harmonised INRAE/Gis Sol dominant soils (Geoplateforme WMS GetFeatureInfo); inrae_wfs: legacy WFS layer; none: nearest LUCAS samples only |
| sensors | string | no | yes |  | One i.hyper.import-compatible 3D raster per sensor (<output>_<sensor>), plus an ENVI cube in directory |
| texture_strength | double |  |  | 1.0 | 1 applies the basemap RGB contrast inside each land-cover class, 0 disables it (no basemap is then needed) |
| gsd | double | no |  |  | Override the finest detector GSD of the sensors (coarser detectors keep their ratio), e.g. for airborne flight heights |
| speclib | string | no |  |  | Spectral library store of the i.hyper.lib_* modules (default: $HOME/grassdata/hyperspeclib) |
| lulc_spectra | string | no |  |  | Land-cover class to spectral library mapping JSON (default: bundled lulc_spectra.json) |
| sensor_db | string | no |  |  | Imaging spectrometer catalogue JSON (default: bundled sensors.json) |
| class_spectra | string |  |  | auto | library: lulc_spectra.json recipes; emit: recipes calibrated on the EMIT L2A scene of emit_input; auto: emit when emit_input is an EMIT NetCDF |
| emit_calib_buffer | double |  |  | 600 | Margin around the region over which EMIT pixels calibrate the class spectra (map units; 0 = region only, from the scene land cover) |
| emit_calib_res | double |  |  | 2.0 | Resolution of the land cover downloaded over the calibration margin (map units) |
| emit_prior | double |  |  | 0.1 | 0 fits the EMIT pixels only; larger values keep rarely seen classes closer to the library |

## Source map

- `i.land.py`: `shapes_for_class@553`, `import_deps@567`, `script_dir@582`, `find_db_file@586`, `etc_dirs@599`, `cache_dir@609`, `import_iland_hyper@616`, `get_dbdata@628`, `grid@634`, `make_srs@643`, `read_asd@653`, `resample_spectrum@672`, `load_spectra_library@684`, `rot_translate@719`, `poly_to_ogr@730`, `point_in_poly@741`, `rasterize_polys@756`, `read_grass_raster@776`, `_read_rgb_bands@798`, `_remove_rasters@815`, `check_basemap_zoom@826`, `basemap_max_zoom@834`, `fetch_basemap@860`, `fetch_landcover@902`, `buffer_extent@943`, `grid_shape@948`, `crop_array_to_extent@955`, `vehicles_too_close@980`, `detect_sam3_vehicles@987`, `fetch_sentinel1@1118`, `read_s1_input_raster@1182`, `read_vehicle_vector@1193`, `auto_place_vehicles@1243`, `lc_to_mat_key@1299`, `make_scene_result@1310`, `build_scene_mleiha@1322`, `build_scene_auto@1485`, `insert_s1_vehicle_returns@1687`, `detect_s1@1710`, `pick_real_s1_candidates@1756`
- `iland_hyper.py`: `_srs@73`, `_transform_bounds@80`, `_lonlat@94`, `output_grid@100`, `_http_get@108`, `_mem_raster@135`, `rasterize_polygons@153`, `_decode_palette@182`, `_cosia_tile@216`, `fetch_cosia@258`, `cosia_to_worldcover@368`, `_soil_record@396`, `_geojson_geom@411`, `_soils_gfi@420`, `_soils_wfs@479`, `fetch_soils@508`, `to_grid@611`, `select_spectrum@634`, `load_sensor@777`, `srf_matrix@845`, `class_spectra@855`, `srgb_to_linear@904`, `visible_channel_weights@910`, `texture_factors@929`, `_envi_header@967`, `synthesize_cube@999`
- `pre_ir_texture/i.land.py`: `shapes_for_class@589`, `import_deps@603`, `script_dir@618`, `find_db_file@622`, `etc_dirs@635`, `cache_dir@645`, `import_iland_hyper@652`, `get_dbdata@664`, `grid@670`, `make_srs@679`, `read_asd@689`, `resample_spectrum@708`, `load_spectra_library@720`, `rot_translate@755`, `poly_to_ogr@766`, `point_in_poly@777`, `rasterize_polys@792`, `read_grass_raster@812`, `_read_rgb_bands@834`, `_remove_rasters@851`, `check_basemap_zoom@862`, `basemap_max_zoom@870`, `fetch_basemap@896`, `fetch_landcover@938`, `buffer_extent@979`, `grid_shape@984`, `crop_array_to_extent@991`, `vehicles_too_close@1016`, `detect_sam3_vehicles@1023`, `fetch_sentinel1@1154`, `read_s1_input_raster@1218`, `read_vehicle_vector@1229`, `auto_place_vehicles@1279`, `lc_to_mat_key@1335`, `make_scene_result@1346`, `build_scene_mleiha@1358`, `build_scene_auto@1521`, `insert_s1_vehicle_returns@1723`, `detect_s1@1746`, `pick_real_s1_candidates@1792`
- `pre_ir_texture/iland_hyper.py`: `_srs@76`, `_transform_bounds@83`, `_lonlat@97`, `output_grid@103`, `_http_get@111`, `_mem_raster@138`, `rasterize_polygons@156`, `_decode_palette@185`, `_cosia_tile@219`, `fetch_cosia@261`, `cosia_to_worldcover@371`, `_soil_record@399`, `_geojson_geom@414`, `_soils_gfi@423`, `_soils_wfs@482`, `fetch_soils@511`, `to_grid@614`, `select_spectrum@637`, `load_sensor@780`, `srf_matrix@848`, `class_spectra@858`, `emit_pixels@916`, `footprint_fractions@1000`, `solve_class_spectra@1040`, `ratio_on_grid@1076`, `emit_class_calibration@1092`, `srgb_to_linear@1166`, `visible_channel_weights@1172`, `texture_factors@1191`, `_envi_header@1229`, `synthesize_cube@1261`
- `tests/iland_hyper_test.py`: `sensors_db@21`, `classes@26`, `test_class_recipes_sum_to_one@32`, `test_decode_palette_nearest_and_transparent@40`, `test_blended_edge_takes_neighbour_class@53`, `test_every_catalogue_sensor_loads@68`, `test_hyp4u1_detectors@79`, `test_gsd_override_keeps_ratio@87`, `_toy_sensor@92`, `_read_cube@104`, `test_cube_is_linear_mixture@108`, `test_cube_nodata_when_mostly_uncovered@129`, `test_coarse_detector_repeated_on_fine_grid@146`, `test_visible_weights_partition_and_fade@168`, `test_texture_keeps_class_mean_and_skips_vehicles@176`, `test_texture_modulates_visible_only@189`, `test_texture_mean_exact_after_clipping@214`

## Documentation found in the project

<!-- source: i.land.html -->

## DESCRIPTION

*i.land* simulates a small georeferenced land scene containing civilian and military vehicles and generates three complementary sensor views together with vehicle detection products. The module follows the design spirit of *i.ocean* (reusable object database and simulated areas placed into a world/GRASS GIS project) and packages the generation method developed for the Mleiha (UAE) vehicle-detection study.

For a selected region (*scene=auto*, default), *i.land* can use *[i.basemap](i.basemap.html)* (default: `Google_Satellite`) as the VHR RGB basis and *[r.in.landcover](r.in.landcover.html)* to define the land elements available to scene composition (background materials, suitable placement areas, and tree/canopy elements). Existing basemap or landcover rasters may be supplied instead of being fetched.

Vehicles are instantiated from a JSON shape/part database and material/paint definitions. They may be provided by the user as point vector maps (one for civilians and/or one for military, following the *i.land* conventions below) or, for any class not provided, their number and placement are chosen randomly within suitable landcover elements (optionally controlled by **n_civilian** / **n_military**).

The module produces:

1.  **VHR RGB** (sub-metre, basemap or simulated base) as a GeoTIFF/PNG and vehicle footprint vectors.
2.  **Sentinel-1 SAR backscatter** (simulated, landcover/scene-informed) and probable vehicle-detection points.
3.  **Simulated Hyp4U-1 hyperspectral cube** (130 bands, 400–1700 nm, 4 m VNIR; bands at or above 1000 nm are synthesised at 8 m effective resolution and repeated on the 4 m grid) with per-pixel vehicle paint detections derived by spectral similarity.

Paint and background spectra are resampled from local laboratory spectra under **dbdata** (default: `$HOME/DBDATA`, e.g. USGS splib07 ASD) with robust fallbacks when a source file is unavailable. Tree crowns can occlude vehicles (partially or fully), affecting VHR appearance, SAR backscatter, and hyperspectral mixing.

## VEHICLE INPUT CONVENTIONS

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

## VEHICLE DATABASE

Shapes are defined in *vehicle_shapes.json* (local metres, origin at vehicle centre, +y forward, +x starboard) with an outer rectangular footprint and labelled paint/glass parts. The bundled database includes the original generic archetypes plus museum-documented civilian and military vehicles. Entries added from museum collections carry **label**, **source**, **source_url** and, where needed, **dimensions_note**; dimensions are the museum's published exterior values. For tanks the footprint uses the hull/body footprint, not the gun-forward length.

Random selection (and validation of user `shape` values) uses the **class** field of the loaded shapes database, so a new vehicle becomes available to *civilian* / *military* placement by adding one entry with `class: civilian` or `class: military`. See the module README for the full shape list and museum sources.

## IGN LAND COVER AND SOILS

With **lulc_source**=*ign_cosia*, or whenever **sensors** is set, *i.land* downloads the IGN *CoSIA* land cover (Couverture du Sol par IA, 17 classes, produced at 0.2 m from the national orthophotography) from the Géoplateforme WMS (`data.geopf.fr/wms-r`) at **lulc_res** (default 1 m) over the computational region. The rendered tiles are decoded back to class codes from the official legend colours and warped to the project CRS. CoSIA is published by department and period; **cosia_period**=*latest* takes each tile from the most recent period (2024-2026, then 2021-2023, then 2017-2020) that covers it. Tiles are cached under **cache** (default `directory/cache`). CoSIA covers metropolitan France only; outside its coverage the module stops, and a CoSIA-coded raster can be given with **lulc**. With **lulc_source**=*ign_cosia* the CoSIA classes also replace *r.in.landcover* as the element map used to place vehicles.

The soil under each pixel comes from the INRAE / Gis Sol dominant soil map (Référentiel Régional Pédologique, 1:250 000), **soil_source**=*inrae* (harmonised map, read with WMS GetFeatureInfo) or *inrae_wfs* (legacy WFS layer, announced for withdrawal in December 2026). Each soil unit gives its dominant soil name in the French *Référentiel Pédologique* (CALCOSOL, BRUNISOL, LUVISOL, ...).

## SIMULATED IMAGING SPECTROMETER CUBES

**sensors** lists the imaging spectrometers to simulate. For each one *i.land* builds a surface reflectance cube from the 1 m land cover:

1.  Every CoSIA class is a linear mixture of spectra drawn from the shared spectral library store of the *i.hyper.lib\_\** modules (**speclib**, default `$HOME/grassdata/hyperspeclib`): the median of the store records that a selector matches, plus soil and shade terms. The bundled *lulc_spectra.json* holds these recipes (roof materials, asphalt, conifer needles, broadleaf leaves, wheat and maize canopies, greenhouse film, ...); edit it, or pass another with **lulc_spectra**, to match the season and the region.
2.  The soil term is local: for each soil unit, the nearest LUCAS 2009 topsoil VisNIR samples (OSSL part of the store) whose measured properties fit the dominant soil (for example CaCO3 of 5 % or more for a CALCOSOL, pH below 5 and sand of 50 % or more for a PODZOSOL) are averaged, within growing radii up to 400 km. When too few samples fit, the nearest samples of any soil are used and a warning is printed. LUCAS spectra are measured on dried, sieved samples and are brighter than a field surface.
3.  Vehicles of the scene that are not under a crown are burnt into the 1 m grid with their paint spectrum.
4.  The visible range gets the texture of a true-colour basemap at 1 m (*i.basemap*, **basemap_server**: `Google_Satellite`, `Bing_Aerial`, `ESRI_WorldImagery`, ..., or the **basemap** raster). The scene basemap is reused, averaged to 1 m, when there is one; otherwise *i.basemap* is fetched at **lulc_res** (Google zoom 17 at mid latitudes). Each 1 m pixel gets one factor per channel: its linear (sRGB-decoded) blue, green and red over the mean of all pixels of the same class and soil unit, clipped to 0.33-3 and re-centred so that every class keeps its library mean. The factors multiply the spectrum before band convolution, interpolated between 470, 550 and 650 nm, and fade out between 680 and 750 nm: the near and short-wave infrared are left untouched. **texture_strength** scales the deviations (0 disables the texture, and no basemap is then needed); simulated vehicles keep their paint spectrum. Basemaps are tone-mapped mosaics with shadows and a registration offset of a metre or more against CoSIA, so the texture carries realistic spatial structure rather than calibrated radiometry.
5.  The 1 m endmember fractions are aggregated to the GSD of each detector, mixed linearly, and convolved with a Gaussian response of the band FWHM. A detector coarser than the finest one is computed at its own GSD and repeated on the finest grid.

The band centres, FWHM and GSD come from the bundled *sensors.json* (**sensor_db**). It holds HYP4U-1, AVIRIS-Classic, AVIRIS-NG, AVIRIS-3, PRISMA, EnMAP, Tanager-1, EMIT, DESIS, HISUI, ZY-1 02D AHSI, CHIME (planned), Wyvern Dragonette-1 to -4, Pixxel Tech Demo 1, Shakuntala, Firefly and Honeybee (planned), IPERLITE and Orbital Sidekick GHOSt, each with its sources. Entries marked `approximate` generate their band centres and FWHM from the published range, band count and bandwidth because the operator publishes no per-band table. **gsd** sets the finest detector GSD, for example for an airborne sensor flown at another height.

Each cube is written to **directory** as an ENVI BSQ file (`<output>_<sensor>.bsq/.hdr`, NULL as -9999) and, unless **-g** is given, imported with *i.hyper.import* **product**=*envi* as the 3D raster `<output>_<sensor>`, with the same `hyper.json` band metadata (wavelength, FWHM, validity) as a real import. The 1 m class and soil grids are imported as `<output>_cosia` and `<output>_soil`. The class shares, recipes with the store records used, soil units and the LUCAS samples behind every soil spectrum are listed under `sensor_cubes` in `scene_report.json`.

The cubes contain no atmosphere, noise, adjacency effect or BRDF: they are surface reflectance as the sensor would sample it.

## DOWNLOAD SPEED

Web basemap tiles are fetched by *i.basemap* at **basemap_zoom**, 17 by default: 0.87 m pixels for Google at 43 N, resampled to the 0.5 m VHR view and averaged to the 1 m texture grid. Each zoom level fetches four times the tiles of the level below: over 2 km x 2 km, Google took 46 s at zoom 16, 135 s at zoom 17 and 467 s at zoom 18. Set **basemap_zoom**=*18* for full detail in the VHR view and the SAM3 vehicle detection (a car is about 2 x 5 pixels at zoom 17), or *auto* to follow **res_vhr**. Servers whose highest zoom is below the requested one (USGS_Topo, Landsat, ...) use *auto*. Basemap and IGN tiles are kept in **cache** (default `directory/cache`), so a run over the same area reuses them; point several output directories at one **cache** to share it.

## SCENE MODES

- **auto** (default): derive VHR basis from *i.basemap* (unless **basemap** is given or **-b**), derive elements from *r.in.landcover* (unless **landcover** is given or **-l**), and place vehicles from user point maps and/or randomly. Extent defaults to the current computational region unless overridden.
- **mleiha_demo**: reproduces the bundled Mleiha (UAE) study scene (600×600 m, EPSG:32640) with six vehicles and four tree crowns on the study's synthetic base, including one civilian and one military vehicle parked under a high crown (preserves the original generation method).
- **config**: load extent/CRS/vehicles/trees from a JSON file (**scene_config**).

## NOTES

- Run inside a GRASS GIS session. External products (GeoTIFF/GeoJSON/CSV/PNG maps and `scene_report.json`) are written to **directory**. Unless **-g** is given, rasters and vectors are imported into the current mapset with names prefixed by **output**.
- Fetching *i.basemap* / *r.in.landcover* requires network access and their respective dependencies (e.g. GDAL tile access, `cubo`/STAC for landcover). On failure the module warns and falls back to a simulated base / default elements.
- Spectral sources are resolved locally from **dbdata**; no spectral data are redistributed.

## EXAMPLES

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

## SEE ALSO

*[i.basemap](i.basemap.html)*, *[i.hyper.import](i.hyper.import.html)*, *[i.hyper.lib_ecosis](i.hyper.lib_ecosis.html)*, *[i.hyper.lib_ossl](i.hyper.lib_ossl.html)*, *[i.hyper.lib_usgs](i.hyper.lib_usgs.html)*, *[i.hyper.speclookup](i.hyper.speclookup.html)*, *[i.ocean](i.ocean.html)*, *[r.in.gdal](https://grass.osgeo.org/grass-stable/manuals/r.in.gdal.html)*, *[r.in.landcover](r.in.landcover.html)*, *[r3.what](https://grass.osgeo.org/grass-stable/manuals/r3.what.html)*, *[v.import](https://grass.osgeo.org/grass-stable/manuals/v.import.html)*

IGN CoSIA: <https://cartes.gouv.fr/rechercher-une-donnee/dataset/IGNF_COSIA>; INRAE dominant soils: <https://cartes.gouv.fr/rechercher-une-donnee/dataset/INRAE_CARTE-DES-SOLS>.

## AUTHORS

Yann Chemin

<!-- source: i.land.md -->

## DESCRIPTION

*i.land* simulates a small georeferenced land scene containing civilian and
military vehicles and generates three complementary sensor views together with
vehicle detection products. The module follows the design spirit of *i.ocean*
(reusable object database and simulated areas placed into a world/GRASS GIS
project) and packages the generation method developed for the Mleiha (UAE)
vehicle-detection study.

For a selected region (*scene=auto*, default), *i.land* can use
*[i.basemap](i.basemap.md)* (default: `Google_Satellite`) as the VHR RGB basis
and *[r.in.landcover](r.in.landcover.md)* to define the land elements available
to scene composition (background materials, suitable placement areas, and
tree/canopy elements). Existing basemap or landcover rasters may be supplied
instead of being fetched.

Vehicles are instantiated from a JSON shape/part database and material/paint
definitions. They may be provided by the user as point vector maps (one for
civilians and/or one for military, following the *i.land* conventions below) or,
for any class not provided, their number and placement are chosen randomly
within suitable landcover elements (optionally controlled by **n_civilian** /
**n_military**).

The module produces:

1. **VHR RGB** (sub-metre, basemap or simulated base) as a GeoTIFF/PNG and
   vehicle footprint vectors.
2. **Sentinel-1 SAR backscatter** (simulated, landcover/scene-informed) and
   probable vehicle-detection points.
3. **Simulated Hyp4U-1 hyperspectral cube** (130 bands, 400–1700 nm, 4 m VNIR;
   bands at or above 1000 nm are synthesised at 8 m effective resolution and
   repeated on the 4 m grid) with per-pixel vehicle paint detections derived by
   spectral similarity.

Paint and background spectra are resampled from local laboratory spectra under
**dbdata** (default: `$HOME/DBDATA`, e.g. USGS splib07 ASD) with robust
fallbacks when a source file is unavailable. Tree crowns can occlude vehicles
(partially or fully), affecting VHR appearance, SAR backscatter, and
hyperspectral mixing.

## VEHICLE INPUT CONVENTIONS

User vehicles are supplied as point vector maps via **civilian** and/or
**military**. Point geometry gives the vehicle position. Optional attribute
columns (layer 1):

| column | meaning | default |
|---|---|---|
| `shape` | any id in `vehicle_shapes.json` (e.g. `sedan`/`pickup`/`vw_beetle` civilian, `mil_jeep`/`mil_truck`/`m1a1_abrams` military) | random from class |
| `paint` | paint id from `vehicle_paints.json` (e.g. `white_civil`, `olive_mil`) | random from class |
| `heading` or `hd` | heading in degrees | random |
| `vid` | vehicle identifier | auto |
| `label` | descriptive label | auto |
| `under_tree` | 0/1, placed under canopy | 0 |

If a class has no user-provided map, **n_civilian** / **n_military** vehicles
are placed randomly in suitable landcover elements; if those counts are not
given, the number is chosen randomly.

## VEHICLE DATABASE

Shapes are defined in *vehicle_shapes.json* (local metres, origin at vehicle
centre, +y forward, +x starboard) with an outer rectangular footprint and
labelled paint/glass parts. The bundled database includes the original generic
archetypes plus museum-documented civilian and military vehicles. Entries added
from museum collections carry **label**, **source**, **source_url** and, where
needed, **dimensions_note**; dimensions are the museum's published exterior
values. For tanks the footprint uses the hull/body footprint, not the
gun-forward length.

Random selection (and validation of user `shape` values) uses the **class**
field of the loaded shapes database, so a new vehicle becomes available to
*civilian* / *military* placement by adding one entry with `class: civilian` or
`class: military`. See the module README for the full shape list and museum
sources.

## IGN LAND COVER AND SOILS

With **lulc_source**=*ign_cosia*, or whenever **sensors** is set, *i.land*
downloads the IGN *CoSIA* land cover (Couverture du Sol par IA, 17 classes,
produced at 0.2 m from the national orthophotography) from the Géoplateforme
WMS (`data.geopf.fr/wms-r`) at **lulc_res** (default 1 m) over the computational
region. The rendered tiles are decoded back to class codes from the official
legend colours and warped to the project CRS. CoSIA is published by department
and period; **cosia_period**=*latest* takes each tile from the most recent
period (2024-2026, then 2021-2023, then 2017-2020) that covers it. Tiles are
cached under **cache** (default `directory/cache`). CoSIA covers metropolitan France only;
outside its coverage the module stops, and a CoSIA-coded raster can be given
with **lulc**. With **lulc_source**=*ign_cosia* the CoSIA classes also replace
*r.in.landcover* as the element map used to place vehicles.

The soil under each pixel comes from the INRAE / Gis Sol dominant soil map
(Référentiel Régional Pédologique, 1:250 000), **soil_source**=*inrae*
(harmonised map, read with WMS GetFeatureInfo) or *inrae_wfs* (legacy WFS
layer, announced for withdrawal in December 2026). Each soil unit gives its
dominant soil name in the French *Référentiel Pédologique* (CALCOSOL,
BRUNISOL, LUVISOL, ...).

## SIMULATED IMAGING SPECTROMETER CUBES

**sensors** lists the imaging spectrometers to simulate. For each one *i.land*
builds a surface reflectance cube from the 1 m land cover:

1. Every CoSIA class is a linear mixture of spectra drawn from the shared
   spectral library store of the *i.hyper.lib_\** modules (**speclib**,
   default `$HOME/grassdata/hyperspeclib`): the median of the store records
   that a selector matches, plus soil and shade terms. The bundled
   *lulc_spectra.json* holds these recipes (roof materials, asphalt, conifer
   needles, broadleaf leaves, wheat and maize canopies, greenhouse film, ...);
   edit it, or pass another with **lulc_spectra**, to match the season and
   the region.
2. The soil term is local: for each soil unit, the nearest LUCAS 2009 topsoil
   VisNIR samples (OSSL part of the store) whose measured properties fit the
   dominant soil (for example CaCO3 of 5 % or more for a CALCOSOL, pH below
   5 and sand of 50 % or more for a PODZOSOL) are averaged, within growing
   radii up to 400 km. When too few samples fit, the nearest samples of any
   soil are used and a warning is printed. LUCAS spectra are measured on
   dried, sieved samples and are brighter than a field surface.
3. Vehicles of the scene that are not under a crown are burnt into the 1 m
   grid with their paint spectrum.
4. The visible range gets the texture of a true-colour basemap at 1 m
   (*i.basemap*, **basemap_server**: `Google_Satellite`, `Bing_Aerial`,
   `ESRI_WorldImagery`, ..., or the **basemap** raster). The scene basemap
   is reused, averaged to 1 m, when there is one; otherwise *i.basemap* is
   fetched at **lulc_res** (Google zoom 17 at mid latitudes). Each 1 m pixel gets one factor per channel: its
   linear (sRGB-decoded) blue, green and red over the mean of all pixels of
   the same class and soil unit, clipped to 0.33-3 and re-centred so that
   every class keeps its library mean. The factors multiply the spectrum
   before band convolution, interpolated between 470, 550 and 650 nm, and
   fade out between 680 and 750 nm: the near and short-wave infrared are
   left untouched. **texture_strength** scales the deviations (0 disables the
   texture, and no basemap is then needed); simulated vehicles keep their
   paint spectrum. Basemaps are tone-mapped mosaics with shadows and a
   registration offset of a metre or more against CoSIA, so the texture
   carries realistic spatial structure rather than calibrated radiometry.
5. The 1 m endmember fractions are aggregated to the GSD of each detector,
   mixed linearly, and convolved with a Gaussian response of the band FWHM.
   A detector coarser than the finest one is computed at its own GSD and
   repeated on the finest grid.

The band centres, FWHM and GSD come from the bundled *sensors.json*
(**sensor_db**). It holds HYP4U-1, AVIRIS-Classic, AVIRIS-NG, AVIRIS-3,
PRISMA, EnMAP, Tanager-1, EMIT, DESIS, HISUI, ZY-1 02D AHSI, CHIME (planned),
Wyvern Dragonette-1 to -4, Pixxel Tech Demo 1, Shakuntala, Firefly and
Honeybee (planned), IPERLITE and Orbital Sidekick GHOSt, each with its
sources. Entries marked `approximate` generate their band centres and FWHM
from the published range, band count and bandwidth because the operator
publishes no per-band table. **gsd** sets the finest detector GSD, for
example for an airborne sensor flown at another height.

Each cube is written to **directory** as an ENVI BSQ file
(`<output>_<sensor>.bsq/.hdr`, NULL as -9999) and, unless **-g** is given,
imported with *i.hyper.import* **product**=*envi* as the 3D raster
`<output>_<sensor>`, with the same `hyper.json` band metadata (wavelength,
FWHM, validity) as a real import. The 1 m class and soil grids are imported
as `<output>_cosia` and `<output>_soil`. The class shares, recipes with the
store records used, soil units and the LUCAS samples behind every soil
spectrum are listed under `sensor_cubes` in `scene_report.json`.

The cubes contain no atmosphere, noise, adjacency effect or BRDF: they are
surface reflectance as the sensor would sample it.

## DOWNLOAD SPEED

Web basemap tiles are fetched by *i.basemap* at **basemap_zoom**, 17 by
default: 0.87 m pixels for Google at 43 N, resampled to the 0.5 m VHR view
and averaged to the 1 m texture grid. Each zoom level fetches four times the
tiles of the level below: over 2 km x 2 km, Google took 46 s at zoom 16,
135 s at zoom 17 and 467 s at zoom 18. Set **basemap_zoom**=*18* for full
detail in the VHR view and the SAM3 vehicle detection (a car is about 2 x 5
pixels at zoom 17), or *auto* to follow **res_vhr**. Servers whose highest
zoom is below the requested one (USGS_Topo, Landsat, ...) use *auto*.
Basemap and IGN tiles are kept in **cache** (default `directory/cache`), so a
run over the same area reuses them; point several output directories at one
**cache** to share it.

## SCENE MODES

- **auto** (default): derive VHR basis from *i.basemap* (unless **basemap** is
  given or **-b**), derive elements from *r.in.landcover* (unless **landcover**
  is given or **-l**), and place vehicles from user point maps and/or randomly.
  Extent defaults to the current computational region unless overridden.
- **mleiha_demo**: reproduces the bundled Mleiha (UAE) study scene (600×600 m,
  EPSG:32640) with six vehicles and four tree crowns on the study's synthetic
  base, including one civilian and one military vehicle parked under a high
  crown (preserves the original generation method).
- **config**: load extent/CRS/vehicles/trees from a JSON file (**scene_config**).

## NOTES

- Run inside a GRASS GIS session. External products (GeoTIFF/GeoJSON/CSV/PNG
  maps and `scene_report.json`) are written to **directory**. Unless **-g** is
  given, rasters and vectors are imported into the current mapset with names
  prefixed by **output**.
- Fetching *i.basemap* / *r.in.landcover* requires network access and their
  respective dependencies (e.g. GDAL tile access, `cubo`/STAC for landcover).
  On failure the module warns and falls back to a simulated base / default
  elements.
- Spectral sources are resolved locally from **dbdata**; no spectral data are
  redistributed.

## EXAMPLES

Auto scene over the current region (Google Satellite basis, ESA WorldCover
elements, random vehicles):

```sh
g.region n=... s=... e=... w=... res=0.5 -p
i.land directory=/tmp/iland_auto output=auto
```

User-provided vehicle positions (i.land conventions) with explicit counts for
the missing class:

```sh
i.land directory=/tmp/iland scene=auto civilian=civ_pts n_military=3 \
       basemap_server=Google_Satellite landcover_collection=esa-worldcover
```

Reproduce the Mleiha study demo:

```sh
i.land directory=/tmp/iland_mleiha scene=mleiha_demo output=demo
```

Write files only (no GRASS import):

```sh
i.land -g directory=/tmp/iland_scene scene=auto
```

IGN CoSIA land cover and INRAE soils over a French site, with vehicles placed
in CoSIA elements, and the same scene as seen by HYP4U-1, PRISMA, EnMAP and a
Wyvern Dragonette-1:

```sh
g.region n=4820731 s=4820331 e=721295 w=720895 res=1 -p
i.land directory=/tmp/iland_fr output=fr lulc_source=ign_cosia \
       sensors=hyp4u1,prisma,enmap,wyvern_dragonette1 emit_background=off \
       basemap_server=Bing_Aerial
r3.info fr_prisma
r3.what input=fr_prisma coordinates=721095,4820531
```

AVIRIS-NG flown low (2 m GSD) over a CoSIA map imported by an earlier run,
soil spectra from the legacy WFS soil layer:

```sh
i.land directory=/tmp/iland_avng output=avng lulc=fr_cosia \
       sensors=aviris_ng gsd=2 soil_source=inrae_wfs emit_background=off
```

## SEE ALSO

*[i.basemap](i.basemap.md)*,
*[i.hyper.import](i.hyper.import.md)*,
*[i.hyper.lib_ecosis](i.hyper.lib_ecosis.md)*,
*[i.hyper.lib_ossl](i.hyper.lib_ossl.md)*,
*[i.hyper.lib_usgs](i.hyper.lib_usgs.md)*,
*[i.hyper.speclookup](i.hyper.speclookup.md)*,
*[i.ocean](i.ocean.md)*,
*[r.in.gdal](https://grass.osgeo.org/grass-stable/manuals/r.in.gdal.html)*,
*[r.in.landcover](r.in.landcover.md)*,
*[r3.what](https://grass.osgeo.org/grass-stable/manuals/r3.what.html)*,
*[v.import](https://grass.osgeo.org/grass-stable/manuals/v.import.html)*

IGN CoSIA: <https://cartes.gouv.fr/rechercher-une-donnee/dataset/IGNF_COSIA>;
INRAE dominant soils:
<https://cartes.gouv.fr/rechercher-une-donnee/dataset/INRAE_CARTE-DES-SOLS>.

## AUTHORS

Yann Chemin

