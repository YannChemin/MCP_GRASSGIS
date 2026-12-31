# grass.temporal

See the source under the GRASS Python prefix (`etc/python/grass/temporal/`).

class **AbsoluteTemporalExtent**(table=None, ident=None, start_time=None, end_time=None) -> None

This is the absolute time class for all maps and spacetime datasets

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_extent.py:1028`

- **print_info**(self) -> None - Print information about this class in human readable style
- **print_shell_info**(self) -> None - Print information about this class in shell style

class **AbstractDataset**() -> 'None'

This is the base class for all datasets

Source: `/usr/local/grass87/etc/python/grass/temporal/abstract_dataset.py:23`

- **check_relative_time_unit**(self, unit) -> 'bool' - Check if unit is of type  year(s), month(s), day(s), hour(s),
- **delete**(self) - Delete dataset from database if it exists
- **get_absolute_time**(self) - Returns the start time, the end
- **get_id**(self) - Return the unique identifier of the dataset
- **get_mapset**(self) - Return the mapset
- **get_metadata_dict**(self) -> 'dict' - Build a dictionary from internal metadata storage for JSON output.
- **get_name**(self) - Return the name
- **get_new_instance**(self, ident) - Return a new instance with the type of this class
- **get_number_of_relations**(self) - Return a dictionary in which the keys are the relation names and the
- **get_relative_time**(self) - Returns the start time, the end
- **get_relative_time_unit**(self) - Returns the relative time unit
- **get_spatial_extent**(self) - Return the spatial extent
- **get_spatial_extent_as_tuple**(self) - Return the spatial extent as tuple
- **get_temporal_extent**(self) - Return the temporal extent of the correct internal type
- **get_temporal_extent_as_tuple**(self) - Returns a tuple of the valid start and end time
- **get_temporal_type**(self) - Return the temporal type of this dataset
- **get_type**(self) - Return the type of this class as string
- **insert**(self, dbif=None, execute: 'bool' = True) - Insert dataset into database
- **is_in_db**(self, dbif=None, mapset=None) - Check if the dataset is registered in the database
- **is_stds**(self) - Return True if this class is a space time dataset
- **is_time_absolute**(self) -> 'bool | None' - Return True in case the temporal type is absolute
- **is_time_relative**(self) -> 'bool | None' - Return True in case the temporal type is relative
- **is_topology_build**(self) - Check if the spatial and temporal topology was build
- **print_info**(self) - Print information about this class in human readable style
- **print_self**(self) - Print the content of the internal structure to stdout
- **print_shell_info**(self) - Print information about this class in shell style
- **print_topology_info**(self) -> 'None' - 
- **print_topology_shell_info**(self) -> 'None' - 
- **reset**(self, ident) - Reset the internal structure and set the identifier
- **reset_topology**(self) -> 'None' - Reset any information about temporal topology
- **select**(self, dbif=None, mapset=None) -> 'None' - Select temporal dataset entry from database and fill
- **set_id**(self, ident) -> 'None' - Set the identifier of the dataset
- **set_topology_build_false**(self) -> 'None' - Use this method when the spatio-temporal topology was not build
- **set_topology_build_true**(self) -> 'None' - Use this method when the spatio-temporal topology was build
- **spatial_disjoint_union**(self, dataset) - Return the spatial union as spatial_extent object.
- **spatial_intersection**(self, dataset) - Return the spatial intersection as spatial_extent
- **spatial_overlapping**(self, dataset) - Return True if the spatial extents overlap
- **spatial_relation**(self, dataset) - Return the spatial relationship between self and dataset
- **spatial_union**(self, dataset) - Return the spatial union as spatial_extent
- **temporal_disjoint_union**(self, dataset) - Creates a union with the provided dataset and
- **temporal_extent**(property) - property
- **temporal_intersection**(self, dataset) - Intersect self with the provided dataset and
- **temporal_relation**(self, dataset) - Return the temporal relation of self and the provided dataset
- **temporal_union**(self, dataset) - Creates a union with the provided dataset and
- **update**(self, dbif=None, execute: 'bool' = True, ident=None) - Update the dataset entry in the database from the internal structure
- **update_all**(self, dbif=None, execute: 'bool' = True, ident=None) - Update the dataset entry in the database from the internal structure

class **AbstractDatasetComparisonKeyEndTime**(obj, *args) -> 'None'

This comparison key can be used to sort lists of abstract datasets

Source: `/usr/local/grass87/etc/python/grass/temporal/abstract_dataset.py:665`


class **AbstractDatasetComparisonKeyStartTime**(obj, *args) -> 'None'

This comparison key can be used to sort lists of abstract datasets

Source: `/usr/local/grass87/etc/python/grass/temporal/abstract_dataset.py:614`


class **AbstractMapDataset**() -> None

This is the base class for all maps (raster, vector, raster3d).

Source: `/usr/local/grass87/etc/python/grass/temporal/abstract_map_dataset.py:33`

- **_convert_timestamp**(self) - Convert the valid time into a grass datetime library
- **add_stds_to_register**(self, stds_id, dbif=None, execute: bool = True) - Add a new space time dataset to the register
- **check_for_correct_time**(self) -> bool - Check for correct time
- **check_resolution_with_current_region**(self) - Check if the raster or voxel resolution is
- **delete**(self, dbif=None, update: bool = True, execute: bool = True) - Delete a map entry from database if it exists
- **get_layer**(self) - Return the layer of the map
- **get_map_id**(self) - Return the map id. The map id is the unique identifier
- **get_metadata_dict**(self) - Build a dictionary from internal metadata storage for JSON output.
- **get_new_stds_instance**(self, ident) - Return a new space time dataset instance that store maps with the
- **get_readonly**(self) -> bool - Return True if this map is read-only (belongs to a foreign mapset)
- **get_registered_stds**(self, dbif=None, mapset=None) - Return all space time dataset ids in which this map is registered
- **has_grass_timestamp**(self) - Check if a grass file based time stamp exists for this map.
- **insert**(self, dbif=None, execute: bool = True) - Insert the map content into the database from the internal
- **load**(self) - Load the content of this object from the grass
- **map_exists**(self) - Return True in case the map exists in the grass spatial database
- **print_info**(self) -> None - Print information about this object in human readable style
- **print_self**(self) -> None - Print the content of the internal structure to stdout
- **print_shell_info**(self) -> None - Print information about this object in shell style
- **read_semantic_label_from_grass**(self) -> None - Read the band identifier of this map from the map metadata
- **read_timestamp_from_grass**(self) - Read the timestamp of this map from the map metadata
- **remove_stds_from_register**(self, stds_id, dbif=None, execute: bool = True) - Remove a space time dataset from the register
- **remove_timestamp_from_grass**(self) - Remove the timestamp from the grass file
- **set_absolute_time**(self, start_time, end_time=None) -> bool - Set the absolute time with start time and end time
- **set_relative_time**(self, start_time, end_time, unit) -> bool - Set the relative time interval
- **set_semantic_label**(self, semantic_label) -> None - Set semantic label identifier
- **set_spatial_extent**(self, spatial_extent) -> None - Set the spatial extent of the map
- **set_spatial_extent_from_values**(self, north, south, east, west, top=0, bottom=0) -> None - Set the spatial extent of the map from values
- **set_temporal_extent**(self, extent) -> None - Convenient method to set the temporal extent from a temporal extent
- **set_time_to_absolute**(self) -> None - Set the temporal type to absolute
- **set_time_to_relative**(self) -> None - Set the temporal type to relative
- **spatial_buffer**(self, size, update: bool = False, dbif=None) -> None - Buffer the spatial extent by a given size in all
- **spatial_buffer_2d**(self, size, update: bool = False, dbif=None) -> None - Buffer the spatial extent by a given size in 2d
- **temporal_buffer**(self, increment, update: bool = False, dbif=None) -> None - Create a temporal buffer based on an increment
- **unregister**(self, dbif=None, update: bool = True, execute: bool = True) - Remove the map entry in each space time dataset in which this map
- **update**(self, dbif=None, execute: bool = True) - Update the map content in the database from the internal structure
- **update_absolute_time**(self, start_time, end_time=None, dbif=None) -> None - Update the absolute time
- **update_all**(self, dbif=None, execute: bool = True) - Update the map content in the database from the internal structure
- **update_relative_time**(self, start_time, end_time, unit, dbif=None) -> None - Update the relative time interval
- **write_timestamp_to_grass**(self) - Write the timestamp of this map into the map metadata

class **AbstractSTDSRegister**(table=None, ident=None, registered_stds=None) -> 'None'

This is the base class for all maps to store the space time datasets

Source: `/usr/local/grass87/etc/python/grass/temporal/base.py:1144`

- **get_id**(self) - Convenient method to get the unique identifier (primary key)
- **get_registered_stds**(self) - Get the comma separated list of space time datasets ids
- **id**(property) - property
- **registered_stds**(property) - property
- **set_id**(self, ident) -> 'None' - Convenient method to set the unique identifier (primary key)
- **set_registered_stds**(self, registered_stds) -> 'None' - Get the comma separated list of space time datasets ids

class **AbstractSpaceTimeDataset**(ident) -> 'None'

Abstract space time dataset class

Source: `/usr/local/grass87/etc/python/grass/temporal/abstract_space_time_dataset.py:49`

- **_update_map_timestamps**(self, maps, date_list, dbif) -> 'None' - Update the timestamps of maps with the start and end time
- **_update_where_statement_by_semantic_label**(self, where) - Update given SQL WHERE statement by semantic label.
- **_update_where_statement_by_spatial_extent**(self, where, spatial_extent, spatial_relation) - Update given SQL WHERE statement by spatial extent where clause
- **check_temporal_topology**(self, maps=None, dbif=None) -> 'bool' - Check the temporal topology of all maps of the current space time
- **count_gaps**(self, maps=None, dbif=None) - Count the number of gaps between temporal neighbors
- **count_temporal_relations**(self, maps=None, dbif=None) - Count the temporal relations between the registered maps.
- **count_temporal_types**(self, maps=None, dbif=None) - Return the temporal type of the registered maps as dictionary
- **create_command_string**(self) - Create the command string that was used to create this
- **create_map_register_name**(self) - Create the name of the map register table of this space time
- **delete**(self, dbif=None, execute: 'bool' = True) - Delete a space time dataset from the temporal database
- **get_granularity**(self) - Return the granularity of the space time dataset
- **get_initial_values**(self) - Return the initial values: temporal_type,
- **get_map_register**(self) - Return the name of the map register table
- **get_map_time**(self) - Return the type of the map time, interval, point, mixed or invalid
- **get_metadata_dict**(self) - Build a dictionary from internal metadata storage for JSON output.
- **get_name**(self, semantic_label: 'bool' = True) - Get dataset name including semantic label filter if enabled.
- **get_new_map_instance**(self, ident=None) - Return a new instance of a map which is associated
- **get_registered_maps**(self, columns=None, where=None, order=None, dbif=None, group=None, spatial_extent=None, spatial_relation=None) - Return SQL rows of the selected registered maps.
- **get_registered_maps_as_objects**(self, where=None, order='start_time', dbif=None, spatial_extent=None, spatial_relation=None) - Return all or a subset of the registered maps as ordered object
- **get_registered_maps_as_objects_by_granularity**(self, gran: 'str | None' = None, where: 'str | None' = None, dbif=None) - Return all registered maps as ordered (by start_time) object list
- **get_registered_maps_as_objects_with_gaps**(self, where=None, dbif=None, spatial_extent=None, spatial_relation=None) - Return all or a subset of the registered maps as
- **get_registered_maps_as_objects_with_temporal_topology**(self, where=None, order='start_time', dbif=None, spatial_extent=None, spatial_relation=None) - Return all or a subset of the registered maps as ordered object
- **get_semantic_type**(self) - Return the semantic type of this dataset
- **insert**(self, dbif=None, execute: 'bool' = True) - Insert the space time dataset content into the database from the internal
- **is_map_registered**(self, map_id, dbif=None) - Check if a map is registered in the space time dataset
- **print_history**(self) -> 'None' - Print history information about this class in human readable
- **print_info**(self) -> 'None' - Print information about this class in human readable style
- **print_self**(self) -> 'None' - Print the content of the internal structure to stdout
- **print_shell_info**(self) -> 'None' - Print information about this class in shell style
- **print_spatio_temporal_relationships**(self, maps=None, spatial=None, dbif=None) -> 'None' - Print the spatio-temporal relationships for each map of the space
- **register_map**(self, map, dbif=None) -> 'bool' - Register a map in the space time dataset.
- **rename**(self, ident, dbif=None) -> 'None' - Rename the space time dataset
- **sample_by_dataset**(self, stds, method=None, spatial: 'bool' = False, dbif=None, where=None) - Sample this space time dataset with the temporal topology
- **sample_by_dataset_sql**(self, stds, method=None, spatial: 'bool' = False, dbif=None) - Sample this space time dataset with the temporal topology
- **set_aggregation_type**(self, aggregation_type) -> 'None' - Set the aggregation type of the space time dataset
- **set_granularity**(self, granularity) -> 'None' - Set the granularity
- **set_initial_values**(self, temporal_type, semantic_type=None, title=None, description: 'str | None' = None) -> 'None' - Set the initial values of the space time dataset
- **set_map_register**(self, name) - Set the name of the map register table
- **set_relative_time_unit**(self, unit) -> 'None' - Set the relative time unit which may be of type:
- **shift**(self, gran, dbif=None) -> 'bool' - Temporally shift each registered map with the provided granularity
- **snap**(self, dbif=None) -> 'None' - For each registered map snap the end time to the start time of
- **unregister_map**(self, map, dbif=None, execute: 'bool' = True) - Unregister a map from the space time dataset.
- **update_command_string**(self, dbif=None) -> 'None' - Append the current command string to any existing command string
- **update_from_registered_maps**(self, dbif=None) -> 'None' - This methods updates the modification time, the spatial and

class **CLibrariesInterface**() -> 'None'

Fast and exit-safe interface to GRASS C-libraries functions

Source: `/usr/local/grass87/etc/python/grass/temporal/c_libraries_interface.py:1246`

- **available_mapsets**(self) - Return all available mapsets the user can access as a list of strings
- **fatal_error**(self, mapset=None) - Generate a fatal error in libgis.
- **get_database_name**(self, mapset=None) - Return the temporal database name of a specific mapset
- **get_driver_name**(self, mapset=None) - Return the temporal database driver of a specific mapset
- **get_gisdbase**(self) - Return the gisdatabase
- **get_location**(self) - Return the location
- **get_mapset**(self) - Return the current mapset
- **has_raster3d_timestamp**(self, name, mapset) - Check if a file based 3D raster timestamp exists
- **has_raster_timestamp**(self, name, mapset) - Check if a file based raster timestamp exists
- **has_vector_timestamp**(self, name, mapset, layer=None) - Check if a file based vector timestamp exists
- **raster3d_map_exists**(self, name, mapset) - Check if a 3D raster map exists in the spatial database
- **raster_map_exists**(self, name, mapset) - Check if a raster map exists in the spatial database
- **read_raster3d_history**(self, name, mapset) - Read the 3D raster map history from the file system and store the content
- **read_raster3d_info**(self, name, mapset) - Read the 3D raster map info from the file system and store the content
- **read_raster3d_timestamp**(self, name, mapset) - Read a file based 3D raster timestamp
- **read_raster_full_info**(self, name, mapset) - Read raster info, history and cats using PyGRASS RasterRow
- **read_raster_history**(self, name, mapset) - Read the raster map history from the file system and store the content
- **read_raster_info**(self, name, mapset) - Read the raster map info from the file system and store the content
- **read_raster_semantic_label**(self, name, mapset) - Read a file based raster semantic label
- **read_raster_timestamp**(self, name, mapset) - Read a file based raster timestamp
- **read_vector_full_info**(self, name, mapset) - Read vector info using PyGRASS VectorTopo
- **read_vector_history**(self, name, mapset) - Read the vector map history from the file system and store the content
- **read_vector_info**(self, name, mapset) - Read the vector map info from the file system and store the content
- **read_vector_timestamp**(self, name, mapset, layer=None) - Read a file based vector timestamp
- **remove_raster3d_timestamp**(self, name, mapset) - Remove a file based 3D raster timestamp
- **remove_raster_semantic_label**(self, name, mapset) - Remove a file based raster semantic label
- **remove_raster_timestamp**(self, name, mapset) - Remove a file based raster timestamp
- **remove_vector_timestamp**(self, name, mapset, layer=None) - Remove a file based vector timestamp
- **start_server**(self) -> 'None' - This function must be re-implemented in the subclasses
- **vector_map_exists**(self, name, mapset) - Check if a vector map exists in the spatial database
- **write_raster3d_timestamp**(self, name, mapset, timestring) - Write a file based 3D raster timestamp
- **write_raster_semantic_label**(self, name, mapset, semantic_label) - Write a file based raster semantic label
- **write_raster_timestamp**(self, name, mapset, timestring) - Write a file based raster timestamp
- **write_vector_timestamp**(self, name, mapset, timestring, layer=None) - Write a file based vector timestamp

class **DBConnection**(backend=None, dbstring: 'str | None' = None) -> 'None'

This class represents the database interface connection

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:1325`

