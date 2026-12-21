# grass.script

See the source under the GRASS Python prefix (`etc/python/grass/script/`).

class **KeyValue**(/, *args, **kwargs)

A general-purpose key-value store.

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:232`


class **MaskManager**(mask_name: 'str | None' = None, env: 'dict[str, str] | None' = None, remove: 'bool | None' = None)

Context manager for setting and managing 2D raster mask.

Source: `/usr/local/grass86/etc/python/grass/script/raster.py:297`

- **activate**(self) - Set mask in the given environment.
- **deactivate**(self) - Restore the previous mask state.

- **PIPE** = `-1` 

class **Popen**(args, **kwargs)

Execute a child program in a new process.

Source: `/usr/local/grass86/etc/python/grass/script/core.py:51`

- **stdin**(property) - property

class **RegionManager**(env: 'dict[str, str] | None' = None, **kwargs)

Context manager for temporarily setting the computational region.

Source: `/usr/local/grass86/etc/python/grass/script/raster.py:458`

- **activate**(self) - Sets the `WIND_OVERRIDE` environment variable to the generated region name.
- **deactivate**(self) - Restore the previous region state.
- **save**(self, name, overwrite=None) - Save the temporarily modified region under a persistent name.
- **set_region**(self, **kwargs) - Sets region.

class **RegionManagerEnv**(env: 'dict[str, str] | None' = None, **kwargs)

Context manager for temporarily setting the computational region.

Source: `/usr/local/grass86/etc/python/grass/script/raster.py:604`

- **activate**(self) - Sets the `GRASS_REGION` environment variable to the generated region name.
- **deactivate**(self) - Restore the previous region state.
- **save**(self, name, overwrite=None) - Save the temporarily modified region under a persistent name.
- **set_region**(self, **kwargs) - Sets region.

## append_node_pid(name)

Add node name and PID to a name (string)

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:688`

## append_random(name, suffix_length=None, total_length=None)

Add a random part to of a specified length to a name (string)

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:742`

## append_uuid(name)

Add UUID4 to a name (string)

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:719`

## available_cpus() -> 'int'

Number of CPUs this process may use, from its affinity mask if available.

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:109`

## basename(path: 'StrPath', ext: 'str | None' = None) -> 'str'

Remove leading directory components and an optional extension

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:216`

## call(*args, **kwargs)

(no docstring)

Source: `/usr/local/grass86/etc/python/grass/script/core.py:143`

## clock()

Return time counter to measure performance for chunks of code.

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:642`

## compare_key_value_text_files(filename_a, filename_b, sep=':', val_sep=',', precision=1e-06, proj=False, units=False)

Compare two key-value text files

Source: `/usr/local/grass86/etc/python/grass/script/core.py:1292`

## create_environment(gisdbase, location, mapset, env=None)

Creates environment to be passed in run_command for example.

Source: `/usr/local/grass86/etc/python/grass/script/core.py:2383`

## create_location(*args, **kwargs)

(no docstring)

Source: `/usr/local/grass86/etc/python/grass/script/core.py:1932`

## create_mapset(path: 'str | os.PathLike | None' = None, /, *, name: 'str | None' = None, overwrite: 'bool' = False, initialize_db: 'bool' = True, env: '_Env' = None) -> 'None'

Create a new mapset in an existing project

Source: `/usr/local/grass86/etc/python/grass/script/core.py:2129`

## create_project(path, name=None, *, crs=None, epsg=None, proj4=None, filename=None, pack=None, wkt=None, datum=None, datum_trans=None, description=None, desc=None, overwrite=False)

Create new project

Source: `/usr/local/grass86/etc/python/grass/script/core.py:1942`

## db_begin_transaction(driver)

Begin transaction.

Source: `/usr/local/grass86/etc/python/grass/script/db.py:238`

## db_commit_transaction(driver)

Commit transaction.

Source: `/usr/local/grass86/etc/python/grass/script/db.py:250`

## db_connection(force=False, env=None)

Return the current database connection parameters

Source: `/usr/local/grass86/etc/python/grass/script/db.py:115`

## db_describe(table, env=None, **args)

Return the list of columns for a database table

Source: `/usr/local/grass86/etc/python/grass/script/db.py:32`

## db_select(sql=None, filename=None, table=None, env=None, **args)

Perform SQL select statement

Source: `/usr/local/grass86/etc/python/grass/script/db.py:143`

## db_table_exist(table, env=None, **args)

Check if table exists.

Source: `/usr/local/grass86/etc/python/grass/script/db.py:79`

## db_table_in_vector(table, mapset='.', env=None)

Return the name of vector connected to the table.

Source: `/usr/local/grass86/etc/python/grass/script/db.py:204`

## debug(msg, debug=1, env=None)

Display a debugging message using ``g.message -d``.

Source: `/usr/local/grass86/etc/python/grass/script/core.py:849`

## debug_level(force: 'bool' = False, *, env: '_Env' = None)

(no docstring)

Source: `/usr/local/grass86/etc/python/grass/script/core.py:2310`

## decode(bytes_: 'AnyStr', encoding: 'str | None' = None) -> 'str'

Decode bytes with default locale and return (unicode) string

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:270`

