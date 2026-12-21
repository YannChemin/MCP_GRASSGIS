# grass.script.raster

See the source under the GRASS Python prefix (`etc/python/grass/script/raster/`).

class **MaskManager**(mask_name: 'str | None' = None, env: 'dict[str, str] | None' = None, remove: 'bool | None' = None)

Context manager for setting and managing 2D raster mask.

Source: `/usr/local/grass86/etc/python/grass/script/raster.py:297`

- **activate**(self) - Set mask in the given environment.
- **deactivate**(self) - Restore the previous mask state.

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

## mapcalc(exp, quiet=False, superquiet=False, verbose=False, overwrite=False, seed=None, nprocs=None, env=None, **kwargs)

Interface to r.mapcalc.

Source: `/usr/local/grass86/etc/python/grass/script/raster.py:111`

## mapcalc_start(exp, quiet=False, superquiet=False, verbose=False, overwrite=False, seed=None, nprocs=None, env=None, **kwargs)

Interface to r.mapcalc, doesn't wait for it to finish, returns Popen object.

Source: `/usr/local/grass86/etc/python/grass/script/raster.py:172`

## raster_history(map, overwrite=False, env=None)

Set the command history for a raster map to the command used to

Source: `/usr/local/grass86/etc/python/grass/script/raster.py:47`

## raster_info(map, env=None)

Return information about a raster map (interface to

Source: `/usr/local/grass86/etc/python/grass/script/raster.py:80`

## raster_what(map, coord, env=None, localized=False)

Interface to r.what

Source: `/usr/local/grass86/etc/python/grass/script/raster.py:245`