- **check_table**(self, table_name: 'str') - Check if a table exists in the temporal database
- **close**(self) -> 'None' - Close the DBMI connection
- **connect**(self, dbstring: 'str | None' = None) -> 'None' - Connect to the DBMI to execute SQL statements
- **execute**(self, statement, args=None) - Execute a SQL statement
- **execute_transaction**(self, statement, mapset=None) - Execute a transactional SQL statement
- **fetchall**(self) - 
- **fetchone**(self) - 
- **is_connected**(self) - 
- **mogrify_sql_statement**(self, content) - Return the SQL statement and arguments as executable SQL string
- **rollback**(self) -> 'None' - Roll back the last transaction. This must be called

class **DatasetBase**(table=None, ident: 'str | None' = None, name: 'str | None' = None, mapset: 'str | None' = None, creator: 'str | None' = None, ctime: 'datetime | None' = None, ttype: 'str | None' = None) -> 'None'

This is the base class for all maps and spacetime datasets storing

Source: `/usr/local/grass87/etc/python/grass/temporal/base.py:586`

- **creator**(property) - property
- **ctime**(property) - property
- **get_creator**(self) -> 'str | None' - Get the creator of the dataset
- **get_ctime**(self) -> 'datetime | None' - Get the creation time of the dataset, datatype is datetime
- **get_id**(self) -> 'str | None' - Convenient method to get the unique identifier (primary key)
- **get_layer**(self) -> 'str | None' - Convenient method to get the layer of the map (part of primary key)
- **get_map_id**(self) -> 'str | None' - Convenient method to get the unique map identifier
- **get_mapset**(self) -> 'str | None' - Get the name of mapset of this dataset
- **get_name**(self) -> 'str | None' - Get the name of the dataset
- **get_readonly**(self) -> 'bool' - Get the readonly flag for this object
- **get_ttype**(self) -> 'str | None' - Get the temporal type of the map
- **id**(property) - property
- **map_id**(property) - property
- **mapset**(property) - property
- **name**(property) - property
- **print_info**(self) -> 'None' - Print information about this class in human readable style
- **print_shell_info**(self) -> 'None' - Print information about this class in shell style
- **readonly**(property) - property
- **set_creator**(self, creator) -> 'None' - Set the creator of the dataset
- **set_ctime**(self, ctime=None) -> 'None' - Set the creation time of the dataset,
- **set_id**(self, ident) -> 'None' - Convenient method to set the unique identifier (primary key)
- **set_layer**(self, layer) -> 'None' - Convenient method to set the layer of the map (part of primary key)
- **set_mapset**(self, mapset) -> 'None' - Set the mapset of the dataset
- **set_name**(self, name) -> 'None' - Set the name of the dataset
- **set_readonly**(self) -> 'None' - Set the readonly flag for this object
- **set_ttype**(self, ttype) -> 'None' - Set the temporal type of the dataset: absolute or relative,
- **ttype**(property) - property

class **DictSQLSerializer**() -> 'None'

(no docstring)

Source: `/usr/local/grass87/etc/python/grass/temporal/base.py:40`

- **clear**(self) -> 'None' - Initialize the internal storage
- **deserialize**(self, row) -> 'None' - Convert the content of the dbmi dictionary like row into the
- **print_self**(self) -> 'None' - Print the content of the internal dictionary to stdout
- **serialize**(self, type, table, where=None) - Convert the internal dictionary into a string of semicolon

class **FatalError**(msg) -> 'None'

Common base class for all non-exit exceptions.

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_algebra.py:754`


class **GlobalTemporalVar**() -> 'None'

This class handles global temporal variable conditional expressions,

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_algebra.py:703`

- **get_type**(self) -> "Literal['global', 'boolean', 'operator', 'timediff'] | None" - 
- **get_type_value**(self) - 

class **RPCDefs**(/, *args, **kwargs)

(no docstring)

Source: `/usr/local/grass87/etc/python/grass/temporal/c_libraries_interface.py:45`


class **Raster3DAbsoluteTime**(ident=None, start_time=None, end_time=None) -> None

This is the absolute time class for all maps and spacetime datasets

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_extent.py:1060`


class **Raster3DBase**(ident=None, name: 'str | None' = None, mapset=None, creator=None, creation_time=None, temporal_type=None) -> 'None'

Time stamped 3D raster map base information class

Source: `/usr/local/grass87/etc/python/grass/temporal/base.py:891`


class **Raster3DDataset**(ident) -> 'None'

Raster3d dataset class

Source: `/usr/local/grass87/etc/python/grass/temporal/space_time_datasets.py:490`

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

class **Raster3DMetadata**(ident=None, datatype=None, cols=None, rows=None, depths=None, number_of_cells=None, nsres=None, ewres=None, tbres=None, min=None, max=None) -> None

This is the raster3d metadata class

Source: `/usr/local/grass87/etc/python/grass/temporal/metadata.py:439`

- **depths**(property) - property
- **get_depths**(self) - Get number of depths
- **get_tbres**(self) - Get top-bottom resolution
- **print_info**(self) -> None - Print information about this class.
- **print_shell_info**(self) -> None - Print information about this class in shell style
- **set_depths**(self, depths) -> None - Set the number of depths
- **set_tbres**(self, tbres) -> None - Set the top-bottom resolution
- **tbres**(property) - property

class **Raster3DRelativeTime**(ident=None, start_time=None, end_time=None, unit=None) -> None

This is the relative time class for all maps and space time datasets

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_extent.py:1336`


class **Raster3DSTDSRegister**(ident=None, registered_stds=None) -> 'None'

Time stamped 3D raster map base information class

Source: `/usr/local/grass87/etc/python/grass/temporal/base.py:1229`


class **Raster3DSpatialExtent**(ident=None, north=None, south=None, east=None, west=None, top=None, bottom=None) -> None

This is the spatial extent base class for all maps and space time datasets

Source: `/usr/local/grass87/etc/python/grass/temporal/spatial_extent.py:1966`


class **RasterAbsoluteTime**(ident=None, start_time=None, end_time=None) -> None

