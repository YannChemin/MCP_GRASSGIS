# r.sim.terrain.archived

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/baharmon/landscape_evolution`
> **Language**: make, python. Entry point: `scripts/sandbox/archive/r.sim.terrain.archived.py`.
> **Status**: local source; not necessarily published online.

Dynamic landscape evolution model

## Interface (from parser directives / C definitions)

Flags:

- `-f` Fill depressions

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| elevation |  | yes |  |  |  |
| runs | string | yes | no | event | Run for a single rainfall event or a series of events |
| mode | string | yes | no | simwe_mode | SIMWE erosion deposition, USPED transport limited, or RUSLE 3D detachment limited mode |
| rain_intensity | integer | no | no | 50 | Rainfall intensity in mm/hr |
| rain_duration | integer | no | no | 60 | Total duration of storm event in minutes |
| precipitation |  | no |  |  | Name of input precipitation file |
| k_factor |  | no |  |  | Soil erodibility factor |
| k_factor_value | double |  | no | 0.25 | Soil erodibility constant |
| c_factor |  | no |  |  | Land cover factor |
| c_factor_value | double |  | no | 0.1 | Land cover constant |
| m | double |  | no | 1.5 | Water flow exponent |
| n | double |  | no | 1.2 | Slope exponent |
| walkers | integer |  | no | 1000000 | Number of walkers (max = 7000000) |
| runoff |  | no |  |  | Runoff coefficient (0.6 for bare earth, 0.35 for grass or crops, 0.5 for shrubs and trees, 0.25 for forest, 0.95 for roads) |
| runoff_value | double |  | no | 0.35 | Runoff coefficient (0.6 for bare earth, 0.35 for grass or crops, 0.5 for shrubs and trees, 0.25 for forest, 0.95 for roads) |
| mannings |  | no |  |  | Manning's roughness coefficient |
| mannings_value | double |  | no | 0.04 | Manning's roughness coefficient |
| detachment |  | no |  |  | Detachment coefficient |
| detachment_value | double |  | no | 0.01 | Detachment coefficient |
| transport |  | no |  |  | Transport coefficient |
| transport_value | double |  | no | 0.01 | Transport coefficient |
| shearstress |  | no |  |  | Shear stress coefficient |
| shearstress_value | double |  | no | 0.0 | Shear stress coefficient |
| density |  | no |  |  | Sediment mass density in g/cm^3 |
| density_value | double |  | no | 1.4 | Sediment mass density in g/cm^3 |
| mass |  | no |  |  | Mass of sediment per unit area in kg/m^2 |
| mass_value | double |  | no | 116. | Mass of sediment per unit area in kg/m^2 |
| grav_diffusion | double |  | no | 0.1 | Gravitational diffusion coefficient in m^2/s |
| erdepmin | double |  | no | -0.5 | Minimum values for erosion-deposition in kg/m^2s |
| erdepmax | double |  | no | 0.5 | Maximum values for erosion-deposition in kg/m^2s |
| fluxmax | double |  | no | 0.5 | Maximum values for sediment flux in kg/ms |
| start | string | yes | no | 2016-01-01 00:00:00 | Start time in year-month-day hour:minute:second format |
| rain_interval | integer | yes | no | 1 | Time interval between evolution events in minutes |
| temporaltype |  | yes |  | absolute |  |
| threads | integer | no | no | 1 | Number of threads for multiprocessing |
| elevation_timeseries |  | yes |  | elevation_timeseries |  |
| depth_timeseries |  | no |  | depth_timeseries |  |
| erdep_timeseries |  | no |  | erdep_timeseries |  |
| flux_timeseries |  | no |  | flux_timeseries |  |
| difference_timeseries |  | no |  | difference_timeseries |  |

## Source map

- `r.sim.terrain.py`: `main@419`, `cleanup@1987`
- `scripts/bragg_simulations.py`: `main@37`, `simulate@97`, `create_environments@101`, `parallel_simulations@121`, `getEnvironment@130`, `dependencies@148`, `cleanup@158`
- `scripts/dynamic_simulations.py`: `main@38`, `simulate@98`, `create_environments@102`, `parallel_simulations@134`, `getEnvironment@143`, `dependencies@161`, `cleanup@171`
- `scripts/render_sample_data.py`: `main@71`, `render_region_2d@88`, `render_subregion_2d@567`, `render_fortbragg_2d@821`, `render_region_3d@940`, `render_fortbragg_3d@1059`, `render_legends@1103`, `render_map_elements@1211`, `cleanup@1258`
- `scripts/render_simulations.py`: `main@74`, `render_region_2d@89`, `render_subregion_2d@253`, `render_fortbragg_2d@417`, `render_region_3d@471`, `render_legends@567`, `dependencies@648`, `cleanup@669`
- `scripts/sandbox/archive/dynamic_rusle.py`: `main@36`, `simulate@74`, `create_environments@78`, `parallel_simulations@110`, `getEnvironment@119`, `dependencies@137`, `cleanup@147`
- `scripts/sandbox/archive/dynamic_usped.py`: `main@36`, `simulate@76`, `create_environments@80`, `parallel_simulations@112`, `getEnvironment@121`, `dependencies@139`, `cleanup@149`
- `scripts/sandbox/archive/r.sim.terrain.archived.py`: `main@432`, `cleanup@2644`
- `scripts/sandbox/archive/steady_state_simulations.py`: `main@39`, `simulate@130`, `create_environments@134`, `parallel_simulations@166`, `getEnvironment@175`, `dependencies@193`, `cleanup@203`
- `scripts/steady_state_simulation.py`: `main@36`, `simulate@79`, `create_environments@83`, `parallel_simulations@115`, `getEnvironment@124`, `dependencies@142`, `cleanup@152`

