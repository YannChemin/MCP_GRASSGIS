# grass.pygrass.vector

See the source under the GRASS Python prefix (`etc/python/grass/pygrass/vector/`).

class **Bbox**(north=0, south=0, east=0, west=0, top=0, bottom=0)

Instantiate a Bounding Box class that contains

Source: `/usr/local/grass86/etc/python/grass/pygrass/vector/basic.py:16`

- **_get_b**(self) - Private method to obtain the bottom value
- **_get_e**(self) - Private method to obtain the east value
- **_get_n**(self) - Private method to obtain the north value
- **_get_s**(self) - Private method to obtain the south value
- **_get_t**(self) - Private method to obtain the top value
- **_get_w**(self) - Private method to obtain the west value
- **_repr_html_**(self) - 
- **_set_b**(self, value) - Private method to set the bottom value
- **_set_e**(self, value) - Private method to set the east value
- **_set_n**(self, value) - Private method to set the north value
- **_set_s**(self, value) - Private method to set the south value
- **_set_t**(self, value) - Private method to set the top value
- **_set_w**(self, value) - Private method to set the west value
- **bottom**(property) - property
- **contains**(self, point) - Return True if the object is contained by the BoundingBox
- **east**(property) - property
- **items**(self) - 
- **keys**(self) - 
- **north**(property) - property
- **nsewtb**(self, tb=True) - Return a list of values from bounding box
- **south**(property) - property
- **top**(property) - property
- **west**(property) - property

class **Cats**(c_cats=None)

Instantiate a Category class that contains a ctypes pointer

Source: `/usr/local/grass86/etc/python/grass/pygrass/vector/basic.py:516`

- **cat**(property) - property
- **check_cats_constraints**(self, cats_list, layer=1) - Check if categories match with category constraints
- **delete**(self, cat=None, layer=1) - If cat is given delete cat from line_cats structure
- **get**(self, layer=1) - Return the first found category of given layer
- **get_list**(self, layer=1) - Get list of categories of given field.
- **layer**(property) - property
- **n_cats**(property) - property
- **reset**(self) - Reset the C cats struct from previous values.
- **set**(self, cat, layer=1) - Add new field/cat to category structure if doesn't exist yet.

class **Ilist**(integer_list=None)

Instantiate a list of integer using the C GRASS struct ``ilist``,

Source: `/usr/local/grass86/etc/python/grass/pygrass/vector/basic.py:433`

- **append**(self, value) - Append an integer to the list
- **contains**(self, value) - Check if value is in the list
- **extend**(self, ilist) - Extend the list with another Ilist object or
- **remove**(self, value) - Remove a value from a list
- **reset**(self) - Reset the list

class **Info**(name, mapset='', *aopen, **kwopen)

Basic vector info.

Source: `/usr/local/grass86/etc/python/grass/pygrass/vector/abstract.py:31`

