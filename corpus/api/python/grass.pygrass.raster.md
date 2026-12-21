# grass.pygrass.raster

See the source under the GRASS Python prefix (`etc/python/grass/pygrass/raster/`).

class **Buffer**(/, *args, **kwargs)

shape, mtype='FCELL', buffer=None, offset=0,

Source: `/usr/local/grass86/etc/python/grass/pygrass/raster/buffer.py:14`

- **mtype**(property) - property

class **RasterAbstractBase**(name, mapset='', *aopen, **kwopen)

Raster_abstract_base: The base class from which all sub-classes

Source: `/usr/local/grass86/etc/python/grass/pygrass/raster/abstract.py:260`

- **_check_overwrite**(self) - Raise OpenError if the map exists and overwrite is not set.
- **_get_cats_title**(self) - 
- **_get_mode**(self) - 
- **_get_mtype**(self) - Private method to get the Raster type
- **_get_name**(self) - Private method to return the Raster name
- **_get_overwrite**(self) - 
- **_repr_png_**(self) - 
- **_set_cats_title**(self, newtitle) - 
- **_set_mode**(self, mode) - 
- **_set_mtype**(self, mtype) - Private method to change the Raster type
- **_set_name**(self, newname) - Private method to change the Raster name
- **_set_overwrite**(self, overwrite) - 
- **_set_raster_window**(self, region) - 
- **cats_title**(property) - property
- **close**(self) - Close the map
- **copy_cats**(self, raster) - Copy categories from another raster map object
- **exist**(self) - Return True if the map already exist, and
- **fullname**(self) - Return the full name of a raster map: name@mapset
- **get_cat**(self, label) - Return a category given an index or a label
- **get_cats**(self) - Return a category object
- **get_value**(self, point, region=None) - This method returns the pixel value of a given pair of coordinates:
- **has_cats**(self) - Return True if the raster map has categories
- **is_open**(self) - Return True if the map is open False otherwise.
- **mode**(property) - property
- **mtype**(property) - property
- **name**(property) - property
- **name_mapset**(self, name=None, mapset=None) - Return the full name of the Raster.
- **num_cats**(self) - Return the number of categories
- **overwrite**(property) - property
- **read_cats**(self) - Read category from the raster map file
- **read_cats_rules**(self, filename, sep=':') - Read category from the raster map file
- **remove**(self) - Remove the map
- **rename**(self, newname) - Rename the map
- **set_cat**(self, label, min_cat, max_cat=None, index=None) - Set or update a category
- **set_cats**(self, category) - The internal categories are copied from this object.
- **set_region**(self, region) - Set the computational region that can be different from the
- **set_region_from_rast**(self, rastname='', mapset='') - Set the computational region from a map,
- **sort_cats**(self) - Sort categories order by range
- **write_cats**(self) - Write category to the raster map file
- **write_cats_rules**(self, filename, sep=':') - Write category to the raster map file

class **RasterRow**(name, mapset='', *aopen, **kwopen)

Raster_row_access": Inherits: "Raster_abstract_base" and implements

Source: `/usr/local/grass86/etc/python/grass/pygrass/raster/__init__.py:35`

- **get_row**(self, row, row_buffer=None) - Private method that return the row using the read mode
- **open**(self, mode=None, mtype=None, overwrite=None) - Open the raster if exist or created a new one.
- **put_row**(self, row) - Private method to write the row sequentially.

class **RasterRowIO**(name, *args, **kargs)

Raster_row_cache_access": The same as "Raster_row_access" but uses

Source: `/usr/local/grass86/etc/python/grass/pygrass/raster/__init__.py:217`

- **close**(self) - Function to close the raster
- **get_row**(self, row, row_buffer=None) - This method returns the row using:
- **open**(self, mode=None, mtype=None, overwrite=False) - Open the raster if exist or created a new one.

class **RasterSegment**(name, srows=64, scols=64, maxmem=100, *args, **kargs)

Raster_segment_access": Inherits "Raster_abstract_base" and uses the

Source: `/usr/local/grass86/etc/python/grass/pygrass/raster/__init__.py:283`

- **_get_mode**(self) - 
- **_set_mode**(self, mode) - 
- **close**(self, rm_temp_files=True) - Close the map, copy the segment files to the map.
- **get**(self, row, col) - Return the map value using the `segment.get` method
- **get_row**(self, row, row_buffer=None) - Return the row using the `segment.get_row` method
- **map2segment**(self) - Transform an existing map to segment file.
- **mode**(property) - property
- **open**(self, mode=None, mtype=None, overwrite=None) - Open the map, if the map already exist: determine the map type
- **put**(self, row, col, val) - Write the value to the map using the `segment.put` method
- **put_row**(self, row, row_buffer) - Write the row using the `segment.put_row` method
- **segment2map**(self) - Transform the segment file to a map.

class **RowIO**()

(no docstring)

Source: `/usr/local/grass86/etc/python/grass/pygrass/raster/rowio.py:41`

- **get**(self, row_index, buf) - 
- **open**(self, fd, rows, cols, mtype) - 
- **release**(self) - 

class **Segment**(srows=64, scols=64, maxmem=100)

(no docstring)

Source: `/usr/local/grass86/etc/python/grass/pygrass/raster/segment.py:14`

- **close**(self) - Free memory allocated to segment and delete temp file.
- **cols**(self) - 
- **flush**(self) - Flush pending updates to disk.
- **format**(self, mapobj, file_name='', fill=True) - The segmentation routines require a disk file to be used for paging
- **get**(self, row_index, col_index) - Return the value of the map
- **get_row**(self, row_index, buf) - Return the row using, the `segment` method
- **get_seg_number**(self, row_index, col_index) - Return the segment number
- **init**(self, mapobj, file_name='') - 
- **nseg**(self) - 
- **open**(self, mapobj) - Open a segment it is necessary to pass a RasterSegment object.
- **put**(self, row_index, col_index) - Write the value to the map
- **put_row**(self, row_index, buf) - Write the row using the `segment` method
- **release**(self) - Free memory allocated to segment.
- **rows**(self) - 
- **segments_in_mem**(self) - 

- **WARN_OVERWRITE** = `'Raster map <{0}> already exists and will be overwritten'` 

## numpy2raster(array, mtype, rastname, overwrite=False)

Save a numpy array to a raster map

Source: `/usr/local/grass86/etc/python/grass/pygrass/raster/__init__.py:686`

## random_map(mapname, mtype, overwrite=True, factor=100)

(no docstring)

Source: `/usr/local/grass86/etc/python/grass/pygrass/raster/__init__.py:591`

## random_map_only_columns(mapname, mtype, overwrite=True, factor=100)

(no docstring)

Source: `/usr/local/grass86/etc/python/grass/pygrass/raster/__init__.py:575`

## raster2numpy(rastname, mapset='')

Return a numpy array from a raster map

Source: `/usr/local/grass86/etc/python/grass/pygrass/raster/__init__.py:607`

## raster2numpy_img(rastname, region, color='ARGB', array=None)

Convert a raster map layer into a string with

Source: `/usr/local/grass86/etc/python/grass/pygrass/raster/__init__.py:617`

- **test_raster_name** = `'Raster_test_map'` 