This is the absolute time class for all maps and spacetime datasets

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_extent.py:1053`


class **RasterBase**(ident=None, name: 'str | None' = None, mapset=None, creator=None, creation_time=None, temporal_type=None) -> 'None'

Time stamped raster map base information class

Source: `/usr/local/grass87/etc/python/grass/temporal/base.py:867`


class **RasterDataset**(ident) -> 'None'

Raster dataset class

Source: `/usr/local/grass87/etc/python/grass/temporal/space_time_datasets.py:67`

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

class **RasterMetadata**(ident=None, datatype=None, cols=None, rows=None, number_of_cells=None, nsres=None, ewres=None, min=None, max=None, semantic_label=None) -> None

This is the raster metadata class

Source: `/usr/local/grass87/etc/python/grass/temporal/metadata.py:313`

- **get_semantic_label**(self) - Get the semantic label identifier
- **print_info**(self) -> None - Print information about this class.
- **print_shell_info**(self) -> None - Print information about this class in shell style
- **semantic_label**(property) - property
- **set_semantic_label**(self, semantic_label) -> None - Set the semantic label identifier

class **RasterMetadataBase**(table=None, ident=None, datatype=None, cols=None, rows=None, number_of_cells=None, nsres=None, ewres=None, min=None, max=None) -> None

This is the metadata base class for time stamped raster and raster3d maps

Source: `/usr/local/grass87/etc/python/grass/temporal/metadata.py:34`

- **_print_info_body**(self, shell: bool = False) -> None - Print information about this class (body part).
- **_print_info_head**(self, shell: bool = False) -> None - Print information about this class (head part).
- **cols**(property) - property
- **datatype**(property) - property
- **ewres**(property) - property
- **get_cols**(self) - Get number of cols
- **get_datatype**(self) - Get the map type
- **get_ewres**(self) - Get east-west resolution
- **get_id**(self) - Convenient method to get the unique identifier (primary key)
- **get_max**(self) - Get the maximum cell value
- **get_min**(self) - Get the minimum cell value
- **get_nsres**(self) - Get the north-south resolution
- **get_number_of_cells**(self) - Get number of cells
- **get_rows**(self) - Get number of rows
- **max**(property) - property
- **min**(property) - property
- **nsres**(property) - property
- **number_of_cells**(property) - property
- **print_info**(self) -> None - Print information about this class in human readable style
- **print_shell_info**(self) -> None - Print information about this class in shell style
- **rows**(property) - property
- **set_cols**(self, cols) -> None - Set the number of cols
- **set_datatype**(self, datatype) -> None - Set the datatype
- **set_ewres**(self, ewres) -> None - Set the east-west resolution
- **set_id**(self, ident) -> None - Convenient method to set the unique identifier (primary key)
- **set_max**(self, max) -> None - Set the maximum raster value
- **set_min**(self, min) -> None - Set the minimum raster value
- **set_nsres**(self, nsres) -> None - Set the north-south resolution
- **set_number_of_cells**(self, number_of_cells) -> None - Set the number of cells
- **set_rows**(self, rows) -> None - Set the number of rows

class **RasterRelativeTime**(ident=None, start_time=None, end_time=None, unit=None) -> None

This is the relative time class for all maps and space time datasets

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_extent.py:1329`


class **RasterSTDSRegister**(ident=None, registered_stds=None) -> 'None'

Time stamped raster map base information class

Source: `/usr/local/grass87/etc/python/grass/temporal/base.py:1220`


class **RasterSpatialExtent**(ident=None, north=None, south=None, east=None, west=None, top=None, bottom=None) -> None

This is the spatial extent base class for all maps and space time datasets

Source: `/usr/local/grass87/etc/python/grass/temporal/spatial_extent.py:1950`


class **RelativeTemporalExtent**(table=None, ident=None, start_time=None, end_time=None, unit=None) -> None

This is the relative time class for all maps and space time datasets

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_extent.py:1226`

- **get_unit**(self) - Get the unit of the relative time
- **print_info**(self) -> None - Print information about this class in human readable style
- **print_shell_info**(self) -> None - Print information about this class in shell style
- **set_unit**(self, unit) -> None - Set the unit of the relative time. Valid units are:
- **temporal_relation**(self, map) - Returns the temporal relation between temporal objects
- **unit**(property) - property

class **SQLDatabaseInterface**(table=None, ident=None) -> 'None'

This class represents the SQL database interface

Source: `/usr/local/grass87/etc/python/grass/temporal/base.py:199`

- **delete**(self, dbif=None) -> 'None' - Delete the entry of this object from the temporal database
- **get_delete_statement**(self) - Return the delete string
- **get_insert_statement**(self) - Return the sql statement and the argument
- **get_insert_statement_mogrified**(self, dbif=None) - Return the insert statement as mogrified string
- **get_is_in_db_statement**(self) - Return the selection string that checks if this object is registered in the
- **get_select_statement**(self) - Return the sql statement and the argument list in
- **get_select_statement_mogrified**(self, dbif=None) - Return the select statement as mogrified string
- **get_table_name**(self) - Return the name of the table in which the internal
- **get_update_all_statement**(self, ident=None) - Return the sql statement and the argument
- **get_update_all_statement_mogrified**(self, dbif=None, ident=None) - Return the update all statement as mogrified string
- **get_update_statement**(self, ident=None) - Return the sql statement and the argument list
- **get_update_statement_mogrified**(self, dbif=None, ident=None) - Return the update statement as mogrified string
- **insert**(self, dbif=None) -> 'None' - Serialize the content of this object and store it in the temporal
- **is_in_db**(self, dbif=None, mapset=None) -> 'bool' - Check if this object is present in the temporal database
- **select**(self, dbif=None, mapset=None) -> 'bool' - Select the content from the temporal database and store it
- **update**(self, dbif=None, ident=None) -> 'None' - Serialize the content of this object and update it in the temporal
- **update_all**(self, dbif=None, ident=None) -> 'None' - Serialize the content of this object, including None objects,

class **SQLDatabaseInterfaceConnection**(mapsets: 'str | None' = None) -> 'None'

(no docstring)

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:1105`

- **_create_mapset_error_message**(self, mapset) -> 'str' - 
- **add_mapset**(self, mapset) - Ensure the temporal database of the given mapset is part of this
- **check_table**(self, table_name: 'str', mapset=None) - Check if a table exists in the temporal database
- **close**(self) -> 'None' - Close the DBMI connection
- **connect**(self) -> 'None' - Connect to the DBMI to execute SQL statements
- **execute**(self, statement, args=None, mapset=None) - :param mapset: The mapset of the abstract dataset or temporal
- **execute_transaction**(self, statement, mapset=None) - Execute a transactional SQL statement
- **fetchall**(self, mapset=None) - 
- **fetchone**(self, mapset=None) - 
- **get_dbmi**(self, mapset=None) - 
- **is_connected**(self) - 
- **mogrify_sql_statement**(self, content, mapset=None) - Return the SQL statement and arguments as executable SQL string
- **rollback**(self, mapset=None) -> 'None' - Roll back the last transaction. This must be called

class **STDSAbsoluteTime**(table=None, ident=None, start_time=None, end_time=None, granularity=None, map_time=None) -> None

This class implements the absolute time extent for space time dataset

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_extent.py:1077`

- **get_granularity**(self) - Get the granularity of the space time dataset
- **get_map_time**(self) - Get the type of the map time
- **granularity**(property) - property
- **map_time**(property) - property
- **print_info**(self) -> None - Print information about this class in human readable style
- **print_shell_info**(self) -> None - Print information about this class in shell style
- **set_granularity**(self, granularity) -> None - Set the granularity of the space time dataset
- **set_map_time**(self, map_time) -> None - Set the type of the map time

class **STDSBase**(table=None, ident=None, name: 'str | None' = None, mapset=None, semantic_type=None, creator=None, ctime=None, ttype=None, mtime=None) -> 'None'

Base class for space time datasets

Source: `/usr/local/grass87/etc/python/grass/temporal/base.py:955`

- **get_mtime**(self) - Get the modification time of the space time dataset, datatype is
- **get_semantic_type**(self) - Get the semantic type of the space time dataset
- **print_info**(self) -> 'None' - Print information about this class in human readable style
- **print_shell_info**(self) -> 'None' - Print information about this class in shell style
- **semantic_type**(property) - property
- **set_mtime**(self, mtime=None) -> 'None' - Set the modification time of the space time dataset, if nothing set
- **set_semantic_type**(self, semantic_type) -> 'None' - Set the semantic type of the space time dataset

class **STDSMetadataBase**(table=None, ident=None, title=None, description=None, command=None) -> None

This is the space time dataset metadata base class for

Source: `/usr/local/grass87/etc/python/grass/temporal/metadata.py:962`

- **_print_info_body**(self, shell: bool = False) -> None - Print information about this class (body part).
- **_print_info_head**(self, shell: bool = False) -> None - Print information about this class (head part).
- **_print_info_tail**(self, shell: bool = False) -> None - Print information about this class (tail part).
- **description**(property) - property
- **get_command**(self) - Get command
- **get_description**(self) - Get description
- **get_id**(self) - Convenient method to get the unique identifier (primary key)
- **get_number_of_maps**(self) - Get the number of registered maps,
- **get_title**(self) - Get the title
- **id**(property) - property
- **number_of_maps**(property) - property
- **print_history**(self) -> None - Print history information about this class in human readable
- **print_info**(self) -> None - Print information about this class in human readable style
- **print_shell_info**(self) -> None - Print information about this class in shell style
- **set_command**(self, command) -> None - Set the number of cols
- **set_description**(self, description) -> None - Set the number of cols
- **set_id**(self, ident) -> None - Convenient method to set the unique identifier (primary key)
- **set_title**(self, title) -> None - Set the title
- **title**(property) - property

class **STDSRasterMetadataBase**(table=None, ident=None, title=None, description=None, aggregation_type=None) -> None

This is the space time dataset metadata base

Source: `/usr/local/grass87/etc/python/grass/temporal/metadata.py:1159`

- **_print_info_body**(self, shell: bool = False) -> None - Print information about this class (body part).
- **aggregation_type**(property) - property
- **ewres_max**(property) - property
- **ewres_min**(property) - property
- **get_aggregation_type**(self) - Get the aggregation type of the dataset (mean, min, max, ...)
- **get_ewres_max**(self) - Get the maximal east-west resolution of all registered maps,
- **get_ewres_min**(self) - Get the minimal east-west resolution of all registered maps,
- **get_max_max**(self) - Get the maximal maximum of all registered maps,
- **get_max_min**(self) - Get the minimal maximum of all registered maps,
- **get_min_max**(self) - Get the maximal minimum of all registered maps,
- **get_min_min**(self) - Get the minimal minimum of all registered maps,
- **get_nsres_max**(self) - Get the maximal north-south resolution of all registered maps,
- **get_nsres_min**(self) - Get the minimal north-south resolution of all registered maps,
- **max_max**(property) - property
- **max_min**(property) - property
- **min_max**(property) - property
- **min_min**(property) - property
- **nsres_max**(property) - property
- **nsres_min**(property) - property
- **set_aggregation_type**(self, aggregation_type) -> None - Set the aggregation type of the dataset (mean, min, max, ...)

class **STDSRelativeTime**(table=None, ident=None, start_time=None, end_time=None, unit=None, granularity=None, map_time=None) -> None

This is the relative time class for all maps and space time datasets

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_extent.py:1353`

- **get_granularity**(self) - Get the granularity of the space time dataset
- **get_map_time**(self) - Get the type of the map time
- **granularity**(property) - property
- **map_time**(property) - property
- **print_info**(self) -> None - Print information about this class in human readable style
- **print_shell_info**(self) -> None - Print information about this class in shell style
- **set_granularity**(self, granularity) -> None - Set the granularity of the space time dataset
- **set_map_time**(self, map_time) -> None - Set the type of the map time

class **STR3DSAbsoluteTime**(ident=None, start_time=None, end_time=None, granularity=None) -> None

This class implements the absolute time extent for space time dataset

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_extent.py:1205`


class **STR3DSBase**(ident=None, name: 'str | None' = None, mapset=None, semantic_type=None, creator=None, ctime=None, ttype=None) -> 'None'

Space time 3D raster dataset base information class

Source: `/usr/local/grass87/etc/python/grass/temporal/base.py:1089`


class **STR3DSMetadata**(ident=None, raster3d_register=None, title=None, description=None) -> None

This is the space time 3D raster metadata class

Source: `/usr/local/grass87/etc/python/grass/temporal/metadata.py:1578`

- **_print_info_body**(self, shell: bool = False) -> None - Print information about this class (body part).
- **get_raster3d_register**(self) - Get the raster3d map register table name
- **get_tbres_max**(self) - Get the maximal top-bottom resolution of all registered maps,
- **get_tbres_min**(self) - Get the minimal top-bottom resolution of all registered maps,
- **print_info**(self) -> None - Print information about this class in human readable style
- **print_shell_info**(self) -> None - Print information about this class in shell style
- **raster3d_register**(property) - property
- **set_raster3d_register**(self, raster3d_register) -> None - Set the raster map register table name
- **tbres_max**(property) - property
- **tbres_min**(property) - property

class **STR3DSRelativeTime**(ident=None, start_time=None, end_time=None, unit=None, granularity=None, map_time=None) -> None

This is the relative time class for all maps and space time datasets

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_extent.py:1499`


