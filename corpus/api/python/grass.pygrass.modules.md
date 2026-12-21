# grass.pygrass.modules

See the source under the GRASS Python prefix (`etc/python/grass/pygrass/modules/`).

class **Module**(cmd, *args, **kargs)

This class is design to wrap/run/interact with the GRASS modules.

Source: `/usr/local/grass86/etc/python/grass/pygrass/modules/interface/module.py:333`

- **check**(self) - Check the correctness of the provide parameters
- **get_bash**(self) - Return a BASH representation of the Module.
- **get_dict**(self) - Return a dictionary that includes the name, all valid
- **get_python**(self) - Return a Python representation of the Module.
- **make_cmd**(self) - Create the command string that can be executed in a shell
- **run**(self) - Run the module
- **update**(self, *args, **kargs) - Update module parameters and selected object attributes.
- **wait**(self) - Wait for the module to finish. Call this method if

class **MultiModule**(module_list, sync=True, set_temp_region=False)

This class is designed to run a list of modules in serial in the provided order

Source: `/usr/local/grass86/etc/python/grass/pygrass/modules/interface/module.py:883`

- **get_modules**(self) - Return the list of modules that have been run in synchronous mode
- **run**(self) - Start the modules in the list. If ``self.finished_`` is set True
- **wait**(self) - Wait for all processes to finish. Call this method

class **ParallelModuleQueue**(nprocs=1)

This class is designed to run an arbitrary number of pygrass Module or

Source: `/usr/local/grass86/etc/python/grass/pygrass/modules/interface/module.py:22`

- **get**(self, num) - Get a Module object or list of Module objects from the queue
- **get_finished_modules**(self) - Return all finished processes that were run by this queue
- **get_max_num_procs**(self) - Return the maximum number of parallel Module processes
- **get_num_run_procs**(self) - Get the number of Module processes that are in the queue running
- **put**(self, module) - Put the next Module or MultiModule object in the queue
- **set_max_num_procs**(self, nprocs) - Set the maximum number of Module processes that should run
- **wait**(self) - Wait for all Module processes that are in the list to finish

