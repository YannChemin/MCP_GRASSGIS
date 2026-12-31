# grass.temporal.core

See the source under the GRASS Python prefix (`etc/python/grass/temporal/core/`).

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

## adapt_datetime_iso(value: 'datetime') -> 'str'

Adapt datetime object to timezone-naive ISO 8601 string, assuming UTC.

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:70`

## convert_datetime(value: 'bytes') -> 'datetime'

Convert ISO 8601 string to timezone-naive datetime object, assuming UTC.

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:79`

## create_temporal_database(dbif) -> 'None'

This function will create the temporal database

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:910`

- **db_errors** = `(<class 'sqlite3.Error'>, <class 'psycopg2.Error'>)` 

- **enable_mapset_check** = `True` 

- **enable_timestamp_write** = `True` 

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

## init(raise_fatal_error: 'bool' = False, skip_db_version_check: 'bool' = False, skip_db_init: 'bool' = False)

Initialize the temporal GIS system.

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:570`

## init_dbif(dbif)

This method checks if the database interface connection exists,

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:1662`

## profile_function(func) -> 'None'

Profiling function provided by the temporal framework

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:92`

- **raise_on_error** = `False` 

## set_raise_on_error(raise_exp: 'bool' = True)

Define behavior on fatal error, invoked using the tgis messenger

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:335`

## stop_subprocesses() -> 'None'

Stop the messenger and C-interface subprocesses

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:484`

- **tgis_db_version** = `3` 

- **tgis_version** = `2` 

## upgrade_temporal_database(dbif) -> 'None'

This function will upgrade the temporal database if needed.

Source: `/usr/local/grass87/etc/python/grass/temporal/core.py:1016`

