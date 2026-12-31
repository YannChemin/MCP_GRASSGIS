# grass.temporal.abstract_space_time_dataset

See the source under the GRASS Python prefix (`etc/python/grass/temporal/abstract_space_time_dataset/`).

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