class **STR3DSSpatialExtent**(ident=None, north=None, south=None, east=None, west=None, top=None, bottom=None) -> None

This is the spatial extent base class for all maps and space time datasets

Source: `/usr/local/grass87/etc/python/grass/temporal/spatial_extent.py:2022`


class **STRDSAbsoluteTime**(ident=None, start_time=None, end_time=None, granularity=None) -> None

This class implements the absolute time extent for space time dataset

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_extent.py:1196`


class **STRDSBase**(ident=None, name: 'str | None' = None, mapset=None, semantic_type=None, creator=None, ctime=None, ttype=None) -> 'None'

Space time raster dataset base information class

Source: `/usr/local/grass87/etc/python/grass/temporal/base.py:1063`


class **STRDSMetadata**(ident=None, raster_register=None, title=None, description=None) -> None

This is the raster metadata class

Source: `/usr/local/grass87/etc/python/grass/temporal/metadata.py:1383`

- **_print_info_body**(self, shell: bool = False) -> None - Print information about this class (body part).
- **get_number_of_semantic_labels**(self) - Get the number of registered semantic labels
- **get_raster_register**(self) - Get the raster map register table name
- **get_semantic_labels**(self) - Get the distinct semantic labels of registered maps
- **number_of_semantic_labels**(property) - property
- **print_info**(self) -> None - Print information about this class in human readable style
- **print_shell_info**(self) -> None - Print information about this class in shell style
- **raster_register**(property) - property
- **semantic_labels**(property) - property
- **set_raster_register**(self, raster_register) -> None - Set the raster map register table name

class **STRDSRelativeTime**(ident=None, start_time=None, end_time=None, unit=None, granularity=None, map_time=None) -> None

This is the relative time class for all maps and space time datasets

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_extent.py:1477`


class **STRDSSpatialExtent**(ident=None, north=None, south=None, east=None, west=None, top=None, bottom=None) -> None

This is the spatial extent base class for all maps and space time datasets

Source: `/usr/local/grass87/etc/python/grass/temporal/spatial_extent.py:2006`


class **STVDSAbsoluteTime**(ident=None, start_time=None, end_time=None, granularity=None) -> None

This class implements the absolute time extent for space time dataset

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_extent.py:1214`


class **STVDSBase**(ident=None, name: 'str | None' = None, mapset=None, semantic_type=None, creator=None, ctime=None, ttype=None) -> 'None'

Space time vector dataset base information class

Source: `/usr/local/grass87/etc/python/grass/temporal/base.py:1115`


class **STVDSMetadata**(ident=None, vector_register=None, title=None, description=None) -> None

This is the space time vector dataset metadata class

Source: `/usr/local/grass87/etc/python/grass/temporal/metadata.py:1734`

- **_print_info_body**(self, shell: bool = False) -> None - Print information about this class (body part).
- **get_number_of_areas**(self) - Get the number of areas of all registered maps,
- **get_number_of_boundaries**(self) - Get the number of boundaries of all registered maps,
- **get_number_of_centroids**(self) - Get the number of centroids of all registered maps,
- **get_number_of_faces**(self) - Get the number of faces of all registered maps,
- **get_number_of_holes**(self) - Get the number of holes of all registered maps,
- **get_number_of_islands**(self) - Get the number of islands of all registered maps,
- **get_number_of_kernels**(self) - Get the number of kernels of all registered maps,
- **get_number_of_lines**(self) - Get the number of lines of all registered maps,
- **get_number_of_nodes**(self) - Get the number of nodes of all registered maps,
- **get_number_of_points**(self) - Get the number of points of all registered maps,
- **get_number_of_primitives**(self) - Get the number of primitives of all registered maps,
- **get_number_of_volumes**(self) - Get the number of volumes of all registered maps,
- **get_vector_register**(self) - Get the vector map register table name
- **number_of_areas**(property) - property
- **number_of_boundaries**(property) - property
- **number_of_centroids**(property) - property
- **number_of_faces**(property) - property
- **number_of_holes**(property) - property
- **number_of_islands**(property) - property
- **number_of_kernels**(property) - property
- **number_of_lines**(property) - property
- **number_of_nodes**(property) - property
- **number_of_points**(property) - property
- **number_of_primitives**(property) - property
- **number_of_volumes**(property) - property
- **print_info**(self) -> None - Print information about this class in human readable style
- **print_shell_info**(self) -> None - Print information about this class in shell style
- **set_vector_register**(self, vector_register) -> None - Set the vector map register table name
- **vector_register**(property) - property

class **STVDSRelativeTime**(ident=None, start_time=None, end_time=None, unit=None, granularity=None, map_time=None) -> None

This is the relative time class for all maps and space time datasets

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_extent.py:1521`


class **STVDSSpatialExtent**(ident=None, north=None, south=None, east=None, west=None, top=None, bottom=None) -> None

This is the spatial extent base class for all maps and space time datasets

Source: `/usr/local/grass87/etc/python/grass/temporal/spatial_extent.py:2038`


class **SpaceTimeRaster3DDataset**(ident) -> 'None'

Space time raster3d dataset class

Source: `/usr/local/grass87/etc/python/grass/temporal/space_time_datasets.py:1334`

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

Source: `/usr/local/grass87/etc/python/grass/temporal/space_time_datasets.py:1218`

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

Source: `/usr/local/grass87/etc/python/grass/temporal/space_time_datasets.py:1455`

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

class **SpatialExtent**(table=None, ident=None, north=None, south=None, east=None, west=None, top=None, bottom=None, proj='XY') -> None

This is the spatial extent base class for all maps and space time datasets

Source: `/usr/local/grass87/etc/python/grass/temporal/spatial_extent.py:76`

- **bottom**(property) - property
- **contain**(self, extent) - Return True if this extent (A) contains the provided spatial
- **contain_2d**(self, extent) - Return True if this extent (A) contains the provided spatial
- **cover**(self, extent) -> bool - Return True if this extent covers the provided spatial
- **cover_2d**(self, extent) -> bool - Return True if this extent (A) covers the provided spatial
- **covered**(self, extent) - Return True if this extent is covered by the provided spatial
- **covered_2d**(self, extent) - Return True if this extent is covered by the provided spatial
- **disjoint**(self, extent) -> bool - Return True if this extent is disjoint with the provided spatial
- **disjoint_2d**(self, extent) -> bool - Return True if this extent (A) is disjoint with the provided spatial
- **disjoint_union**(self, extent) - Return the three dimensional union as spatial_extent .
- **disjoint_union_2d**(self, extent) - Return the two dimensional union as spatial_extent.
- **east**(property) - property
- **equivalent**(self, extent) -> bool - Return True if this extent (A) is equal to the provided spatial
- **equivalent_2d**(self, extent) -> bool - Return True if this extent (A) is equal to the provided spatial
- **get_area**(self) - Compute the area of the extent, extent in z direction is ignored
- **get_bottom**(self) - Get the bottom edge of the map
- **get_east**(self) - Get the eastern edge of the map
- **get_id**(self) - Convenient method to get the unique identifier (primary key)
- **get_north**(self) - Get the northern edge of the map
- **get_projection**(self) - Get the projection of the spatial extent
- **get_south**(self) - Get the southern edge of the map
- **get_spatial_extent_as_tuple**(self) - Return a tuple (north, south, east, west, top, bottom)
- **get_spatial_extent_as_tuple_2d**(self) - Return a tuple (north, south, east, west,) of the 2d spatial extent
- **get_top**(self) - Get the top edge of the map
- **get_volume**(self) - Compute the volume of the extent, in case z is zero
- **get_west**(self) - Get the western edge of the map
- **id**(property) - property
- **intersect**(self, extent) - Return the three dimensional intersection as spatial_extent
- **intersect_2d**(self, extent) - Return the two dimensional intersection as spatial_extent
- **is_in**(self, extent) -> bool - Return True if this extent (A) is located in the provided spatial
- **is_in_2d**(self, extent) -> bool - Return True if this extent (A) is located in the provided spatial
- **meet**(self, extent) -> bool - Return True if this extent meets with the provided spatial
- **meet_2d**(self, extent) -> bool - Return True if this extent (A) meets with the provided spatial
- **north**(property) - property
- **overlap**(self, extent) -> bool - Return True if this extent overlaps with the provided spatial
- **overlap_2d**(self, extent) -> bool - Return True if this extent (A) overlaps with the provided spatial
- **overlapping**(self, extent) -> bool - Return True if this (A) and the provided spatial
- **overlapping_2d**(self, extent) -> bool - Return True if this (A) and the provided spatial extent (B) overlaps
- **print_info**(self) -> None - Print information about this class in human readable style
- **print_shell_info**(self) -> None - Print information about this class in shell style
- **set_bottom**(self, bottom) -> None - Set the bottom edge of the map
- **set_east**(self, east) -> None - Set the eastern edge of the map
- **set_id**(self, ident) -> None - Convenient method to set the unique identifier (primary key)
- **set_north**(self, north) -> None - Set the northern edge of the map
- **set_projection**(self, proj) -> None - Set the projection of the spatial extent it should be XY or LL.
- **set_south**(self, south) -> None - Set the southern edge of the map
- **set_spatial_extent**(self, spatial_extent) -> None - Set the three dimensional spatial extent
- **set_spatial_extent_2d**(self, spatial_extent) -> None - Set the three dimensional spatial extent
- **set_spatial_extent_from_values**(self, north, south, east, west, top, bottom) -> None - Set the three dimensional spatial extent
- **set_spatial_extent_from_values_2d**(self, north, south, east, west) -> None - Set the two dimensional spatial extent from values
- **set_top**(self, top) -> None - Set the top edge of the map
- **set_west**(self, west) -> None - Set the western edge of the map
- **south**(property) - property
- **spatial_relation**(self, extent) -> Literal['equivalent', 'contain', 'in', 'cover', 'covered', 'overlap', 'meet', 'disjoint', 'unknown'] - Returns the two dimensional spatial relation between this
- **spatial_relation_2d**(self, extent) -> Literal['equivalent', 'contain', 'in', 'cover', 'covered', 'overlap', 'meet', 'disjoint', 'unknown'] - Returns the two dimensional spatial relation between this
- **top**(property) - property
- **union**(self, extent) - Return the three dimensional union as spatial_extent
- **union_2d**(self, extent) - Return the two dimensional union as spatial_extent
- **west**(property) - property

class **SpatialTopologyDatasetConnector**() -> None

This class implements a spatial topology access structure to connect

Source: `/usr/local/grass87/etc/python/grass/temporal/spatial_topology_dataset_connector.py:18`

- **_generate_map_list_string**(self, map_list, line_wrap: bool = True) - 
- **append_contain**(self, map) -> None - Append a map that this map spatially contains
- **append_cover**(self, map) -> None - Append a map that spatially cover this map
- **append_covered**(self, map) -> None - Append a map that is spatially covered by this map
- **append_equivalent**(self, map) -> None - Append a map with equivalent spatial extent as this map
- **append_in**(self, map) -> None - Append a map that this is spatial in this map
- **append_meet**(self, map) -> None - Append a map that spatially meet with this map
- **append_overlap**(self, map) -> None - Append a map that this spatial overlap with this map
- **contain**(property) - property
- **cover**(property) - property
- **covered**(property) - property
- **equivalent**(property) - property
- **get_contain**(self) - Return a list of map objects that this map contains
- **get_cover**(self) - Return a list of map objects that spatially cover this map
- **get_covered**(self) - Return a list of map objects that are spatially covered by this map
- **get_equivalent**(self) - Return a list of map objects with equivalent spatial extent as this map
- **get_in**(self) - Return a list of map objects that are spatial in this map
- **get_meet**(self) - Return a list of map objects that spatially meet with this map
- **get_number_of_spatial_relations**(self) - Return a dictionary in which the keys are the relation names and the value
- **get_overlap**(self) - Return a list of map objects that this map spatial overlap with
- **get_spatial_relations**(self) - Return the dictionary of spatial relationships
- **in_**(property) - property
- **is_spatial_topology_build**(self) - Check if the temporal topology was build
- **meet**(property) - property
- **overlap**(property) - property
- **print_spatial_topology_info**(self) -> None - Print information about this class in human readable style
- **print_spatial_topology_shell_info**(self) -> None - Print information about this class in shell style
- **reset_spatial_topology**(self) -> None - Reset any information about temporal topology
- **set_spatial_topology_build_false**(self) -> None - Same as name
- **set_spatial_topology_build_true**(self) -> None - Same as name

