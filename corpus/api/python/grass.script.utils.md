# grass.script.utils

See the source under the GRASS Python prefix (`etc/python/grass/script/utils/`).

class **KeyValue**(/, *args, **kwargs)

A general-purpose key-value store.

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:232`


- **TYPE_CHECKING** = `False` 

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

## clock()

Return time counter to measure performance for chunks of code.

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:642`

## decode(bytes_: 'AnyStr', encoding: 'str | None' = None) -> 'str'

Decode bytes with default locale and return (unicode) string

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:270`

## diff_files(filename_a: 'FileDescriptorOrPath', filename_b: 'FileDescriptorOrPath') -> 'list[str]'

Diffs two text files and returns difference.

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:175`

## encode(string: 'AnyStr', encoding: 'str | None' = None) -> 'bytes'

Encode string with default locale and return bytes with that encoding

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:298`

## float_or_dms(s) -> 'float'

Convert DMS to float.

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:47`

## get_lib_path(modname, libname=None)

Return the path of the libname contained in the module.

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:508`

## get_num_suffix(number, max_number)

Returns formatted number with number of padding zeros

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:438`

## legalize_vector_name(name, fallback_prefix: 'str | None' = 'x') -> 'str'

Make *name* usable for vectors, tables, and columns

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:650`

## natural_sort(items)

Returns sorted list using natural sort

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:481`

## naturally_sort(items, key=None)

Sorts lists using natural sort

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:495`

## naturally_sorted(items, key=None)

Returns sorted list using natural sort

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:488`

## parse_key_val(s: 'AnyStr', sep: 'str' = '=', dflt: 'T | None' = None, val_type: 'Callable[[str], T] | None' = None, vsep: 'str | None' = None) -> 'KeyValue[str | T] | KeyValue[T | None] | KeyValue[T] | KeyValue[str | T | None]'

Parse a string into a dictionary, where entries are separated

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:371`

## resolve_nprocs(nprocs: 'int | str | None' = None, env=None) -> 'int'

Resolve G_OPT_M_NPROCS into a worker count.

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:125`

## separator(sep: 'str') -> 'str'

Returns separator from G_OPT_F_SEP appropriately converted

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:77`

## set_path(modulename, dirname=None, path='.')

Set sys.path looking in the local directory GRASS directories.

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:561`

## split(s)

Same shlex.split() func on all OS platforms

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:454`

## text_to_string(text: 'AnyStr', encoding: 'str | None' = None) -> 'str'

Convert text to str. Useful when passing text into environments,

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:327`

## try_remove(path: 'StrOrBytesPath') -> 'None'

Attempt to remove a file; no exception is generated if the

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:192`

## try_rmdir(path: 'StrOrBytesPath') -> 'None'

Attempt to remove a directory; no exception is generated if the

Source: `/usr/local/grass86/etc/python/grass/script/utils.py:204`

