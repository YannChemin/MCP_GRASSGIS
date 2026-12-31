# grass.script.core

See the source under the GRASS Python prefix (`etc/python/grass/script/core/`).

- **PIPE** = `-1` 

class **Popen**(args, **kwargs)

Execute a child program in a new process.

Source: `/usr/local/grass87/etc/python/grass/script/core.py:51`

- **stdin**(property) - property

- **STDOUT** = `-2` 

- **TYPE_CHECKING** = `False` 

## call(*args, **kwargs)

(no docstring)

Source: `/usr/local/grass87/etc/python/grass/script/core.py:143`

## compare_key_value_text_files(filename_a, filename_b, sep=':', val_sep=',', precision=1e-06, proj=False, units=False)

Compare two key-value text files

Source: `/usr/local/grass87/etc/python/grass/script/core.py:1295`

## create_environment(gisdbase, location, mapset, env=None)

Creates environment to be passed in run_command for example.

Source: `/usr/local/grass87/etc/python/grass/script/core.py:2401`

## create_location(*args, **kwargs)

(no docstring)

Source: `/usr/local/grass87/etc/python/grass/script/core.py:1935`

## create_mapset(path: 'str | os.PathLike | None' = None, /, *, name: 'str | None' = None, overwrite: 'bool' = False, initialize_db: 'bool' = True, env: '_Env' = None) -> 'None'

Create a new mapset in an existing project

Source: `/usr/local/grass87/etc/python/grass/script/core.py:2147`

## create_project(path, name=None, *, crs=None, epsg=None, proj4=None, filename=None, pack=None, wkt=None, datum=None, datum_trans=None, description=None, desc=None, overwrite=False)

Create new project

Source: `/usr/local/grass87/etc/python/grass/script/core.py:1945`

## debug(msg, debug=1, env=None)

Display a debugging message using ``g.message -d``.

Source: `/usr/local/grass87/etc/python/grass/script/core.py:852`

## debug_level(force: 'bool' = False, *, env: '_Env' = None)

(no docstring)

Source: `/usr/local/grass87/etc/python/grass/script/core.py:2328`

## del_temp_region()

Unsets WIND_OVERRIDE and removes any region named by it.

Source: `/usr/local/grass87/etc/python/grass/script/core.py:1557`

## error(msg, env=None)

Display an error message using ``g.message -e``

Source: `/usr/local/grass87/etc/python/grass/script/core.py:926`

## exec_command(prog, flags='', overwrite=False, quiet=False, verbose=False, superquiet=False, env=None, **kwargs)

Interface to os.execvpe(), but with the make_command() interface.

Source: `/usr/local/grass87/etc/python/grass/script/core.py:797`

## fatal(msg, env=None)

Display an error message using ``g.message -e``, then abort or raise

Source: `/usr/local/grass87/etc/python/grass/script/core.py:940`

## feed_command(*args, **kwargs)

Passes all arguments to :func:`start_command()`, but also adds

Source: `/usr/local/grass87/etc/python/grass/script/core.py:651`

## find_file(name: 'str', element: 'str' = 'cell', mapset: 'str | None' = None, env=None)

Returns the output from running g.findfile as a

Source: `/usr/local/grass87/etc/python/grass/script/core.py:1573`

## find_program(pgm, *args, env: '_Env' = None)

Attempt to run a program, with optional arguments.

Source: `/usr/local/grass87/etc/python/grass/script/core.py:1875`

## get_capture_stderr()

Return True if stderr is captured, False otherwise.

Source: `/usr/local/grass87/etc/python/grass/script/core.py:1019`

## get_commands(*, env=None)

Create list of available GRASS commands to use when parsing

Source: `/usr/local/grass87/etc/python/grass/script/core.py:194`

## get_raise_on_error()

Return True if a :py:exc:`~grass.exceptions.ScriptError` exception is raised

Source: `/usr/local/grass87/etc/python/grass/script/core.py:977`

## get_real_command(cmd)

Returns the real file command for a module (cmd)

Source: `/usr/local/grass87/etc/python/grass/script/core.py:260`

## gisenv(env: '_Env | None' = None) -> 'KeyValue[str | None]'

Returns the output from running g.gisenv (with no arguments), as a

Source: `/usr/local/grass87/etc/python/grass/script/core.py:1360`

## handle_errors(returncode, result, args, kwargs, handler=None, stderr=None, exception=None, env=None)

Error handler for :func:`run_command()` and similar functions

Source: `/usr/local/grass87/etc/python/grass/script/core.py:370`

## info(msg, env=None)

Display an informational message using ``g.message -i``

Source: `/usr/local/grass87/etc/python/grass/script/core.py:886`

## legal_name(s: 'str') -> 'bool'

Checks if the string contains only allowed characters.

Source: `/usr/local/grass87/etc/python/grass/script/core.py:2362`

## list_grouped(type, pattern=None, check_search_path=True, exclude=None, flag='', env=None)

List of elements grouped by mapsets.

Source: `/usr/local/grass87/etc/python/grass/script/core.py:1696`

## list_pairs(type, pattern=None, mapset=None, exclude=None, flag='', env=None)

List of elements as pairs

Source: `/usr/local/grass87/etc/python/grass/script/core.py:1672`

## list_strings(type, pattern=None, mapset=None, exclude=None, flag='', env=None)