## del_temp_region()

Unsets WIND_OVERRIDE and removes any region named by it.

Source: `/usr/local/grass86/etc/python/grass/script/core.py:1554`

## diff_files(filename_a: 'FileDescriptorOrPath', filename_b: 'FileDescriptorOrPath') -> 'list[str]'

Diffs two text files and returns difference.

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:175`

## encode(string: 'AnyStr', encoding: 'str | None' = None) -> 'bytes'

Encode string with default locale and return bytes with that encoding

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:298`

## error(msg, env=None)

Display an error message using ``g.message -e``

Source: `/usr/local/grass86/etc/python/grass/script/core.py:923`

## exec_command(prog, flags='', overwrite=False, quiet=False, verbose=False, superquiet=False, env=None, **kwargs)

Interface to os.execvpe(), but with the make_command() interface.

Source: `/usr/local/grass86/etc/python/grass/script/core.py:794`

## fatal(msg, env=None)

Display an error message using ``g.message -e``, then abort or raise

Source: `/usr/local/grass86/etc/python/grass/script/core.py:937`

## feed_command(*args, **kwargs)

Passes all arguments to :func:`start_command()`, but also adds

Source: `/usr/local/grass86/etc/python/grass/script/core.py:648`

## find_file(name: 'str', element: 'str' = 'cell', mapset: 'str | None' = None, env=None)

Returns the output from running g.findfile as a

Source: `/usr/local/grass86/etc/python/grass/script/core.py:1570`

## find_program(pgm, *args, env: '_Env' = None)

Attempt to run a program, with optional arguments.

Source: `/usr/local/grass86/etc/python/grass/script/core.py:1872`

## float_or_dms(s) -> 'float'

Convert DMS to float.

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:47`

## get_capture_stderr()

Return True if stderr is captured, False otherwise.

Source: `/usr/local/grass86/etc/python/grass/script/core.py:1016`

## get_commands(*, env=None)

Create list of available GRASS commands to use when parsing

Source: `/usr/local/grass86/etc/python/grass/script/core.py:194`

## get_lib_path(modname, libname=None)

Return the path of the libname contained in the module.

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:508`

## get_num_suffix(number, max_number)

Returns formatted number with number of padding zeros

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:438`

## get_raise_on_error()

Return True if a :py:exc:`~grass.exceptions.ScriptError` exception is raised

Source: `/usr/local/grass86/etc/python/grass/script/core.py:974`

## get_real_command(cmd)

Returns the real file command for a module (cmd)

Source: `/usr/local/grass86/etc/python/grass/script/core.py:257`

## gisenv(env: '_Env | None' = None) -> 'KeyValue[str | None]'

Returns the output from running g.gisenv (with no arguments), as a

Source: `/usr/local/grass86/etc/python/grass/script/core.py:1357`

## group_to_dict(imagery_group_name, subgroup=None, dict_keys='semantic_labels', dict_values='map_names', fill_semantic_label=True, env=None)

Create a dictionary to represent an imagery group with metadata.

Source: `/usr/local/grass86/etc/python/grass/script/imagery.py:25`

## handle_errors(returncode, result, args, kwargs, handler=None, stderr=None, exception=None, env=None)

Error handler for :func:`run_command()` and similar functions

Source: `/usr/local/grass86/etc/python/grass/script/core.py:367`

## info(msg, env=None)

Display an informational message using ``g.message -i``

Source: `/usr/local/grass86/etc/python/grass/script/core.py:883`

## legal_name(s: 'str') -> 'bool'

Checks if the string contains only allowed characters.

Source: `/usr/local/grass86/etc/python/grass/script/core.py:2344`

## legalize_vector_name(name, fallback_prefix: 'str | None' = 'x') -> 'str'

Make *name* usable for vectors, tables, and columns

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:650`

## list_grouped(type, pattern=None, check_search_path=True, exclude=None, flag='', env=None)

List of elements grouped by mapsets.

Source: `/usr/local/grass86/etc/python/grass/script/core.py:1693`

## list_pairs(type, pattern=None, mapset=None, exclude=None, flag='', env=None)

List of elements as pairs

Source: `/usr/local/grass86/etc/python/grass/script/core.py:1669`

## list_strings(type, pattern=None, mapset=None, exclude=None, flag='', env=None)

List of elements as strings.

Source: `/usr/local/grass86/etc/python/grass/script/core.py:1633`

