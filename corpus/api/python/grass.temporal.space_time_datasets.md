# grass.temporal.space_time_datasets

See the source under the GRASS Python prefix (`etc/python/grass/temporal/space_time_datasets/`).

- **GRASS_TIMESTAMP_FMT** = `'%a %b  %d %H:%M:%S %Y'` 

class **Raster3DDataset**(ident) -> 'None'

Raster3d dataset class

Source: `/usr/local/grass86/etc/python/grass/temporal/space_time_datasets.py:490`

- **get_new_instance**(self, ident) - Return a new instance with the type of this class
- **get_new_stds_instance**(self, ident) - Return a new space time dataset instance in which maps
- **get_np_array**(self) - Return this 3D raster map as memmap numpy style array to access the
- **get_type**(self) -> "Literal['raster3d']" - Return the type of this class as string
- **has_grass_timestamp**(self) - Check if a grass file bsased time stamp exists for this map.
- **is_stds**(self) -> 'Literal[False]' - Return True if this class is a space time dataset
- **load**(self) -> 'bool' - Load all info from an existing 3d raster map into the internal structure
- **map_exists**(self) - Return True in case the map exists in the grass spatial database
- **read_timestamp_from_grass**(self) -> 'bool' - Read the timestamp of this map from the map metadata
- **remove_timestamp_from_grass**(self) -> 'bool' - Remove the timestamp from the grass file system based spatial database
- **reset**(self, ident) -> 'None' - Reset the internal structure and set the identifier
- **spatial_disjoint_union**(self, dataset) - Return the three or two dimensional union as spatial_extent object.
- **spatial_intersection**(self, dataset) - Return the three or two dimensional intersection as spatial_extent
- **spatial_overlapping**(self, dataset) - Return True if the spatial extents overlap
- **spatial_relation**(self, dataset) - Return the two or three dimensional spatial relation
- **spatial_union**(self, dataset) - Return the three or two dimensional union as spatial_extent
- **write_timestamp_to_grass**(self) -> 'bool' - Write the timestamp of this map into the map metadata

class **RasterDataset**(ident) -> 'None'

Raster dataset class

Source: `/usr/local/grass86/etc/python/grass/temporal/space_time_datasets.py:67`

- **get_new_instance**(self, ident) - Return a new instance with the type of this class
- **get_new_stds_instance**(self, ident) - Return a new space time dataset instance in which maps
- **get_np_array**(self) - Return this raster map as memmap numpy style array to access the raster
- **get_type**(self) -> "Literal['raster']" - Return the type of this class as string
- **has_grass_timestamp**(self) - Check if a grass file based time stamp exists for this map.
- **is_stds**(self) -> 'Literal[False]' - Return True if this class is a space time dataset
- **load**(self) -> 'bool' - Load all info from an existing raster map into the internal structure
- **map_exists**(self) - Return True in case the map exists in the grass spatial database
- **read_semantic_label_from_grass**(self) -> 'bool' - Read the semantic label of this map from the map metadata
- **read_timestamp_from_grass**(self) -> 'bool' - Read the timestamp of this map from the map metadata
- **remove_timestamp_from_grass**(self) -> 'bool' - Remove the timestamp from the grass file system based
- **reset**(self, ident) -> 'None' - Reset the internal structure and set the identifier
- **set_semantic_label**(self, semantic_label) -> 'None' - Set semantic label identifier
- **spatial_disjoint_union**(self, dataset) - Return the two dimensional union as spatial_extent object.
- **spatial_intersection**(self, dataset) - Return the two dimensional intersection as spatial_extent
- **spatial_overlapping**(self, dataset) - Return True if the spatial extents 2d overlap
- **spatial_relation**(self, dataset) - Return the two dimensional spatial relation
- **spatial_union**(self, dataset) - Return the two dimensional union as spatial_extent
- **write_semantic_label_to_grass**(self) -> 'bool' - Write the semantic label of this map into the map metadata in
- **write_timestamp_to_grass**(self) -> 'bool' - Write the timestamp of this map into the map metadata in

class **SpaceTimeRaster3DDataset**(ident) -> 'None'

Space time raster3d dataset class

Source: `/usr/local/grass86/etc/python/grass/temporal/space_time_datasets.py:1334`

