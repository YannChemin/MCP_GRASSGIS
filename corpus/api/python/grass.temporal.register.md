# grass.temporal.register

See the source under the GRASS Python prefix (`etc/python/grass/temporal/register/`).

## assign_valid_time_to_map(ttype, map_object, start, end, unit, increment=None, mult=1, interval: bool = False) -> None

Assign the valid time to a map dataset

Source: `/usr/local/grass86/etc/python/grass/temporal/register.py:479`

## register_map_object_list(type, map_list, output_stds, delete_empty: bool = False, unit=None, dbif=None) -> None

Register a list of AbstractMapDataset objects in the temporal database

Source: `/usr/local/grass86/etc/python/grass/temporal/register.py:605`

## register_maps_in_space_time_dataset(type: str, name: str | None = None, maps=None, file=None, start=None, end=None, unit=None, increment=None, *, dbif: grass.temporal.core.SQLDatabaseInterfaceConnection | None = None, interval: bool = False, fs: str = '|', update_cmd_list: bool = True) -> None

Use this method to register maps in space time datasets.

Source: `/usr/local/grass86/etc/python/grass/temporal/register.py:40`