- **_get_comment**(self) - Private method to obtain the Vector comment
- **_get_date**(self) - Private method to obtain the Vector date
- **_get_map_date**(self) - Private method to obtain the Vector map date
- **_get_mapset**(self) - Private method to obtain the Vector mapset
- **_get_mode**(self) - 
- **_get_name**(self) - Private method to obtain the Vector name
- **_get_organization**(self) - Private method to obtain the Vector organization
- **_get_person**(self) - Private method to obtain the Vector person
- **_get_proj**(self) - Private method to obtain the Vector projection code
- **_get_scale**(self) - Private method to obtain the Vector scale
- **_get_thresh**(self) - Private method to obtain the Vector threshold
- **_get_title**(self) - Private method to obtain the Vector title
- **_get_zone**(self) - Private method to obtain the Vector projection zone
- **_set_comment**(self, comm) - Private method to set the Vector comment
- **_set_date**(self, date) - Private method to change the Vector date
- **_set_map_date**(self, datetimeobj) - Private method to change the Vector map date
- **_set_mapset**(self, mapset) - Private method to change the Vector mapset
- **_set_mode**(self, mode) - 
- **_set_name**(self, newname) - Private method to change the Vector name
- **_set_organization**(self, org) - Private method to change the Vector organization
- **_set_person**(self, person) - Private method to change the Vector person
- **_set_proj**(self, proj) - Private method to set the Vector projection code
- **_set_scale**(self, scale) - Private method to set the Vector scale
- **_set_thresh**(self, thresh) - Private method to set the Vector threshold
- **_set_title**(self, title) - Private method to change the Vector title
- **_set_zone**(self, zone) - Private method to set the Vector projection zone
- **build**(self) - Close the vector map and build vector Topology
- **close**(self, build=False) - Method to close the Vector
- **comment**(property) - property
- **date**(property) - property
- **exist**(self) - Return if the Vector exists or not
- **full_name**(property) - property
- **is_3D**(self) - Return if the Vector is 3D
- **is_open**(self) - Return if the Vector is open
- **map_date**(property) - property
- **mapset**(property) - property
- **maptype**(property) - property
- **mode**(property) - property
- **name**(property) - property
- **open**(self, mode=None, layer=1, overwrite=None, with_z=None, tab_name='', tab_cols=None, link_name=None, link_key='cat', link_db='$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db', link_driver='sqlite') - Open a Vector map.
- **organization**(property) - property
- **person**(property) - property
- **proj**(property) - property
- **proj_name**(property) - property
- **remove**(self) - Remove vector map
- **rename**(self, newname) - Method to rename the Vector map
- **scale**(property) - property
- **thresh**(property) - property
- **title**(property) - property
- **write_header**(self) - Save the change in the C struct permanently to disk.
- **zone**(property) - property

class **Vector**(name, mapset='', *args, **kwargs)

Vector class is the grass vector format without topology

Source: `/usr/local/grass86/etc/python/grass/pygrass/vector/__init__.py:51`

- **has_color_table**(self) - Return if vector has color table associated in file system;
- **next**(self) - 
- **rewind**(self) - Rewind vector map to cause reads to start at beginning.
- **write**(self, geo_obj, cat=None, attrs=None) - Write geometry features and attributes.

class **VectorTopo**(name, mapset='', *args, **kwargs)

Vector class with the support of the GRASS topology.

Source: `/usr/local/grass86/etc/python/grass/pygrass/vector/__init__.py:260`

- **areas_to_wkb_list**(self, bbox=None, field=1) - Return all features of type point, line, boundary or centroid
- **bbox**(self) - Return the BBox of the vector map
- **cat**(self, cat_id, vtype, layer=None, generator=False, geo=None) - Return the geometry features with category == cat_id.
- **close**(self, build=True, release=True) - Close the VectorTopo map, if release is True, the memory
- **delete**(self, feature_id) - Remove a feature by its id
- **features_to_wkb_list**(self, bbox=None, feature_type='point', field=1) - Return all features of type point, line, boundary or centroid
- **is_empty**(self) - Return if a vector map is empty or not
- **num_primitive_of**(self, primitive) - Return the number of primitive
- **num_primitives**(self) - Return dictionary with the number of all primitives
- **number_of**(self, vtype) - Return the number of the chosen element type
- **read**(self, feature_id) - Return a geometry object given the feature id.
- **restore**(self, geo_obj) - 
- **rewind**(self) - Rewind vector map to cause reads to start at beginning. ::
- **rewrite**(self, geo_obj, cat, attrs=None, **kargs) - Rewrite a geometry features
- **table_to_dict**(self, where=None) - Return the attribute table as a dictionary with the category as keys
- **viter**(self, vtype, idonly=False) - Return an iterator of vector features

## read_line(feature_id, c_mapinfo, table=None, writeable=False, c_points=None, c_cats=None, is2D=True)

Return a geometry object given the feature id and the c_mapinfo.

Source: `/usr/local/grass86/etc/python/grass/pygrass/vector/geometry.py:1943`

## read_next_line(c_mapinfo, table=None, writeable=False, c_points=None, c_cats=None, is2D=True)

Return the next geometry feature of a vector map.

Source: `/usr/local/grass86/etc/python/grass/pygrass/vector/geometry.py:1899`

- **test_vector_name** = `'vector_doctest_map'` 