List of elements as strings.

Source: `/usr/local/grass87/etc/python/grass/script/core.py:1636`

## locn_is_latlong(env: '_Env | None' = None) -> 'bool'

Tests if location is lat/long. Value is obtained

Source: `/usr/local/grass87/etc/python/grass/script/core.py:1382`

## make_command(prog, flags='', overwrite=False, quiet=False, verbose=False, superquiet=False, errors=None, **options) -> 'list[str]'

Return a list of strings suitable for use as the args parameter to

Source: `/usr/local/grass87/etc/python/grass/script/core.py:292`

## mapsets(search_path=False, env=None)

List available mapsets

Source: `/usr/local/grass87/etc/python/grass/script/core.py:1915`

## message(msg, flag=None, env=None)

Display a message using `g.message`

Source: `/usr/local/grass87/etc/python/grass/script/core.py:830`

## overwrite() -> 'bool'

Return True if existing files may be overwritten

Source: `/usr/local/grass87/etc/python/grass/script/core.py:1843`

## parse_color(val: 'str', dflt: 'tuple[float, float, float] | None' = None) -> 'tuple[float, float, float] | None'

Parses the string "val" as a GRASS colour, which can be either one of

Source: `/usr/local/grass87/etc/python/grass/script/core.py:1809`

## parse_command(*args, **kwargs)

Passes all arguments to read_command, then parses the output

Source: `/usr/local/grass87/etc/python/grass/script/core.py:694`

## parser() -> 'tuple[dict[str, str], dict[str, bool]]'

Interface to g.parser, intended to be run from the top-level, e.g.:

Source: `/usr/local/grass87/etc/python/grass/script/core.py:1062`

## percent(i, n, s, env=None)

Display a progress info message using ``g.message -p``

Source: `/usr/local/grass87/etc/python/grass/script/core.py:896`

## pipe_command(*args, **kwargs)

Passes all arguments to :func:`start_command()`, but also adds

Source: `/usr/local/grass87/etc/python/grass/script/core.py:625`

## popen_args_command(prog, flags='', overwrite=False, quiet=False, verbose=False, superquiet=False, **kwargs)

Split tool name and parameters from Popen parameters

Source: `/usr/local/grass87/etc/python/grass/script/core.py:474`

- **raise_on_error** = `False` 

## read_command(*args, **kwargs)

Passes all arguments to :func:`~grass.script.core.pipe_command`, then waits for

Source: `/usr/local/grass87/etc/python/grass/script/core.py:665`

## region(region3d=False, complete=False, env=None)

Returns the output from running "g.region -gu", as a

Source: `/usr/local/grass87/etc/python/grass/script/core.py:1395`

## region_env(region3d: 'bool' = False, flags: 'str | None' = None, env: '_Env | None' = None, **kwargs) -> 'str'

Returns region settings as a string which can used as

Source: `/usr/local/grass87/etc/python/grass/script/core.py:1444`

## run_command(*args, **kwargs)

Execute a module synchronously

Source: `/usr/local/grass87/etc/python/grass/script/core.py:569`

## sanitize_mapset_environment(env)

Remove environmental variables relevant only

Source: `/usr/local/grass87/etc/python/grass/script/core.py:2388`

## set_capture_stderr(capture=True)

Enable capturing standard error output of modules and print it.

Source: `/usr/local/grass87/etc/python/grass/script/core.py:987`

## set_raise_on_error(raise_exp=True)

Define behavior on fatal error (:py:func:`~grass.script.core.fatal` called)

Source: `/usr/local/grass87/etc/python/grass/script/core.py:962`

## start_command(prog, flags='', overwrite=False, quiet=False, verbose=False, superquiet=False, **kwargs) -> 'Popen'

Returns a :class:`~grass.script.core.Popen` object with the command created by

Source: `/usr/local/grass87/etc/python/grass/script/core.py:508`

## tempdir(env=None)

Returns the name of a temporary dir, created with g.tempfile.

Source: `/usr/local/grass87/etc/python/grass/script/core.py:1130`

## tempfile(create=True, env=None)

Returns the name of a temporary file, created with g.tempfile.

Source: `/usr/local/grass87/etc/python/grass/script/core.py:1112`

## tempname(length: 'int', lowercase: 'bool' = False) -> 'str'

Generate a GRASS and SQL compliant random name starting with ``tmp_``

Source: `/usr/local/grass87/etc/python/grass/script/core.py:1142`

## use_temp_region()

Copies the current region to a temporary region with "g.region save=",

Source: `/usr/local/grass87/etc/python/grass/script/core.py:1544`

## verbose(msg, env=None)

Display a verbose message using ``g.message -v``

Source: `/usr/local/grass87/etc/python/grass/script/core.py:876`

## verbosity() -> 'int'

Return the verbosity level selected by GRASS_VERBOSE

Source: `/usr/local/grass87/etc/python/grass/script/core.py:1852`

## version()

Get GRASS version as dictionary

Source: `/usr/local/grass87/etc/python/grass/script/core.py:2305`

## warning(msg, env=None)

Display a warning message using ``g.message -w``

Source: `/usr/local/grass87/etc/python/grass/script/core.py:916`

## write_command(*args, **kwargs)

Execute a module with standard input given by *stdin* parameter.

Source: `/usr/local/grass87/etc/python/grass/script/core.py:753`