class **SpatioTemporalTopologyBuilder**() -> None

This class is designed to build the spatio-temporal topology

Source: `/usr/local/grass87/etc/python/grass/temporal/spatio_temporal_relationships.py:30`

- **_build_internal_iteratable**(self, maps, spatial) -> None - Build an iterable temporal topology structure for all maps in
- **_build_iteratable**(self, maps, spatial) -> None - Build an iterable temporal topology structure for
- **_build_rtree**(self, maps, spatial=None) - Build and return the 1-4 dimensional R*-Tree
- **_detect_first**(self) -> None - 
- **_insert**(self, t) -> None - 
- **_map_to_rect**(self, tree, map_, spatial=None) - Use the spatio-temporal extent of a map to create and
- **_reset**(self) -> None - 
- **_set_first**(self, first) -> None - 
- **build**(self, mapsA, mapsB=None, spatial=None) -> None - Build the spatio-temporal topology structure between
- **get_first**(self) - Return the first map with the earliest start time

class **TemporalAlgebraLexer**(/, *args, **kwargs)

Lexical analyzer for the GRASS temporal algebra

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_algebra.py:479`

- **build**(self, **kwargs) -> 'None' - 
- **t_DATE**(self, t) - "\d\d\d\d-(0[1-9]|1[012])-(0[1-9]|[12][0-9]|3[01])"
- **t_DATETIME**(self, t) - "\d\d\d\d-(0[1-9]|1[012])-(0[1-9]|[12][0-9]|3[01])[ T](0[0-9]|1(0-9)|2[0-4]):(0[0-9]|[1-5][0-9]|60):(0[0-9]|[1-5][0-9]|60)"
- **t_FLOAT**(self, t) - -?\d+\.\d*(e-?\d+)?
- **t_INT**(self, t) - -?\d+
- **t_LIST**(self, t) - [\[][.]*[\]]
- **t_NAME**(self, t) - [a-zA-Z_][a-zA-Z_0-9\@]*
- **t_TIME**(self, t) - "(0[0-9]|1[0-9]|2[0-4]):(0[0-9]|[1-5][0-9]|60):(0[0-9]|[1-5][0-9]|60)"
- **t_error**(self, t) - 
- **t_newline**(self, t) -> 'None' - \n+
- **temporal_symbol**(self, t) - 
- **test**(self, data) -> 'None' - 

class **TemporalAlgebraParser**(pid: 'int | None' = None, run: 'bool' = True, debug: 'bool' = False, spatial: 'bool' = False, register_null: 'bool' = False, dry_run: 'bool' = False, nprocs: 'int' = 1, time_suffix=None) -> 'None'

The temporal algebra class

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_algebra.py:762`

- **_check_spatial_topology_entries**(self, spatial_topo_list, spatial_relations) - Check the spatial topology entries in the spatial relation list
- **_check_spatial_topology_relation**(self, spatial_topo_list, map_a, map_b) - Check if map_b has one of the spatial topological relations to map_a that is
- **_check_topology**(self, topolist) - Check the topology definitions of the expression
- **_remove_maps**(self, namelist, map_type) -> 'None' - Remove maps of specific type
- **assign_bool_value**(self, map_i, temporal_topo_list=['EQUAL'], spatial_topo_list=[]) -> 'bool' - Function to assign boolean map value based on the map_values from the
- **build_condition_list**(self, tvarexpr, thenlist, topolist=['EQUAL']) - This function evaluates temporal variable expressions of a conditional
- **build_spatio_temporal_topology_list**(self, maplistA, maplistB=None, topolist=['EQUAL'], assign_val: 'bool' = False, count_map: 'bool' = False, compare_bool: 'bool' = False, compop=None, aggregate=None) - Build spatio-temporal topology for two space time data sets, copy map objects
- **check_stds**(self, input, clear: 'bool' = False, stds_type=None, check_type: 'bool' = True) - Check if input space time dataset exist in database and return its map list.
- **compare_bool_value**(self, map_i, compop, aggregate, temporal_topo_list=['EQUAL'], spatial_topo_list=[]) - Function to evaluate two map lists with boolean values by boolean
- **compare_values**(self, left, comp, right) - Compare two values with the given comparison operator.
- **eval_condition_list**(self, maplist, inverse: 'bool' = False) - This function evaluates conditional values of a map list.
- **eval_datetime_str**(self, tfuncval, comp, value) - Compare two values with the given comparison operator.
- **eval_global_var**(self, gvar, maplist) - This function evaluates a global variable expression for a map list.
- **eval_map_list**(self, maplist, thenlist, topolist=['EQUAL']) - This function transfers boolean values from temporal expression
- **eval_toperator**(self, operator, optype='relation') - This function evaluates a string containing temporal operations.
- **generate_map_name**(self) - Generate an unique  map name and register it in the objects map list
- **generate_new_map**(self, base_map, bool_op='and', copy: 'bool' = True, rename: 'bool' = True, remove: 'bool' = False) - Generate a new map using the spatio-temporal extent of the base map
- **get_temporal_func_dict**(self, map) - This function creates a dictionary containing temporal functions for a
- **overlay_map_extent**(self, mapA, mapB, bool_op=None, temp_op='l', copy: 'bool' = False) - Compute the spatio-temporal extent of two topological related maps
- **p_compare_op**(self, t) -> 'None' - comp_op : CEQUALS
- **p_error**(self, t) - 
- **p_expr_condition_elif**(self, t) -> 'None' - expr : IF LPAREN t_var_expr COMMA stds COMMA stds RPAREN
- **p_expr_condition_elif_relation**(self, t) -> 'None' - expr : IF LPAREN T_REL_OPERATOR COMMA t_var_expr COMMA stds COMMA stds RPAREN
- **p_expr_condition_if**(self, t) -> 'None' - expr : IF LPAREN t_var_expr COMMA stds RPAREN
- **p_expr_condition_if_relation**(self, t) -> 'None' - expr : IF LPAREN T_REL_OPERATOR COMMA t_var_expr COMMA stds RPAREN
- **p_expr_str3ds_function**(self, t) -> 'None' - expr : STR3DS LPAREN stds RPAREN
- **p_expr_strds_function**(self, t) -> 'None' - expr : STRDS LPAREN stds RPAREN
- **p_expr_stvds_function**(self, t) -> 'None' - expr : STVDS LPAREN stds RPAREN
- **p_expr_t_buff**(self, t) -> 'None' - expr : BUFF_T LPAREN stds COMMA QUOTE  number NAME QUOTE RPAREN
- **p_expr_t_not_select**(self, t) -> 'None' - expr : stds T_NOT_SELECT stds
- **p_expr_t_select**(self, t) -> 'None' - expr : stds T_SELECT stds
- **p_expr_t_select_operator**(self, t) -> 'None' - expr : stds T_SELECT_OPERATOR stds
- **p_expr_t_shift**(self, t) -> 'None' - expr : TSHIFT LPAREN stds COMMA QUOTE  number NAME QUOTE RPAREN
- **p_expr_t_snap**(self, t) -> 'None' - expr : TSNAP LPAREN stds RPAREN
- **p_expr_time_const**(self, t) -> 'None' - expr : t_var LPAREN NAME COMMA INT RPAREN
- **p_expr_tmap_function**(self, t) - expr : TMAP LPAREN stds RPAREN
- **p_expr_tmerge_function**(self, t) - expr : MERGE LPAREN stds COMMA stds RPAREN
- **p_number**(self, t) -> 'None' - number : INT
- **p_paren_expr**(self, t) -> 'None' - expr : LPAREN expr RPAREN
- **p_statement_assign**(self, t) -> 'None' - statement : stds EQUALS expr
- **p_stds_1**(self, t) -> 'None' - stds : NAME
- **p_t_hash**(self, t) -> 'None' - t_hash_var : stds HASH stds
- **p_t_hash2**(self, t) -> 'None' - t_hash_var : stds T_HASH_OPERATOR stds
- **p_t_hash_paren**(self, t) -> 'None' - t_hash_var : LPAREN t_hash_var RPAREN
- **p_t_td_var**(self, t) -> 'None' - t_td_var : TD LPAREN stds RPAREN
- **p_t_time_var**(self, t) -> 'None' - t_var : START_DOY
- **p_t_var_expr_comp**(self, t) -> 'None' - t_var_expr : t_var_expr AND AND t_var_expr
- **p_t_var_expr_comp_op**(self, t) -> 'None' - t_var_expr : t_var_expr T_COMP_OPERATOR t_var_expr
- **p_t_var_expr_number**(self, t) -> 'None' - t_var_expr : t_var LPAREN stds RPAREN comp_op number
- **p_t_var_expr_td_hash**(self, t) -> 'None' - t_var_expr : t_td_var   comp_op number
- **p_t_var_expr_time**(self, t) -> 'None' - t_var_expr : START_TIME     LPAREN stds RPAREN comp_op TIME
- **parse**(self, expression, stdstype='strds', maptype='rast', mapclass=<class 'grass.temporal.space_time_datasets.RasterDataset'>, basename=None, overwrite: 'bool' = False) - Parse the algebra expression and run the computation
- **perform_temporal_selection**(self, maplistA, maplistB, topolist=['EQUAL'], inverse: 'bool' = False, assign_val: 'bool' = False) - This function performs temporal selection operation.
- **remove_maps**(self) -> 'None' - Removes empty or intermediate maps of different type.
- **set_granularity**(self, maplistA, maplistB, toperator='l', topolist=['EQUAL']) - This function sets the temporal extends of a list of maps based on
- **set_temporal_extent_list**(self, maplist, topolist=['EQUAL'], temporal='l') - Change temporal extent of map list based on temporal relations to
- **setup_common_granularity**(self, expression, stdstype='strds', lexer=None) -> 'bool' - Configure the temporal algebra to use the common granularity of all

class **TemporalExtent**(table=None, ident=None, start_time=None, end_time=None) -> None

This is the abstract time base class for relative and absolute time

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_extent.py:26`

- **adjacent**(self, extent) -> bool - Return True if this temporal extent (A) is a meeting neighbor the
- **after**(self, extent) -> bool - Return True if this temporal extent (A) is located after the
- **before**(self, extent) - Return True if this temporal extent (A) is located before the
- **contains**(self, extent) -> bool - Return True if this temporal extent (A) contains the provided
- **disjoint_union**(self, extent) - Creates a disjoint union with this temporal extent and the provided one.
- **during**(self, extent) -> bool - Return True if this temporal extent (A) is located during the provided
- **end_time**(property) - property
- **equal**(self, extent) -> bool - Return True if this temporal extent (A) is equal to the provided
- **finished**(self, extent) -> bool - Return True if this temporal extent (A) starts before the start of
- **finishes**(self, extent) -> bool - Return True if this temporal extent (A) starts after the start of
- **follows**(self, extent) -> bool - Return True if this temporal extent (A) follows the
- **get_end_time**(self) - Get the valid end time of the extent
- **get_id**(self) - Convenient method to get the unique identifier (primary key)
- **get_start_time**(self) - Get the valid start time of the extent
- **id**(property) - property
- **intersect**(self, extent) - Intersect this temporal extent with the provided temporal extent and
- **overlapped**(self, extent) -> bool - Return True if this temporal extent (A) is overlapped by the
- **overlaps**(self, extent) -> bool - Return True if this temporal extent (A) overlaps the provided
- **precedes**(self, extent) -> bool - Return True if this temporal extent (A) precedes the provided
- **print_info**(self) -> None - Print information about this class in human readable style
- **print_shell_info**(self) -> None - Print information about this class in shell style
- **set_end_time**(self, end_time) -> None - Set the valid end time of the extent
- **set_id**(self, ident) -> None - Convenient method to set the unique identifier (primary key)
- **set_start_time**(self, start_time) -> None - Set the valid start time of the extent
- **start_time**(property) - property
- **started**(self, extent) -> bool - Return True if this temporal extent (A) started at the start of the
- **starts**(self, extent) -> bool - Return True if this temporal extent (A) starts at the start of the
- **temporal_relation**(self, extent) - Returns the temporal relation between temporal objects
- **union**(self, extent) - Creates a union with this temporal extent and the provided one.

class **TemporalJSONEncoder**(*, skipkeys=False, ensure_ascii=True, check_circular=True, allow_nan=True, sort_keys=False, indent=None, separators=None, default=None)

Custom JSON encoder with datetime support for GRASS GIS.

Source: `/usr/local/grass87/etc/python/grass/temporal/utils.py:15`

- **default**(self, obj) - Override default JSON encoding for datetime objects.

class **TemporalOperatorLexer**(/, *args, **kwargs)

Lexical analyzer for the GRASS temporal operator

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_operator.py:144`

