# grass.pygrass.gis

See the source under the GRASS Python prefix (`etc/python/grass/pygrass/gis/`).

class **Gisdbase**(gisdbase='')

Return Gisdbase object. ::

Source: `/usr/local/grass86/etc/python/grass/pygrass/gis/__init__.py:124`

- **_get_name**(self) - 
- **_set_name**(self, name) - 
- **locations**(self) - Return a list of locations that are available in the gisdbase: ::
- **name**(property) - property
- **new_location**(self) - 

class **Location**(location='', gisdbase='')

Location object ::

Source: `/usr/local/grass86/etc/python/grass/pygrass/gis/__init__.py:198`

- **_get_gisdb**(self) - 
- **_get_name**(self) - 
- **_set_gisdb**(self, gisdb) - 
- **_set_name**(self, name) - 
- **gisdbase**(property) - property
- **mapsets**(self, pattern=None, permissions=True) - Return a list of the available mapsets.
- **name**(property) - property
- **path**(self) - Return the complete path of the location

class **Mapset**(mapset='', location='', gisdbase='')

Mapset ::

Source: `/usr/local/grass86/etc/python/grass/pygrass/gis/__init__.py:292`

- **_get_gisdb**(self) - 
- **_get_loc**(self) - 
- **_get_name**(self) - 
- **_set_gisdb**(self, gisdb) - 
- **_set_loc**(self, loc) - 
- **_set_name**(self, name) - 
- **current**(self) - Set the mapset as current
- **delete**(self) - Delete the mapset
- **gisdbase**(property) - property
- **glist**(self, type, pattern=None) - Return a list of grass types like:
- **is_current**(self) - Check if the MAPSET is the working MAPSET
- **location**(property) - property
- **name**(property) - property
- **path**(self) - Return the complete path of the mapset

class **VisibleMapset**(mapset, location='', gisdbase='')

VisibleMapset object

Source: `/usr/local/grass86/etc/python/grass/pygrass/gis/__init__.py:417`

- **_write**(self, mapsets) - Write to SEARCH_PATH file the changes in the search path
- **add**(self, mapset) - Add a mapset to the search path
- **extend**(self, mapsets) - Add more mapsets to the search path
- **read**(self) - Return the mapsets in the search path
- **remove**(self, mapset) - Remove mapset to the search path
- **reset**(self) - Reset to the original search path

## is_valid(value, path, type)

Private function to check the correctness of a value.

Source: `/usr/local/grass86/etc/python/grass/pygrass/gis/__init__.py:40`

## make_mapset(mapset, location=None, gisdbase=None)

Create a new mapset

Source: `/usr/local/grass86/etc/python/grass/pygrass/gis/__init__.py:104`

## set_current_mapset(mapset, location=None, gisdbase=None)

Set the current mapset as working area

Source: `/usr/local/grass86/etc/python/grass/pygrass/gis/__init__.py:85`

- **test_raster_name** = `'Gis_test_raster'` 

- **test_vector_name** = `'Gis_test_vector'` 

