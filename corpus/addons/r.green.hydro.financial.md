# r.green.hydro.financial

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.green/r.green.hydro`
> **Language**: make, python. Entry point: `r.green.hydro.financial/r.green.hydro.financial.py`.
> **Status**: local source; not necessarily published online.

Assess the financial costs and values

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| plant |  | yes |  |  | Name of the input vector map with the segments of the plants |
| struct |  | yes |  |  | Name of the input vector map with the structure of the plants |
| plant_layer |  | no |  | 1 | Name of the vector map layer of the segments |
| struct_layer |  | no |  | 1 | Name of the vector map layer of the structure of the plants |
| struct_column_id | string | no |  | plant_id | Table of the struct map: column name with plant id |
| struct_column_power | string | no |  | power | Table of the struct map: column name with power value |
| struct_column_head | string | no |  | gross_head | Table of the struct map: column name with head value |
| struct_column_side | string | no |  | side | Table of the struct map: column name with the strings that define the side of the plant |
| struct_column_kind | string | no |  | kind | Table of the struct map: column name with the strings that define if it's a derivation channel or a penstock |
| struct_kind_intake | string | no |  | conduct | Table of the structures map: Value contained in the column 'kind' which corresponds to the derivation channel |
| struct_kind_turbine | string | no |  | penstock | Table of the structures map: Value contained in the column 'kind' which corresponds to the penstock |
| plant_column_id |  | no |  | plant_id | Table of the plants map: Column name with the plant id |
| plant_basename | string | no |  | case1 | Table of the plants map: basename of the columns that will be added to the input plants vector map |
| interest_rate | double | no |  | 0.03 | Interest rate value |
| gamma_comp | double | no |  | 1.25 | Coefficient |
| life | double | no |  | 30 | Life of the hydropower plant [year] |
| landvalue |  | no |  |  | Name of the raster map with the land value [currency/ha] |
| tributes |  | no |  |  | Name of the raster map with the tributes [currency/ha] |
| stumpage |  | no |  |  | Name of the raster map with the stumpage value [currency/ha] |
| rotation |  | no |  |  | Name of the raster map with the rotation period per landuse type [year] |
| age |  | no |  |  | Name of the raster map with the average age [year] |
| landuse |  | no |  |  | Name of the raster map with the landuse categories |
| rules_landvalue | string | no |  |  | Rule file for the reclassification of the landuse to associate a value for each landuse [currency/ha] |
| rules_tributes | string | no |  |  | Rule file for the reclassification of the landuse to associate a tribute rate for each landuse [currency/ha] |
| rules_stumpage | string | no |  |  | Rule file for the reclassification of the landuse to associate a stumpage value for each landuse [currency/ha] |
| rules_rotation | string | no |  |  | Rule file for the reclassification of the landuse to associate a rotation value for each landuse [year] |
| rules_age | string | no |  |  | Rule file for the reclassification of the landuse to associate an age for each landuse [year] |
| width | double | no |  | 2. | Width of the excavation works [m] |
| depth | double | no |  | 2. | Depth of the excavation works [m] |
| slope_limit | double | no |  | 50. | Slope limit, above this limit the cost will be equal to the maximum [degree] |
| min_exc |  | no |  |  | Minimum excavation costs [currency/mc] |
| max_exc |  | no |  |  | Maximum excavation costs [currency/mc] |
| slope |  | yes |  |  | Slope raster map |
| rules_min_exc | string | no |  |  | Rule file for the reclassification of the landuse to associate a minimum excavation cost for each landuse [currency/mc]. |
| rules_max_exc | string | no |  |  | Rule file for the reclassification of the landuse to associate a maximum excavation cost for each landuse [currency/mc]. |
| alpha_em | double | no |  | 0.56 | Electro-mechanical costs alpha parameter, default values taken from Aggidis et al. 2010 |
| beta_em | double | no |  | -0.112 | Electro-mechanical costs beta parameter, default values taken from Aggidis et al. 2010 |
| gamma_em | double | no |  | 15600.0 | Electro-mechanical costs gamma parameter, default values taken from Aggidis et al. 2010 |
| const_em | double | no |  | 0. | Electro-mechanical costs constant value, default values taken from Aggidis et al. 2010 |
| lc_pipe | double |  |  | 310. | Supply and installation linear cost for the pipeline [currency/m] |
| lc_electro | double |  |  | 250. | Supply and installation linear cost for the electroline [currency/m] |
| electro |  | yes |  |  | Name of the vector map with the electric grid |
| electro_layer |  | no |  | 1 | Vector map layer of the grid |
| elines |  | no |  |  | Output name of the vector map with power lines |
| alpha_station | double |  |  | 0.52 | Power station costs are assessed as a fraction of the Electro-mechanical costs |
| alpha_inlet | double |  |  | 0.38 | Inlet costs are assessed as a fraction of the Electro-mechanical costs |
| grid | double |  |  | 50000 | Cost for grid connection |
| general | double |  |  | 0.15 | Factor for general expenses |
| hindrances | double |  |  | 0.1 | Factor for hindrances expenses |
| cost_maintenance_per_kw | double |  |  | 7000. | Maintenace costs per kW |
| alpha_maintenance | double |  |  | 0.05 | Alpha coefficient to assess the maintenance costs |
| beta_maintenance | double |  |  | 0.45 | Beta coefficient to assess the maintenance costs |
| const_maintenance | double |  |  | 0. | Constant to assess the maintenance costs |
| energy_price | double |  |  | 0.1 | Energy price per kW [currency/kW] |
| eta | double |  |  | 0.81 | Efficiency of electro-mechanical components |
| operative_hours | double |  |  | 3392. | Number of operative hours per year [hours/year] |
| const_revenue | double |  |  | 0. | Constant to assess the revenues |
| output_struct |  | yes |  |  | Name of the output vector map: plants' structure including the main costs in the table |
| compensation |  | no |  |  | Output raster map with the compensation values |
| excavation |  | no |  |  | Output raster map with the excavation costs |
| upper |  | no |  |  | Output raster map with the value upper part of the soil |

## Source map

- `libhydro/basin.py`: `discharge_sum@46`, `E_hydro@61`, `check_new@75`, `write_results2newvec@326`, `add_results2shp@427`, `init_basins@453`, `check_compute_drain_stream@468`, `check_compute_basin_stream@508`, `build_network@548`, `area_of_basins@588`, `area_of_watershed@598`, `fill_energyown@607`, `fill_discharge_tot@618`, `fill_discharge_own@642`, `fill_Eup@654`, `fill_basins@676`, `compute_river_discharge@707`, `dtm_corr@753`
- `libhydro/optimal.py`: `f@45`, `find_s_z@58`, `min_len_plant_z@67`, `find_s@101`, `min_len_plant@113`, `check_multilines@159`, `build_array@176`, `find_optimal@210`, `recursive_plant@217`, `check_plant@257`, `check_segments@357`, `find_segments@411`, `write_plants@452`, `write_points@495`, `conv_segpoints@540`
- `libhydro/plant.py`: `power2energy@41`, `closest@59`, `isinverted@91`, `not_overlaped@96`, `sort_by_elev@106`, `sort_by_west2east@115`, `splitline@124`, `read_plants@143`, `write_plants@189`, `write_structures@208`
- `r.green.hydro.closest/r.green.hydro.closest.py`: `get_new_points@58`, `main@89`
- `r.green.hydro.delplants/r.green.hydro.delplants.py`: `main@128`
- `r.green.hydro.discharge/r.green.hydro.discharge.py`: `compute_a@202`, `compute_q@233`, `regione_veneto@251`, `main@263`
- `r.green.hydro.financial/r.green.hydro.financial.py`: `rname@534`, `check_raster_or_landuse@538`, `upper_value@562`, `compensation_cost@571`, `excavation_cost@595`, `vmapcalc2@617`, `get_cnames@626`, `vcolcalc@643`, `electromechanical_cost@701`, `col_exist@732`, `linear_cost@744`, `get_electro_length@766`, `get_gamma_NPV@824`, `group_by@835`, `max_NPV@929`, `economic2segment@933`, `write2struct@1003`, `main@1037`
- `r.green.hydro.optimal/r.green.hydro.optimal.py`: `main@147`
- `r.green.hydro.planning/r.green.hydro.planning.py`: `set_new_region@232`, `set_old_region@237`, `main@252`
- `r.green.hydro.recommended/r.green.hydro.recommended.py`: `set_new_region@230`, `set_old_region@235`, `main@250`
- `r.green.hydro.structure/r.green.hydro.structure.py`: `main@160`
- `r.green.hydro.technical/r.green.hydro.technical.py`: `add_columns@270`, `diam_pen@278`, `losses_Colebrooke@294`, `losses_Strickler@344`, `singular_losses@389`, `compute_losses@411`, `compute_power@560`, `load_turbines@649`, `turb_char@700`, `main@720`
- `r.green.hydro.theoretical/r.green.hydro.theoretical.py`: `main@138`

