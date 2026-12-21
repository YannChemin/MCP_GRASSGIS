# grass.pygrass.utils

See the source under the GRASS Python prefix (`etc/python/grass/pygrass/utils/`).

## coor2pixel(coord, region)

Convert coordinates into a pixel row and col

Source: `/usr/local/grass86/etc/python/grass/pygrass/utils.py:195`

## copy(existingmap, newmap, maptype, **kwargs)

Copy a map

Source: `/usr/local/grass86/etc/python/grass/pygrass/utils.py:124`

## create_test_stream_network_map(map_name='streams')

Create test data

Source: `/usr/local/grass86/etc/python/grass/pygrass/utils.py:519`

## create_test_vector_map(map_name='test_vector')

This functions creates a vector map layer with points, lines, boundaries,

Source: `/usr/local/grass86/etc/python/grass/pygrass/utils.py:441`

## decode(obj, encoding=None)

Decode string coming from c functions,

Source: `/usr/local/grass86/etc/python/grass/pygrass/utils.py:136`

## findfiles(dirpath, match=None)

Return a list of the files

Source: `/usr/local/grass86/etc/python/grass/pygrass/utils.py:38`

## findmaps(type, pattern=None, mapset='', location='', gisdbase='')

Return a list of tuples containing the names of the:

Source: `/usr/local/grass86/etc/python/grass/pygrass/utils.py:54`

## get_lib_path(modname, libname=None)

Return the path of the libname contained in the module.

Source: `/usr/local/grass86/etc/python/grass/pygrass/utils.py:364`

## get_mapset_raster(mapname, mapset='')

Return the mapset of the raster map

Source: `/usr/local/grass86/etc/python/grass/pygrass/utils.py:159`

## get_mapset_vector(mapname, mapset='')

Return the mapset of the vector map

Source: `/usr/local/grass86/etc/python/grass/pygrass/utils.py:169`

## get_raster_for_points(poi_vector, raster, column=None, region=None)

Query a raster map for each point feature of a vector

Source: `/usr/local/grass86/etc/python/grass/pygrass/utils.py:231`

## getenv(env)

Return the current grass environment variables

Source: `/usr/local/grass86/etc/python/grass/pygrass/utils.py:148`

## is_clean_name(name) -> bool

Return if the name is valid

Source: `/usr/local/grass86/etc/python/grass/pygrass/utils.py:179`

## looking(obj, filter_string)

>>> import grass.lib.vector as libvect

Source: `/usr/local/grass86/etc/python/grass/pygrass/utils.py:25`

## pixel2coor(pixel, region)

Convert row and col of a pixel into a coordinates

Source: `/usr/local/grass86/etc/python/grass/pygrass/utils.py:213`

## r_export(rast, output='', fmt='png', **kargs)

(no docstring)

Source: `/usr/local/grass86/etc/python/grass/pygrass/utils.py:347`

## remove(oldname, maptype)

Remove a map

Source: `/usr/local/grass86/etc/python/grass/pygrass/utils.py:109`

## rename(oldname, newname, maptype, **kwargs)

Rename a map

Source: `/usr/local/grass86/etc/python/grass/pygrass/utils.py:114`

## set_path(modulename, dirname=None, path='.')

Set sys.path looking in the the local directory GRASS directories.

Source: `/usr/local/grass86/etc/python/grass/pygrass/utils.py:375`

## split_in_chunk(iterable, length=10)

Split a list in chunk.

Source: `/usr/local/grass86/etc/python/grass/pygrass/utils.py:391`

## table_exist(cursor, table_name)

Return True if the table exist False otherwise

Source: `/usr/local/grass86/etc/python/grass/pygrass/utils.py:419`

- **test_raster_name** = `'Utils_test_raster'` 

- **test_vector_name** = `'Utils_test_vector'` 

