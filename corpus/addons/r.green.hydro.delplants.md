# r.green.hydro.delplants

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.green/r.green.hydro`
> **Language**: make, python. Entry point: `r.green.hydro.delplants/r.green.hydro.delplants.py`.
> **Status**: local source; not necessarily published online.

Delete segments where there is an existing plant

## Interface (from parser directives / C definitions)

Flags:

- `-d` Debug with intermediate maps

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| hydro |  | yes |  |  | Name of the vector map with the points (intake and restitution) of hydropower plants |
| hydro_layer |  | no |  | 1 | Name of the vector map layer of the hydropower plants, with the following attributes: kind_label (intake/restitution), discharge [m3/s], id_point, id_plant |
| river |  | yes |  |  | Name of the vector map with the streams |
| output_streams | string | yes |  |  | Name of the vector map with the stream segments without plants |
| output_plants | string | no |  |  | Name of the vector map with the stream segments of the existing plants |
| hydro_kind_intake | string | no |  | intake | Value contained in the column kind_label that indicates the plant is an intake |
| hydro_kind_turbine | string | no |  | restitution | Value contained in the column kind_label that indicates the plant is a restitution |
| other |  | no |  |  | Name of the vector map with points (intake and restitution) of other plants such as irrigation, acqueducts, etc. |
| other_layer |  | no |  | 1 | Name of the vector map layer of other plants, with the following attributes: kind_label (intake/restitution), discharge [m3/s], id_point, id_plant |
| other_kind_intake | string | no |  | intake | Value contained in the column kind_label that indicates the plant is an intake |
| other_kind_turbine | string | no |  | restitution | Value contained in the column kind_label that indicates the plant is a restitution |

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