- **get_map_register**(self) - Return the name of the map register table
- **get_new_instance**(self, ident) - Return a new instance with the type of this class
- **get_new_map_instance**(self, ident) - Return a new instance of a map dataset which is associated
- **get_type**(self) -> "Literal['str3ds']" - Return the type of this class as string
- **is_stds**(self) -> 'Literal[True]' - Return True if this class is a space time dataset
- **reset**(self, ident) -> 'None' - Reset the internal structure and set the identifier
- **set_map_register**(self, name) -> 'None' - Set the name of the map register table
- **spatial_disjoint_union**(self, dataset) - Return the three or two dimensional union as spatial_extent object.
- **spatial_intersection**(self, dataset) - Return the three or two dimensional intersection as spatial_extent
- **spatial_overlapping**(self, dataset) - Return True if the spatial extents overlap
- **spatial_relation**(self, dataset) - Return the two or three dimensional spatial relation
- **spatial_union**(self, dataset) - Return the three or two dimensional union as spatial_extent

class **SpaceTimeRasterDataset**(ident) -> 'None'

Space time raster dataset class

Source: `/usr/local/grass86/etc/python/grass/temporal/space_time_datasets.py:1218`

- **get_map_register**(self) - Return the name of the map register table
- **get_new_instance**(self, ident) - Return a new instance with the type of this class
- **get_new_map_instance**(self, ident) - Return a new instance of a map dataset which is associated "
- **get_type**(self) -> "Literal['strds']" - Return the type of this class as string
- **is_stds**(self) -> 'Literal[True]' - Return True if this class is a space time dataset
- **reset**(self, ident) -> 'None' - Reset the internal structure and set the identifier
- **set_map_register**(self, name) -> 'None' - Set the name of the map register table
- **set_semantic_label**(self, semantic_label) -> 'None' - Set semantic label
- **spatial_disjoint_union**(self, dataset) - Return the two dimensional union as spatial_extent object.
- **spatial_intersection**(self, dataset) - Return the two dimensional intersection as spatial_extent
- **spatial_overlapping**(self, dataset) - Return True if the spatial extents 2d overlap
- **spatial_relation**(self, dataset) - Return the two dimensional spatial relation
- **spatial_union**(self, dataset) - Return the two dimensional union as spatial_extent

class **SpaceTimeVectorDataset**(ident) -> 'None'

Space time vector dataset class

Source: `/usr/local/grass86/etc/python/grass/temporal/space_time_datasets.py:1455`

- **get_map_register**(self) - Return the name of the map register table
- **get_new_instance**(self, ident) - Return a new instance with the type of this class
- **get_new_map_instance**(self, ident) - Return a new instance of a map dataset which is associated
- **get_type**(self) -> "Literal['stvds']" - Return the type of this class as string
- **is_stds**(self) -> 'Literal[True]' - Return True if this class is a space time dataset
- **reset**(self, ident) -> 'None' - Reset the internal structure and set the identifier
- **set_map_register**(self, name) -> 'None' - Set the name of the map register table
- **spatial_disjoint_union**(self, dataset) - Return the two dimensional union as spatial_extent object.
- **spatial_intersection**(self, dataset) - Return the two dimensional intersection as spatial_extent
- **spatial_overlapping**(self, dataset) - Return True if the spatial extents 2d overlap
- **spatial_relation**(self, dataset) - Return the two dimensional spatial relation
- **spatial_union**(self, dataset) - Return the two dimensional union as spatial_extent

class **VectorDataset**(ident) -> 'None'

Vector dataset class

Source: `/usr/local/grass86/etc/python/grass/temporal/space_time_datasets.py:879`

- **get_layer**(self) - Return the layer
- **get_new_instance**(self, ident) - Return a new instance with the type of this class
- **get_new_stds_instance**(self, ident) - Return a new space time dataset instance in which maps
- **get_type**(self) -> "Literal['vector']" - Return the type of this class as string
- **has_grass_timestamp**(self) - Check if a grass file bsased time stamp exists for this map.
- **is_stds**(self) -> 'Literal[False]' - Return True if this class is a space time dataset
- **load**(self) -> 'bool' - Load all info from an existing vector map into the internal structure
- **map_exists**(self) - Return True in case the map exists in the grass spatial database
- **read_timestamp_from_grass**(self) -> 'bool' - Read the timestamp of this map from the map metadata
- **remove_timestamp_from_grass**(self) -> 'bool' - Remove the timestamp from the grass file system based spatial
- **reset**(self, ident) -> 'None' - Reset the internal structure and set the identifier
- **spatial_disjoint_union**(self, dataset) - Return the two dimensional union as spatial_extent object.
- **spatial_intersection**(self, dataset) - Return the two dimensional intersection as spatial_extent
- **spatial_overlapping**(self, dataset) - Return True if the spatial extents 2d overlap
- **spatial_relation**(self, dataset) - Return the two dimensional spatial relation
- **spatial_union**(self, dataset) - Return the two dimensional union as spatial_extent
- **write_timestamp_to_grass**(self) -> 'bool' - Write the timestamp of this map into the map metadata in