## locn_is_latlong(env: '_Env | None' = None) -> 'bool'

Tests if location is lat/long. Value is obtained

Source: `/usr/local/grass86/etc/python/grass/script/core.py:1379`

## make_command(prog, flags='', overwrite=False, quiet=False, verbose=False, superquiet=False, errors=None, **options) -> 'list[str]'

Return a list of strings suitable for use as the args parameter to

Source: `/usr/local/grass86/etc/python/grass/script/core.py:289`

## mapcalc(exp, quiet=False, superquiet=False, verbose=False, overwrite=False, seed=None, nprocs=None, env=None, **kwargs)

Interface to r.mapcalc.

Source: `/usr/local/grass86/etc/python/grass/script/raster.py:111`

## mapcalc3d(exp, quiet=False, superquiet=False, verbose=False, overwrite=False, seed=None, env=None, **kwargs)

Interface to r3.mapcalc.

Source: `/usr/local/grass86/etc/python/grass/script/raster3d.py:69`

## mapcalc_start(exp, quiet=False, superquiet=False, verbose=False, overwrite=False, seed=None, nprocs=None, env=None, **kwargs)

Interface to r.mapcalc, doesn't wait for it to finish, returns Popen object.

Source: `/usr/local/grass86/etc/python/grass/script/raster.py:172`

## mapsets(search_path=False, env=None)

List available mapsets

Source: `/usr/local/grass86/etc/python/grass/script/core.py:1912`

## message(msg, flag=None, env=None)

Display a message using `g.message`

Source: `/usr/local/grass86/etc/python/grass/script/core.py:827`

## natural_sort(items)

Returns sorted list using natural sort

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:481`

## naturally_sorted(items, key=None)

Returns sorted list using natural sort

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:488`

## overwrite() -> 'bool'

Return True if existing files may be overwritten

Source: `/usr/local/grass86/etc/python/grass/script/core.py:1840`

## parse_color(val: 'str', dflt: 'tuple[float, float, float] | None' = None) -> 'tuple[float, float, float] | None'

Parses the string "val" as a GRASS colour, which can be either one of

Source: `/usr/local/grass86/etc/python/grass/script/core.py:1806`

## parse_command(*args, **kwargs)

Passes all arguments to read_command, then parses the output

Source: `/usr/local/grass86/etc/python/grass/script/core.py:691`

## parse_key_val(s: 'AnyStr', sep: 'str' = '=', dflt: 'T | None' = None, val_type: 'Callable[[str], T] | None' = None, vsep: 'str | None' = None) -> 'KeyValue[str | T] | KeyValue[T | None] | KeyValue[T] | KeyValue[str | T | None]'

Parse a string into a dictionary, where entries are separated

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:371`

## parser() -> 'tuple[dict[str, str], dict[str, bool]]'

Interface to g.parser, intended to be run from the top-level, e.g.:

Source: `/usr/local/grass86/etc/python/grass/script/core.py:1059`

## percent(i, n, s, env=None)

Display a progress info message using ``g.message -p``

Source: `/usr/local/grass86/etc/python/grass/script/core.py:893`

## pipe_command(*args, **kwargs)

Passes all arguments to :func:`start_command()`, but also adds

Source: `/usr/local/grass86/etc/python/grass/script/core.py:622`

## popen_args_command(prog, flags='', overwrite=False, quiet=False, verbose=False, superquiet=False, **kwargs)

Split tool name and parameters from Popen parameters

Source: `/usr/local/grass86/etc/python/grass/script/core.py:471`

## raster3d_info(map, env=None)

Return information about a raster3d map (interface to ``r3.info``).

Source: `/usr/local/grass86/etc/python/grass/script/raster3d.py:29`

## raster_history(map, overwrite=False, env=None)

Set the command history for a raster map to the command used to

Source: `/usr/local/grass86/etc/python/grass/script/raster.py:47`

## raster_info(map, env=None)

Return information about a raster map (interface to

Source: `/usr/local/grass86/etc/python/grass/script/raster.py:80`

## raster_what(map, coord, env=None, localized=False)

Interface to r.what

Source: `/usr/local/grass86/etc/python/grass/script/raster.py:245`

## read_command(*args, **kwargs)

Passes all arguments to :func:`~grass.script.core.pipe_command`, then waits for

Source: `/usr/local/grass86/etc/python/grass/script/core.py:662`

## region(region3d=False, complete=False, env=None)

Returns the output from running "g.region -gu", as a

Source: `/usr/local/grass86/etc/python/grass/script/core.py:1392`

## region_env(region3d: 'bool' = False, flags: 'str | None' = None, env: '_Env | None' = None, **kwargs) -> 'str'

Returns region settings as a string which can used as

Source: `/usr/local/grass86/etc/python/grass/script/core.py:1441`

## resolve_nprocs(nprocs: 'int | str | None' = None, env=None) -> 'int'

Resolve G_OPT_M_NPROCS into a worker count.

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:125`

