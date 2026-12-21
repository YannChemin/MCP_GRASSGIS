# grass.script.task

See the source under the GRASS Python prefix (`etc/python/grass/script/task/`).

- **ETREE_EXCEPTIONS** = `(<class 'xml.etree.ElementTree.ParseError'>, <class 'xml.parsers.expat.ExpatError'>)` 

- **PIPE** = `-1` 

## cmd_to_dict(cmd)

Extract a dictionary of parameters from the cmd list.

Source: `/usr/local/grass86/etc/python/grass/script/task.py:728`

## cmd_to_python_args(cmd)

Format parameters for Python calls, handling illegal keywords.

Source: `/usr/local/grass86/etc/python/grass/script/task.py:678`

## cmdlist_to_tuple(cmd)

Convert command list to tuple for run_command() and others

Source: `/usr/local/grass86/etc/python/grass/script/task.py:638`

## cmdstring_to_tuple(cmd)

Convert command string to tuple for run_command() and others

Source: `/usr/local/grass86/etc/python/grass/script/task.py:668`

## cmdtuple_to_list(cmd)

Convert command tuple to list.

Source: `/usr/local/grass86/etc/python/grass/script/task.py:608`

## command_info(cmd)

Returns meta information for any GRASS command as dictionary

Source: `/usr/local/grass86/etc/python/grass/script/task.py:533`

## convert_xml_to_utf8(xml_text)

(no docstring)

Source: `/usr/local/grass86/etc/python/grass/script/task.py:415`

## get_interface_description(cmd)

Returns the XML description for the GRASS cmd (force text encoding to

Source: `/usr/local/grass86/etc/python/grass/script/task.py:438`

class **grassTask**(path=None, blackList=None)

This class holds the structures needed for filling by the parser

Source: `/usr/local/grass86/etc/python/grass/script/task.py:35`

- **define_first**(self) - Define first parameter
- **get_cmd**(self, ignoreErrors=False, ignoreRequired=False, ignoreDefault=True) - Produce an array of command name and arguments for feeding
- **get_cmd_error**(self) -> list[str] - Get error string produced by get_cmd(ignoreErrors = False)
- **get_description**(self, full=True) - Get module's description
- **get_error_msg**(self) - Get error message ('' for no error)
- **get_flag**(self, aFlag) - Find and return a flag by name
- **get_keywords**(self) - Get module's keywords
- **get_list_flags**(self, element='name') - Get list of flags
- **get_list_params**(self, element='name') - Get list of parameters
- **get_name**(self) - Get task name
- **get_options**(self) - Get options
- **get_param**(self, value, element='name', raiseError=True) - Find and return a param by name
- **has_required**(self) - Check if command has at least one required parameter
- **set_flag**(self, aFlag, aValue, element='value') - Enable / disable flag.
- **set_options**(self, opts) - Set flags and parameters
- **set_param**(self, aParam, aValue, element='value') - Set param value/values.

## parse_interface(name, parser=<class 'grass.script.task.processTask'>, blackList=None)

Parse interface of given GRASS module

Source: `/usr/local/grass86/etc/python/grass/script/task.py:501`

class **processTask**(tree, task=None, blackList=None)

A ElementTree handler for the --interface-description output,

Source: `/usr/local/grass86/etc/python/grass/script/task.py:276`

- **_get_node_text**(self, node, tag, default='') - Get node text
- **_process_flags**(self) -> None - Process flags
- **_process_module**(self) - Process module description
- **_process_params**(self) -> None - Process parameters
- **get_task**(self) - Get grassTask instance