- **build**(self, **kwargs) -> None - 
- **t_NAME**(self, t) - [a-zA-Z_][a-zA-Z_0-9]*
- **t_error**(self, t) - 
- **t_newline**(self, t) -> None - \n+
- **temporal_symbol**(self, t) - 
- **test**(self, data) -> None - 

class **TemporalOperatorParser**() -> None

The temporal operator class

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_operator.py:284`

- **p_arithmetic_operator**(self, t) -> None - arithmetic : MOD
- **p_error**(self, t) - 
- **p_hash_relation_operator**(self, t) - operator : CLPAREN HASH CRPAREN
- **p_over**(self, t) -> None - relation : OVER
- **p_overlay_operator**(self, t) -> None - overlay : AND
- **p_overlay_relation_operator**(self, t) - operator : CLPAREN overlay CRPAREN
- **p_raster_relation_operator**(self, t) - operator : CLPAREN arithmetic CRPAREN
- **p_relation**(self, t) -> None - relation : EQUAL
- **p_relation_bool_combi_operator**(self, t) - operator : CLPAREN OR  OR  COMMA relation     COMMA OR  CRPAREN
- **p_relation_bool_combi_operator2**(self, t) - operator : CLPAREN OR  OR  COMMA relation     COMMA temporal CRPAREN
- **p_relation_bool_combi_operator3**(self, t) - operator : CLPAREN OR  OR  COMMA relation     COMMA OR  COMMA temporal CRPAREN
- **p_relation_bool_operator**(self, t) - operator : CLPAREN OR  OR  COMMA relation     CRPAREN
- **p_relation_operator**(self, t) - operator : CLPAREN relation CRPAREN
- **p_relationlist**(self, t) -> None - relationlist : relation OR relation
- **p_select_operator**(self, t) -> None - select : T_SELECT
- **p_select_relation_operator**(self, t) - operator : CLPAREN select CRPAREN
- **p_temporal_operator**(self, t) -> None - temporal : LEFTREF
- **parse**(self, expression, optype='relation') - Parse the expression and fill the object variables

class **TemporalRaster3DAlgebraParser**(pid: 'int | None' = None, run: 'bool' = False, debug: 'bool' = True, spatial: 'bool' = False, register_null: 'bool' = False, dry_run: 'bool' = False, nprocs: 'int' = 1) -> 'None'

The temporal raster algebra class

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_raster3d_algebra.py:24`

- **p_statement_assign**(self, t) -> 'None' - statement : stds EQUALS expr
- **p_ts_neighbor_operation**(self, t) -> 'None' - expr : stds L_SPAREN number COMMA number COMMA number R_SPAREN
- **parse**(self, expression, basename=None, overwrite: 'bool' = False) - Parse the algebra expression and run the computation

class **TemporalRasterAlgebraLexer**() -> 'None'

Lexical analyzer for the GRASS temporal algebra

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_raster_base_algebra.py:68`

- **temporal_symbol**(self, t) - 

class **TemporalRasterAlgebraParser**(pid: 'int | None' = None, run: 'bool' = False, debug: 'bool' = True, spatial: 'bool' = False, register_null: 'bool' = False, dry_run: 'bool' = False, nprocs: 'int' = 1, time_suffix=None) -> 'None'

The temporal raster algebra class

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_raster_algebra.py:65`

- **p_statement_assign**(self, t) -> 'None' - statement : stds EQUALS expr
- **p_ts_neighbour_operation**(self, t) -> 'None' - expr : stds L_SPAREN number COMMA number R_SPAREN
- **parse**(self, expression, basename=None, overwrite: 'bool' = False) - Parse the algebra expression and run the computation

class **TemporalRasterBaseAlgebraParser**(pid: 'int | None' = None, run: 'bool' = True, debug: 'bool' = False, spatial: 'bool' = False, register_null: 'bool' = False, dry_run: 'bool' = False, nprocs: 'int' = 1, time_suffix=None) -> 'None'

The temporal algebra class

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_raster_base_algebra.py:149`

- **build_command_string**(self, map_i, relmap, operator=None, cmd_type=None) - This function build the r.mapcalc command string for conditionals,
- **build_condition_cmd_list**(self, iflist, thenlist, elselist=None, condition_topolist=['EQUAL'], conclusion_topolist=['EQUAL'], temporal='l', null: 'bool' = False) - This function build the r.mapcalc command strings for spatial conditionals.
- **build_spatio_temporal_topology_list**(self, maplistA, maplistB=None, topolist=['EQUAL'], assign_val: 'bool' = False, count_map: 'bool' = False, compare_bool: 'bool' = False, compare_cmd: 'bool' = False, compop=None, aggregate=None, new: 'bool' = False, convert: 'bool' = False, operator_cmd: 'bool' = False) - Build temporal topology for two space time data sets, copy map objects
- **check_null**(self, t) - 
- **compare_cmd_value**(self, map_i, compop, aggregate, temporal_topo_list=['EQUAL'], spatial_topo_list=[], convert: 'bool' = False) - Function to evaluate two map lists with boolean values by boolean
- **operator_cmd_value**(self, map_i, operator, temporal_topo_list=['EQUAL'], spatial_topo_list=[]) - Function to evaluate two map lists by given arithmetic operator.
- **p_arith1_operation**(self, t) -> 'None' - expr : stds MOD  stds
- **p_arith1_operation_numeric1**(self, t) -> 'None' - expr : stds MOD  number
- **p_arith1_operation_numeric2**(self, t) -> 'None' - expr : number    MOD  stds
- **p_arith1_operation_relation**(self, t) -> 'None' - expr : stds T_ARITH1_OPERATOR stds
- **p_arith2_operation**(self, t) -> 'None' - expr : stds ADD stds
- **p_arith2_operation_numeric1**(self, t) -> 'None' - expr : stds ADD number
- **p_arith2_operation_numeric2**(self, t) -> 'None' - expr : number    ADD stds
- **p_arith2_operation_relation**(self, t) -> 'None' - expr : stds T_ARITH2_OPERATOR stds
- **p_arith_operation_numeric_string**(self, t) -> 'None' - numberstr : number ADD number
- **p_expr_spmap_function**(self, t) - mapexpr : MAP LPAREN stds RPAREN
- **p_hash_operation**(self, t) -> 'None' - expr : t_hash_var
- **p_mapcalc_function**(self, t) -> 'None' - mapcalc_arith : ABS
- **p_mapcalc_operation1**(self, t) -> 'None' - expr : mapcalc_arith LPAREN stds RPAREN
- **p_mapexpr_operation**(self, t) -> 'None' - mapexpr : mapcalc_arith LPAREN mapexpr RPAREN
- **p_s_expr_condition_elif**(self, t) -> 'None' - expr : IF LPAREN s_var_expr  COMMA stds COMMA stds RPAREN
- **p_s_expr_condition_elif_relation**(self, t) -> 'None' - expr : IF LPAREN T_REL_OPERATOR COMMA s_var_expr  COMMA stds COMMA stds RPAREN
- **p_s_expr_condition_if**(self, t) -> 'None' - expr : IF LPAREN s_var_expr  COMMA stds RPAREN
- **p_s_expr_condition_if_relation**(self, t) -> 'None' - expr : IF LPAREN T_REL_OPERATOR COMMA s_var_expr  COMMA stds RPAREN
- **p_s_numeric_condition_elif**(self, t) -> 'None' - expr : IF LPAREN s_var_expr  COMMA number COMMA  number RPAREN
- **p_s_numeric_condition_if**(self, t) -> 'None' - expr : IF LPAREN s_var_expr  COMMA number RPAREN
- **p_s_numeric_expr_condition_elif**(self, t) -> 'None' - expr : IF LPAREN s_var_expr  COMMA number COMMA  stds   RPAREN
- **p_s_numeric_expr_condition_elif_relation**(self, t) -> 'None' - expr : IF LPAREN T_REL_OPERATOR COMMA s_var_expr  COMMA number COMMA  stds   RPAREN
- **p_s_var_expr_1**(self, t) -> 'None' - s_var_expr : ISNULL LPAREN stds RPAREN
- **p_s_var_expr_2**(self, t) -> 'None' - s_var_expr : ISNTNULL LPAREN stds RPAREN
- **p_s_var_expr_3**(self, t) -> 'None' - s_var_expr : stds comp_op number
- **p_s_var_expr_4**(self, t) -> 'None' - s_var_expr : EXIST LPAREN stds RPAREN
- **p_s_var_expr_comp**(self, t) -> 'None' - s_var_expr : s_var_expr AND AND s_var_expr
- **p_s_var_expr_comp_op**(self, t) -> 'None' - s_var_expr : s_var_expr T_COMP_OPERATOR s_var_expr
- **p_statement_assign**(self, t) -> 'None' - statement : stds EQUALS expr
- **p_ts_var_expr1**(self, t) -> 'None' - ts_var_expr : s_var_expr  AND AND t_var_expr
- **set_temporal_extent_list**(self, maplist, topolist=['EQUAL'], temporal='l', cmd_bool: 'bool' = False, cmd_type=None, operator=None) - Change temporal extent of map list based on temporal relations to

class **TemporalTopologyDatasetConnector**() -> None

This class implements a temporal topology access structure to connect

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_topology_dataset_connector.py:20`

- **_generate_map_list_string**(self, map_list, line_wrap: bool = True) - 
- **append_contains**(self, map) -> None - Append a map that this map temporally contains
- **append_during**(self, map) -> None - Append a map that this map is temporally located during
- **append_equal**(self, map) -> None - Append a map with equivalent temporal extent as this map
- **append_finished**(self, map) -> None - Append a map that this map temporally finished with
- **append_finishes**(self, map) -> None - Append a map that this map temporally finishes with
- **append_follows**(self, map) -> None - Append a map that this map temporally follows
- **append_overlapped**(self, map) -> None - Append a map that this map temporally overlapped
- **append_overlaps**(self, map) -> None - Append a map that this map temporally overlaps
- **append_precedes**(self, map) -> None - Append a map that this map temporally precedes
- **append_started**(self, map) -> None - Append a map that this map temporally started with
- **append_starts**(self, map) -> None - Append a map that this map temporally starts with
- **contains**(property) - property
- **during**(property) - property
- **equal**(property) - property
- **finished**(property) - property
- **finishes**(property) - property
- **follows**(property) - property
- **get_contains**(self) - Return a list of map objects that this map temporally contains
- **get_during**(self) - Return a list of map objects that this map is temporally located during
- **get_equal**(self) - Return a list of map objects with equivalent temporal extent as
- **get_finished**(self) - Return a list of map objects that this map temporally finished with
- **get_finishes**(self) - Return a list of map objects that this map temporally finishes with
- **get_follows**(self) - Return a list of map objects that this map temporally follows
- **get_number_of_temporal_relations**(self) - Return a dictionary in which the keys are the relation names and
- **get_overlapped**(self) - Return a list of map objects that this map temporally overlapped
- **get_overlaps**(self) - Return a list of map objects that this map temporally overlaps
- **get_precedes**(self) - Return a list of map objects that this map temporally precedes
- **get_started**(self) - Return a list of map objects that this map temporally started with
- **get_starts**(self) - Return a list of map objects that this map temporally starts with
- **get_temporal_relations**(self) - Return the dictionary of temporal relationships
- **is_temporal_topology_build**(self) - Check if the temporal topology was build
- **next**(self) - Return the map with a start time temporally located after
- **overlapped**(property) - property
- **overlaps**(property) - property
- **precedes**(property) - property
- **prev**(self) - Return the map with a start time temporally located before
- **print_temporal_topology_info**(self) -> None - Print information about this class in human readable style
- **print_temporal_topology_shell_info**(self) -> None - Print information about this class in shell style
- **reset_temporal_topology**(self) -> None - Reset any information about temporal topology
- **set_next**(self, map) -> None - Set the map that is temporally as closest located after this map.
- **set_prev**(self, map) -> None - Set the map that is temporally as closest located before this map.
- **set_temporal_topology_build_false**(self) -> None - Same as name
- **set_temporal_topology_build_true**(self) -> None - Same as name
- **started**(property) - property
- **starts**(property) - property

