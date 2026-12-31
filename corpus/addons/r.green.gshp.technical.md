# r.green.gshp.technical

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.green/r.green.gshp`
> **Language**: make, python. Entry point: `r.green.gshp.technical/r.green.gshp.technical.py`.
> **Status**: local source; not necessarily published online.

Calculate the Ground Source Heat Pump technical potential using the ASHRAE method.

## Interface (from parser directives / C definitions)

Flags:

- `-d` Debug with intermediate maps

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| ground_conductivity |  | yes |  |  | Raster with depth-averaged ground thermal conductivity lambda [W m-1 K-1] |
| ground_diffusivity_rast |  | no |  |  | Raster with depth-averaged ground diffusivity [m2 day-1] |
| double | double | no |  | 0.086 | Value with depth-averaged ground diffusivity  [m2 day-1] |
| ground_temp_rast |  | no |  |  | Raster with the initial ground temperature T0 [degrees C] |
| double | double | no |  | 10. | Value with the initial ground temperature T0 [degrees C] |
| g_loads_6h_rast |  | no |  |  | Peak of the maximum 6 hourly ground loads [W] |
| double | double | no |  | 60. | Peak of the maximum 6 hourly ground loads [W] |
| g_loads_1m_rast |  | no |  |  | Month with the maximum ground loads [W] |
| double | double | no |  | 15. | Month with the maximum ground loads [W] |
| g_loads_1y_rast |  | no |  |  | Yearly average ground loads [W] |
| double | double | no |  | 5. | Yearly average ground loads [W] |
| double | double | no |  | 4200. | Fluid capacity Cp [J kg-1 K-1] |
| double | double | no |  | 0.050 | Fluid massflow  [kg s-1 kW-1] |
| double | double | no |  | 2. | Inlet temperature  [degrees C] |
| double | double | no |  | 0.06 | Borehole radius [m] |
| double | double | no |  | 1.52 | Internal convection coefficient [W m-2 K-1] |
| double | double | no |  | nan | Borehole thermal resistance [m K W-1] |
| double | double | no |  | 0.01365 | Borehole pipe inner radius [m] |
| double | double | no |  | 0.0167 | Borehole pipe outer radius [m] |
| double | double | no |  | 0.0511 | Center-to-center distance between pipes [m] |
| double | double | no |  | 0.42 | Pipe thermal conductivity [W m-1 K-1] |
| double | double | no |  | 1.52 | Grout thermal conductivity [W m-1 K-1] |
| double | double | no |  | 6.1 | Distance between boreholes heat exchanger |
| integer | integer | no |  | 2 | Number of borehole heat exchanger |
| double | double | no |  | 1.2 | Borefield aspect ratio |
| name | string | no |  |  | Name of output raster map with the geothermal length of the BHE [m] |
| name | string | no |  |  | Name of output raster map with the geothermal length of the BHE field [m] |

## Source map

- `libgshp/ashrae.py`: `exists@143`, `rename@149`, `ground_resistence@156`, `_log@215`, `r_ground_resistence@238`, `fluid_temperature_hp_outlet@388`, `r_fluid_temperature_hp_outlet@415`, `fluid_temperature_borehole@450`, `r_fluid_temperature_borehole@474`, `bh_resistence_convetive@506`, `bh_resistence_pipe@525`, `bh_resistence_grout@551`, `r_bh_resistence_grout@591`, `bh_resistence@633`, `r_bh_resistence@662`, `bhe_length@700`, `get_vars@753`, `r_bhe_length@794`, `distance_depth_ratio@838`, `r_distance_depth_ratio@852`, `log_dimless_time@871`, `r_log_dimless_time@894`, `_temperature_penality@924`, `_r_temperature_penality@984`, `_get_length@1103`, `_r_get_length@1139`, `temperature_penality@1196`, `r_temperature_penality@1233`, `field_length@1276`, `abs_diff_gt_tol@1349`, `r_field_length@1360`
- `libgshp/gpot.py`: `get_borehole_resistence@49`, `norm_time@69`, `r_norm_time@88`, `r_tc@125`, `norm_thermal_alteration@139`, `r_norm_thermal_alteration@155`, `power@180`, `r_power@208`, `r_energy@253`
- `libgshp/testsuite/test_gpot.py`: `assert_raster_no_difference@88`
- `r.green.gshp.technical/r.green.gshp.technical.py`: `main@336`
- `r.green.gshp.theoretical/r.green.gshp.theoretical.py`: `main@244`