## run_command(*args, **kwargs)

Execute a module synchronously

Source: `/usr/local/grass86/etc/python/grass/script/core.py:566`

## sanitize_mapset_environment(env)

Remove environmental variables relevant only

Source: `/usr/local/grass86/etc/python/grass/script/core.py:2370`

## separator(sep: 'str') -> 'str'

Returns separator from G_OPT_F_SEP appropriately converted

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:77`

## set_capture_stderr(capture=True)

Enable capturing standard error output of modules and print it.

Source: `/usr/local/grass86/etc/python/grass/script/core.py:984`

## set_path(modulename, dirname=None, path='.')

Set sys.path looking in the local directory GRASS directories.

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:561`

## set_raise_on_error(raise_exp=True)

Define behavior on fatal error (:py:func:`~grass.script.core.fatal` called)

Source: `/usr/local/grass86/etc/python/grass/script/core.py:959`

## split(s)

Same shlex.split() func on all OS platforms

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:454`

## start_command(prog, flags='', overwrite=False, quiet=False, verbose=False, superquiet=False, **kwargs) -> 'Popen'

Returns a :class:`~grass.script.core.Popen` object with the command created by

Source: `/usr/local/grass86/etc/python/grass/script/core.py:505`

## tempdir(env=None)

Returns the name of a temporary dir, created with g.tempfile.

Source: `/usr/local/grass86/etc/python/grass/script/core.py:1127`

## tempfile(create=True, env=None)

Returns the name of a temporary file, created with g.tempfile.

Source: `/usr/local/grass86/etc/python/grass/script/core.py:1109`

## tempname(length: 'int', lowercase: 'bool' = False) -> 'str'

Generate a GRASS and SQL compliant random name starting with ``tmp_``

Source: `/usr/local/grass86/etc/python/grass/script/core.py:1139`

## text_to_string(text: 'AnyStr', encoding: 'str | None' = None) -> 'str'

Convert text to str. Useful when passing text into environments,

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:327`

## try_remove(path: 'StrOrBytesPath') -> 'None'

Attempt to remove a file; no exception is generated if the

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:192`

## try_rmdir(path: 'StrOrBytesPath') -> 'None'

Attempt to remove a directory; no exception is generated if the

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:204`

## use_temp_region()

Copies the current region to a temporary region with "g.region save=",

Source: `/usr/local/grass86/etc/python/grass/script/core.py:1541`

## vector_columns(map, layer=None, getDict=True, env=None, **kwargs)

Return a dictionary (or a list) of the columns for the

Source: `/usr/local/grass86/etc/python/grass/script/vector.py:101`

## vector_db(map, env=None, **kwargs)

Return the database connection details for a vector map

Source: `/usr/local/grass86/etc/python/grass/script/vector.py:34`

## vector_db_select(map, layer=1, env=None, **kwargs)

Get attribute data of selected vector map layer.

Source: `/usr/local/grass86/etc/python/grass/script/vector.py:236`

## vector_history(map, replace=False, env=None)

Set the command history for a vector map to the command used to

Source: `/usr/local/grass86/etc/python/grass/script/vector.py:148`

## vector_info(map, layer=1, env=None)

Return information about a vector map (interface to

Source: `/usr/local/grass86/etc/python/grass/script/vector.py:192`

## vector_info_topo(map, layer=1, env=None)

Return information about a vector map (interface to `v.info -t`).

Source: `/usr/local/grass86/etc/python/grass/script/vector.py:167`

## vector_layer_db(map, layer, env=None)

Return the database connection details for a vector map layer.

Source: `/usr/local/grass86/etc/python/grass/script/vector.py:80`

## vector_what(map, coord, distance=0.0, ttype=None, encoding=None, skip_attributes=False, layer=None, multiple=False, env=None)

Query vector map at given locations

Source: `/usr/local/grass86/etc/python/grass/script/vector.py:312`

## verbose(msg, env=None)

Display a verbose message using ``g.message -v``

Source: `/usr/local/grass86/etc/python/grass/script/core.py:873`

## verbosity() -> 'int'

Return the verbosity level selected by GRASS_VERBOSE

Source: `/usr/local/grass86/etc/python/grass/script/core.py:1849`

## version()

Get GRASS version as dictionary

Source: `/usr/local/grass86/etc/python/grass/script/core.py:2287`

## warning(msg, env=None)

Display a warning message using ``g.message -w``

Source: `/usr/local/grass86/etc/python/grass/script/core.py:913`

## write_command(*args, **kwargs)

Execute a module with standard input given by *stdin* parameter.

Source: `/usr/local/grass86/etc/python/grass/script/core.py:750`