class **TemporalVectorAlgebraLexer**() -> 'None'

Lexical analyzer for the GRASS temporal vector algebra

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_vector_algebra.py:62`

- **temporal_symbol**(self, t) - 

class **TemporalVectorAlgebraParser**(pid: 'int | None' = None, run: 'bool' = False, debug: 'bool' = True, spatial: 'bool' = False) -> 'None'

The temporal algebra class

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_vector_algebra.py:113`

- **build_spatio_temporal_topology_list**(self, maplistA, maplistB=None, topolist=['EQUAL'], assign_val: 'bool' = False, count_map: 'bool' = False, compare_bool: 'bool' = False, compare_cmd: 'bool' = False, compop=None, aggregate=None, new: 'bool' = False, convert: 'bool' = False, overlay_cmd: 'bool' = False) - Build temporal topology for two space time data sets, copy map objects
- **overlay_cmd_value**(self, map_i, tbrelations, function, topolist=['EQUAL']) - Function to evaluate two map lists by given overlay operator.
- **p_buff_function**(self, t) -> 'None' - buff_function    : BUFF_POINT
- **p_buffer_operation**(self, t) -> 'None' - expr : buff_function LPAREN stds COMMA number RPAREN
- **p_error**(self, t) - 
- **p_overlay_operation**(self, t) -> 'None' - expr : stds AND stds
- **p_overlay_operation_relation**(self, t) -> 'None' - expr : stds T_OVERLAY_OPERATOR stds
- **p_statement_assign**(self, t) - statement : stds EQUALS expr
- **parse**(self, expression, basename: 'str | None' = None, overwrite: 'bool' = False) - Parse the algebra expression and run the computation
- **set_temporal_extent_list**(self, maplist, topolist=['EQUAL'], temporal='l') - Change temporal extent of map list based on temporal relations to

class **VectorAbsoluteTime**(ident=None, start_time=None, end_time=None) -> None

This is the absolute time class for all maps and spacetime datasets

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_extent.py:1067`


class **VectorBase**(ident=None, name: 'str | None' = None, mapset=None, layer=None, creator=None, creation_time=None, temporal_type=None) -> 'None'

Time stamped vector map base information class

Source: `/usr/local/grass87/etc/python/grass/temporal/base.py:915`


class **VectorDataset**(ident) -> 'None'

Vector dataset class

Source: `/usr/local/grass87/etc/python/grass/temporal/space_time_datasets.py:879`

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

class **VectorMetadata**(ident=None, is_3d: bool = False, number_of_points=None, number_of_lines=None, number_of_boundaries=None, number_of_centroids=None, number_of_faces=None, number_of_kernels=None, number_of_primitives=None, number_of_nodes=None, number_of_areas=None, number_of_islands=None, number_of_holes=None, number_of_volumes=None) -> None

This is the vector metadata class

Source: `/usr/local/grass87/etc/python/grass/temporal/metadata.py:598`

- **get_3d_info**(self) - Return True if the map is three dimensional,
- **get_id**(self) - Convenient method to get the unique identifier (primary key)
- **get_number_of_areas**(self) - Get the number of areas of the vector map
- **get_number_of_boundaries**(self) - Get the number of boundaries of the vector map
- **get_number_of_centroids**(self) - Get the number of centroids of the vector map
- **get_number_of_faces**(self) - Get the number of faces of the vector map
- **get_number_of_holes**(self) - Get the number of holes of the vector map
- **get_number_of_islands**(self) - Get the number of islands of the vector map
- **get_number_of_kernels**(self) - Get the number of kernels of the vector map
- **get_number_of_lines**(self) - Get the number of lines of the vector map
- **get_number_of_nodes**(self) - Get the number of nodes of the vector map
- **get_number_of_points**(self) - Get the number of points of the vector map
- **get_number_of_primitives**(self) - Get the number of primitives of the vector map
- **get_number_of_volumes**(self) - Get the number of volumes of the vector map
- **id**(property) - property
- **is_3d**(property) - property
- **number_of_areas**(property) - property
- **number_of_boundaries**(property) - property
- **number_of_centroids**(property) - property
- **number_of_faces**(property) - property
- **number_of_holes**(property) - property
- **number_of_islands**(property) - property
- **number_of_kernels**(property) - property
- **number_of_lines**(property) - property
- **number_of_nodes**(property) - property
- **number_of_points**(property) - property
- **number_of_primitives**(property) - property
- **number_of_volumes**(property) - property
- **print_info**(self) -> None - Print information about this class in human readable style
- **print_shell_info**(self) -> None - Print information about this class in shell style
- **set_3d_info**(self, is_3d) -> None - Set True if the vector map is three dimensional
- **set_id**(self, ident) -> None - Convenient method to set the unique identifier (primary key)
- **set_number_of_areas**(self, number_of_areas) -> None - Set the number of areas of the vector map
- **set_number_of_boundaries**(self, number_of_boundaries) -> None - Set the number of boundaries of the vector map
- **set_number_of_centroids**(self, number_of_centroids) -> None - Set the number of centroids of the vector map
- **set_number_of_faces**(self, number_of_faces) -> None - Set the number of faces of the vector map
- **set_number_of_holes**(self, number_of_holes) -> None - Set the number of holes of the vector map
- **set_number_of_islands**(self, number_of_islands) -> None - Set the number of islands of the vector map
- **set_number_of_kernels**(self, number_of_kernels) -> None - Set the number of kernels of the vector map
- **set_number_of_lines**(self, number_of_lines) -> None - Set the number of lines of the vector map
- **set_number_of_nodes**(self, number_of_nodes) -> None - Set the number of nodes of the vector map
- **set_number_of_points**(self, number_of_points) -> None - Set the number of points of the vector map
- **set_number_of_primitives**(self, number_of_primitives) -> None - Set the number of primitives of the vector map
- **set_number_of_volumes**(self, number_of_volumes) -> None - Set the number of volumes of the vector map

class **VectorRelativeTime**(ident=None, start_time=None, end_time=None, unit=None) -> None

This is the relative time class for all maps and space time datasets

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_extent.py:1343`


class **VectorSTDSRegister**(ident=None, registered_stds=None) -> 'None'

Time stamped vector map base information class

Source: `/usr/local/grass87/etc/python/grass/temporal/base.py:1238`


class **VectorSpatialExtent**(ident=None, north=None, south=None, east=None, west=None, top=None, bottom=None) -> None

This is the spatial extent base class for all maps and space time datasets

Source: `/usr/local/grass87/etc/python/grass/temporal/spatial_extent.py:1990`


## adjust_datetime_to_granularity(mydate: 'datetime', granularity)

Modify the datetime object to fit the given granularity

Source: `/usr/local/grass87/etc/python/grass/temporal/datetime_math.py:353`

## aggregate_by_topology(granularity_list, granularity, map_list, topo_list, basename, time_suffix, offset: int = 0, method='average', nprocs: int = 1, spatial=None, dbif=None, overwrite: bool = False, file_limit: int = 1000)

Aggregate a list of raster input maps with r.series

Source: `/usr/local/grass87/etc/python/grass/temporal/aggregation.py:224`

## aggregate_raster_maps(inputs, base, start, end, count: int, method, register_null, dbif, offset: int = 0, *, nprocs: int = 0)

Aggregate a list of raster input maps with r.series

Source: `/usr/local/grass87/etc/python/grass/temporal/aggregation.py:115`

## assign_valid_time_to_map(ttype, map_object, start, end, unit, increment=None, mult=1, interval: bool = False) -> None

Assign the valid time to a map dataset

Source: `/usr/local/grass87/etc/python/grass/temporal/register.py:479`

## c_library_server(lock: '_LockLike', conn: 'Connection') -> 'None'

The GRASS C-libraries server function designed to be a target for

Source: `/usr/local/grass87/etc/python/grass/temporal/c_libraries_interface.py:1186`

## check_datetime_string(time_string: 'str', use_dateutil: 'bool' = True)

Check if  a string can be converted into a datetime object and return the object

Source: `/usr/local/grass87/etc/python/grass/temporal/datetime_math.py:714`

## check_granularity_string(granularity, temporal_type) -> bool

Check if the granularity string is valid

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_granularity.py:38`

## check_new_map_dataset(name, layer=None, type='raster', overwrite: 'bool' = False, dbif=None)

Check if a new map dataset of a specific type can be created in

Source: `/usr/local/grass87/etc/python/grass/temporal/open_stds.py:300`

## check_new_stds(name, type, dbif=None, overwrite: 'bool' = False)

Check if a new space time dataset of a specific type can be created

Source: `/usr/local/grass87/etc/python/grass/temporal/open_stds.py:170`

## collect_map_names(sp, dbif, start, end, sampling)

Gather all maps from dataset using a specific sample method

Source: `/usr/local/grass87/etc/python/grass/temporal/aggregation.py:38`

## compute_absolute_time_granularity(maps)

Compute the absolute time granularity

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_granularity.py:337`

## compute_common_absolute_time_granularity(gran_list, start_date_list=None)

Compute the greatest common granule from a list of absolute time granules,

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_granularity.py:556`

## compute_common_absolute_time_granularity_simple(gran_list)

Compute the greatest common granule from a list of absolute time granules

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_granularity.py:817`

## compute_common_relative_time_granularity(gran_list)

Compute the greatest common granule from a list of relative time granules

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_granularity.py:533`

## compute_datetime_delta(start: 'datetime', end: 'datetime') -> 'datetime_delta'

Return a dictionary with the accumulated delta in year, month, day,

Source: `/usr/local/grass87/etc/python/grass/temporal/datetime_math.py:506`

## compute_relative_time_granularity(maps)

Compute the relative time granularity

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_granularity.py:182`

## compute_univar_stats(registered_map_info, stats_module, fs, rast_region: bool = False, output_format: str | None = None)

Compute univariate statistics for a map of a space time raster or raster3d

Source: `/usr/local/grass87/etc/python/grass/temporal/univar_statistics.py:36`

## count_temporal_topology_relationships(maps1, maps2=None, dbif=None)

Count the temporal relations of a single list of maps or between two

Source: `/usr/local/grass87/etc/python/grass/temporal/spatio_temporal_relationships.py:779`

## create_numeric_suffix(base, count: 'int', zeros: 'str') -> 'str'

Create a string based on count and number of zeros decided by zeros

Source: `/usr/local/grass87/etc/python/grass/temporal/datetime_math.py:984`

## create_suffix_from_datetime(start_time: 'datetime', granularity: 'str') -> 'str'

Create a datetime string based on a datetime object and a provided

Source: `/usr/local/grass87/etc/python/grass/temporal/datetime_math.py:924`

## create_temporal_database(dbif) -> 'None'

