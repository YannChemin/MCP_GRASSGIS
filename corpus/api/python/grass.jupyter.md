# grass.jupyter

See the source under the GRASS Python prefix (`etc/python/grass/jupyter/`).

class **InteractiveMap**(width=400, height=400, tiles='Esri.WorldGrayCanvas', API_key=None, use_region=False, saved_region=None, map_backend=None)

This class creates interactive GRASS maps with folium or ipyleaflet.

Source: `/usr/local/grass86/etc/python/grass/jupyter/interactivemap.py:225`

- **_basemap_layer**(self, tiles, api_key) - Create the tile layer of the current backend from a tile provider
- **_create_toggle_button**(self, icon, tooltip, controller_class) - 
- **_toggle_mode**(self, change) - 
- **add_layer_control**(self, **kwargs) - Add layer control to display.
- **add_raster**(self, name, title=None, **kwargs) - Imports raster into temporary WGS84 location,
- **add_vector**(self, name, title=None, **kwargs) - Imports vector into temporary WGS84 location, re-formats to a GeoJSON and
- **save**(self, filename) - Save map as an html map.
- **setup_computational_region_interface**(self) - Sets up the interface for users to draw and
- **setup_drawing_interface**(self) - Sets up the drawing interface for users
- **setup_query_interface**(self) - Sets up the query button interface.
- **show**(self) - This function returns a folium figure or ipyleaflet map object

class **Map**(width=None, height=None, filename=None, env=None, session=None, font='sans', text_size=12, renderer='cairo', use_region=False, saved_region=None, read_file=False)

Map creates and displays GRASS maps in

Source: `/usr/local/grass86/etc/python/grass/jupyter/map.py:26`

- **filename**(property) - property
- **region_manager**(property) - property
- **run**(self, tool_name_: str, /, **kwargs) - Run tools from the GRASS display family (tools starting with "d").
- **save**(self, filename) - Saves a PNG image of map to the specified *filename*
- **show**(self) - Displays a PNG image of map

class **Map3D**(width: 'int' = 600, height: 'int' = 400, filename: 'str | None' = None, mode: 'str' = 'fine', resolution_fine: 'int' = 1, screen_backend: 'str' = 'auto', font: 'str' = 'sans', text_size: 'float' = 12, renderer2d: 'str' = 'cairo', use_region: 'bool' = False, saved_region: 'str | None' = None)

Creates and displays 3D visualization using GRASS 3D rendering engine NVIZ.

Source: `/usr/local/grass86/etc/python/grass/jupyter/map3d.py:26`

- **filename**(property) - property
- **region_manager**(property) - property
- **render**(self, **kwargs) - Run rendering using *m.nviz.image*.
- **save**(self, filename) - Saves an image to the specified *filename*
- **show**(self) - Displays a PNG image of map

class **Raster**(name, title=None, use_region=False, saved_region=None, renderer=None, **kwargs)

Overlays rasters on a folium or ipyleaflet map.

Source: `/usr/local/grass86/etc/python/grass/jupyter/interactivemap.py:110`

- **add_to**(self, interactive_map) - Add raster to map object which is an instance of either

class **SeriesMap**(width=None, height=None, env=None, use_region=False, saved_region=None)

Creates visualizations from a series of rasters or vectors in Jupyter

Source: `/usr/local/grass86/etc/python/grass/jupyter/seriesmap.py:20`

- **add_names**(self, names) - Add list of names associated with layers.
- **add_rasters**(self, rasters, **kwargs) - :param list rasters: list of raster layers to add to SeriesMap
- **add_vectors**(self, vectors, **kwargs) - :param list vectors: list of vector layers to add to SeriesMap

class **TimeSeriesMap**(width=None, height=None, env=None, use_region=False, saved_region=None)

Creates visualizations of time-space raster and vector datasets in Jupyter

Source: `/usr/local/grass86/etc/python/grass/jupyter/timeseriesmap.py:73`

- **add_raster_series**(self, baseseries, fill_gaps=False, **kwargs) - :param str baseseries: name of space-time dataset
- **add_vector_series**(self, baseseries, fill_gaps=False, **kwargs) - :param str baseseries: name of space-time dataset
- **d_legend**(self, **kwargs) - Display legend.

class **Vector**(name, title=None, use_region=False, saved_region=None, renderer=None, **kwargs)

Adds vectors to a folium or ipyleaflet map.

Source: `/usr/local/grass86/etc/python/grass/jupyter/interactivemap.py:170`

- **add_to**(self, interactive_map) - Add vector to map

## init(path, location=None, mapset=None, grass_path=None)

Initiates a GRASS session and sets GRASS environment variables.

Source: `/usr/local/grass86/etc/python/grass/jupyter/setup.py:135`