This function will create the temporal database

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:910`

## create_temporal_relation_sql_where_statement(start, end, use_start: bool = True, use_during: bool = False, use_overlap: bool = False, use_contain: bool = False, use_equal: bool = False, use_follows: bool = False, use_precedes: bool = False)

Create a SQL WHERE statement for temporal relation selection of maps in

Source: `/usr/local/grass87/etc/python/grass/temporal/spatio_temporal_relationships.py:815`

## create_time_suffix(mapp, end: 'bool' = False) -> 'str'

Create a datetime string based on a map datetime object

Source: `/usr/local/grass87/etc/python/grass/temporal/datetime_math.py:969`

## dataset_factory(type: 'str', id: 'str | None') -> 'SpaceTimeRasterDataset | SpaceTimeRaster3DDataset | SpaceTimeVectorDataset | RasterDataset | Raster3DDataset | VectorDataset | None'

A factory functions to create space time or map datasets

Source: `/usr/local/grass87/etc/python/grass/temporal/factory.py:75`

## dataset_mapcalculator(inputs, output, type, expression, base, method, nprocs: int = 1, register_null: bool = False, spatial: bool = False, where=None)

Perform map-calculations of maps from different space time

Source: `/usr/local/grass87/etc/python/grass/temporal/mapcalc.py:29`

## datetime_to_grass_datetime_string(dt: 'datetime | None') -> 'str'

Convert a python datetime object into a GRASS datetime string

Source: `/usr/local/grass87/etc/python/grass/temporal/datetime_math.py:852`

## decrement_datetime_by_string(mydate: 'datetime', increment: 'str', mult=1) -> 'datetime | None'

Return a new datetime object decremented with the provided

Source: `/usr/local/grass87/etc/python/grass/temporal/datetime_math.py:59`

## export_stds(input, output, compression, directory, where, format_='pack', type_='strds', datatype=None, **kwargs) -> None

Export space time datasets as tar archive with optional compression

Source: `/usr/local/grass87/etc/python/grass/temporal/stds_export.py:301`

## extract_dataset(input: 'str', output: 'str', type: 'str', where: 'str', expression: 'str', base: 'str', time_suffix: 'str', nprocs: 'int' = 1, register_null: 'bool' = False, layer: 'int' = 1, vtype: 'str' = 'point,line,boundary,centroid,area,face') -> 'None'

Extract a subset of a space time raster, raster3d or vector dataset.

Source: `/usr/local/grass87/etc/python/grass/temporal/extract.py:112`

## gcd(a, b)

The Euclidean Algorithm

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_granularity.py:1244`

## gcd_list(list)

Finds the GCD of numbers in a list.

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_granularity.py:1256`

## get_available_temporal_mapsets(mapsets: 'str | None' = None) -> 'dict'

Return a list of of mapset names with temporal database driver and names.

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:501`

## get_current_gisdbase() -> 'str | None'

Return the current gis database (gisdbase)

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:200`

## get_current_location() -> 'str | None'

Return the current location

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:186`

## get_current_mapset() -> 'str | None'

Return the current mapset

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:172`

## get_database_info_string()

(no docstring)

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:878`

## get_dataset_list(type, temporal_type, columns=None, where=None, order=None, dbif=None)

Return a list of time stamped maps or space time datasets of a specific

Source: `/usr/local/grass87/etc/python/grass/temporal/list_stds.py:33`

## get_enable_mapset_check()

Return True if the mapsets should be checked while insert, update,

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:231`

## get_enable_timestamp_write()

Return True if the map timestamps should be written to the spatial

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:252`

## get_raise_on_error()

Return True if a FatalError exception is raised instead of calling

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:381`

## get_sql_template_path() -> 'str'

(no docstring)

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:477`

## get_tgis_backend() -> 'str | None'

Return the temporal GIS backend as string

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:120`

## get_tgis_c_library_interface()

Return the C-library interface that

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:319`

## get_tgis_database() -> 'str | None'

Return the temporal database string specified with t.connect

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:134`

## get_tgis_database_string() -> 'str | None'

Return the preprocessed temporal database string

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:463`

## get_tgis_db_version()

Get the supported version of the temporal database

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:404`

## get_tgis_db_version_from_metadata(metadata=None)

Get the version number of the temporal database from metadata

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:413`

## get_tgis_dbmi_paramstyle() -> 'str | None'

Return the temporal database backend parameter style

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:154`

## get_tgis_message_interface()

Return the temporal GIS message interface which is of type

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:290`

## get_tgis_metadata(dbif=None, mapset: 'str | None' = None)

Return the tgis metadata table as a list of rows (dicts) or None if not

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:432`

## get_tgis_version()

Get the supported version of the temporal framework

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:392`

## get_time_tuple_function(maps)

Helper function to return the appropriate function to get

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_granularity.py:114`

## gran_plural_unit(gran)

Return the absolute granularity unit in its singular term

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_granularity.py:1121`

## gran_singular_unit(gran)

Return the absolute granularity unit in its singular term

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_granularity.py:1078`

## gran_to_gran(from_gran, to_gran='days', shell: bool = False)

Converts the computed absolute granularity of a STDS to a smaller

Source: `/usr/local/grass87/etc/python/grass/temporal/temporal_granularity.py:1164`

## import_stds(input: 'str | Path', output: 'str', directory: 'str | Path | None' = None, title: 'str | None' = None, descr: 'str | None' = None, location: 'str | None' = None, link: 'bool' = False, exp: 'bool' = False, overr: 'bool' = False, create: 'bool' = False, stds_type: 'str' = 'strds', base: 'str | None' = None, set_current_region: 'bool' = False, memory: 'int' = 300) -> 'None'

Import space time datasets of type raster and vector.

Source: `/usr/local/grass87/etc/python/grass/temporal/stds_import.py:244`

## increment_datetime_by_string(mydate: 'datetime', increment: 'str', mult=1) -> 'datetime | None'

Return a new datetime object incremented with the provided

Source: `/usr/local/grass87/etc/python/grass/temporal/datetime_math.py:126`

## init(raise_fatal_error: 'bool' = False, skip_db_version_check: 'bool' = False, skip_db_init: 'bool' = False)

Initialize the temporal GIS system.

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:570`

## init_dbif(dbif)

This method checks if the database interface connection exists,

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:1662`

## list_maps_of_stds(type, input, columns, order, where, separator, method, no_header: bool = False, gran=None, dbif=None, outpath=None, output_format=None) -> None

List the maps of a space time dataset using different methods

Source: `/usr/local/grass87/etc/python/grass/temporal/list_stds.py:538`

## modify_datetime(mydate: 'datetime', years=0, months=0, weeks=0, days=0, hours=0, minutes=0, seconds=0) -> 'datetime'

Return a new datetime object incremented with the provided

Source: `/usr/local/grass87/etc/python/grass/temporal/datetime_math.py:273`

## modify_datetime_by_string(mydate: 'datetime', increment: 'str', mult=1, sign: 'int' = 1) -> 'datetime | None'

Return a new datetime object incremented with the provided

Source: `/usr/local/grass87/etc/python/grass/temporal/datetime_math.py:200`

## open_new_map_dataset(name, layer=None, type='raster', temporal_extent=None, overwrite: 'bool' = False, dbif=None)

Create a new map dataset object of a specific type that can be

Source: `/usr/local/grass87/etc/python/grass/temporal/open_stds.py:348`

## open_new_stds(name, type, temporaltype, title, descr, semantic, dbif=None, overwrite: 'bool' = False)

Create a new space time dataset of a specific type

Source: `/usr/local/grass87/etc/python/grass/temporal/open_stds.py:235`

## open_old_stds(name, type, dbif=None)

This function opens an existing space time dataset and return the

Source: `/usr/local/grass87/etc/python/grass/temporal/open_stds.py:65`

## print_gridded_dataset_univar_statistics(type, input, output, where, extended, no_header: bool = False, fs: str = '|', rast_region: bool = False, region_relation=None, zones=None, percentile=None, nprocs: int = 1, format: str = 'plain') -> None

Print univariate statistics for a space time raster or raster3d dataset.

Source: `/usr/local/grass87/etc/python/grass/temporal/univar_statistics.py:128`

## print_spatio_temporal_topology_relationships(maps1, maps2=None, spatial='2D', dbif=None) -> None

Print the temporal relationships of the

Source: `/usr/local/grass87/etc/python/grass/temporal/spatio_temporal_relationships.py:746`

## print_temporal_topology_relationships(maps1, maps2=None, dbif=None) -> None

Print the temporal relationships of the

Source: `/usr/local/grass87/etc/python/grass/temporal/spatio_temporal_relationships.py:718`

## print_vector_dataset_univar_statistics(input, output, twhere, layer, type, column, where, extended, no_header: bool = False, fs: str = '|') -> None

Print univariate statistics for a space time vector dataset

Source: `/usr/local/grass87/etc/python/grass/temporal/univar_statistics.py:310`

## profile_function(func) -> 'None'

Profiling function provided by the temporal framework

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:92`

## register_map_object_list(type, map_list, output_stds, delete_empty: bool = False, unit=None, dbif=None) -> None

Register a list of AbstractMapDataset objects in the temporal database

Source: `/usr/local/grass87/etc/python/grass/temporal/register.py:605`

## register_maps_in_space_time_dataset(type: str, name: str | None = None, maps=None, file=None, start=None, end=None, unit=None, increment=None, *, dbif: grass.temporal.core.SQLDatabaseInterfaceConnection | None = None, interval: bool = False, fs: str = '|', update_cmd_list: bool = True) -> None

Use this method to register maps in space time datasets.

Source: `/usr/local/grass87/etc/python/grass/temporal/register.py:40`

## registered_maps_grouped(dbif=None)

Return maps registered in space time datasets, grouped by dataset.

Source: `/usr/local/grass87/etc/python/grass/temporal/gui_support.py:135`

## relative_time_to_time_delta(value: 'float') -> 'timedelta'

Convert the double value representing days into a timedelta object.

Source: `/usr/local/grass87/etc/python/grass/temporal/datetime_math.py:30`

## relative_time_to_time_delta_seconds(value: 'float') -> 'timedelta'

Convert the double value representing seconds into a timedelta object.

Source: `/usr/local/grass87/etc/python/grass/temporal/datetime_math.py:43`

## run_mapcalc2d(expr: 'str') -> 'None'

Run r.mapcalc on a single core in quiet mode.

Source: `/usr/local/grass87/etc/python/grass/temporal/extract.py:421`

## run_mapcalc3d(expr: 'str') -> 'None'

Run r3.mapcalc on a single core in quiet mode.

Source: `/usr/local/grass87/etc/python/grass/temporal/extract.py:440`

## run_vector_extraction(input_map: 'str', output: 'str', layer: 'str | int', type: 'str', where: 'str') -> 'None'

Run v.extract in quiet mode.

Source: `/usr/local/grass87/etc/python/grass/temporal/extract.py:459`

## sample_stds_by_stds_topology(intype, sampletype, inputs, sampler, header, separator, method, spatial: bool = False, print_only: bool = True)

Sample the input space time datasets with a sample

Source: `/usr/local/grass87/etc/python/grass/temporal/sampling.py:27`

## set_raise_on_error(raise_exp: 'bool' = True)

Define behavior on fatal error, invoked using the tgis messenger

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:335`

## set_spatial_relationship(A, B, relation) -> None

(no docstring)

Source: `/usr/local/grass87/etc/python/grass/temporal/spatio_temporal_relationships.py:672`

## set_temporal_relationship(A, B, relation) -> None

(no docstring)

Source: `/usr/local/grass87/etc/python/grass/temporal/spatio_temporal_relationships.py:606`

## stop_subprocesses() -> 'None'

Stop the messenger and C-interface subprocesses

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:484`

## string_to_datetime(time_string: 'str') -> 'datetime | None'

Convert a string into a datetime object

Source: `/usr/local/grass87/etc/python/grass/temporal/datetime_math.py:819`

## time_delta_to_relative_time(delta: 'timedelta') -> 'float'

Convert the time delta into a double value, representing days.

Source: `/usr/local/grass87/etc/python/grass/temporal/datetime_math.py:38`

## time_delta_to_relative_time_seconds(delta: 'timedelta') -> 'float'

Convert the time delta into a double value, representing seconds.

Source: `/usr/local/grass87/etc/python/grass/temporal/datetime_math.py:50`

## tlist(type, dbif=None)

Return a list of space time datasets of absolute and relative time

Source: `/usr/local/grass87/etc/python/grass/temporal/gui_support.py:88`

## tlist_grouped(type, group_type: bool = False, dbif=None)

List of temporal elements grouped by mapsets.

Source: `/usr/local/grass87/etc/python/grass/temporal/gui_support.py:22`

## upgrade_temporal_database(dbif) -> 'None'

This function will upgrade the temporal database if needed.

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:1016`

