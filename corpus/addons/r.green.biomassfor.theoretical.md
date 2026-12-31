# r.green.biomassfor.theoretical

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.green/r.green.biomassfor`
> **Language**: make, python. Entry point: `r.green.biomassfor.theoretical/r.green.biomassfor.theoretical.py`.
> **Status**: local source; not necessarily published online.

Estimates potential bioenergy depending on forest increment, forest management and forest treatment

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| forest | string |  |  |  | Name of vector parcel map |
| boundaries | string |  |  |  | Name of vector boundaries map (boolean map) |
| energy_tops_hf | double |  |  | 0.49 | Energy for tops and branches in high forest in MWh/m3 |
| forest_column_increment | string |  |  | increment | Vector field of increment |
| forest_column_yield_surface | string |  |  | yield_surface | Vector field of stand surface (ha) |
| forest_column_management | string |  |  | management | Vector field of forest management (1: high forest, 2:coppice) |
| forest_column_treatment | string |  |  | treatment | Vector field of forest treatment (1: final felling, 2:thinning) |
| name | string |  |  | biomassfor | Basename for potential bioenergy (HF,CC and total) |
| energy_cormometric_vol_hf | double |  |  | 1.97 | Energy for the whole tree in high forest (tops, branches and stem) in MWh/m3 |
| energy_tops_cop | double |  |  | 0.55 | Energy for tops and branches for Coppices in MWh/m3 |

## Source map

- `libforest/financial.py`: `revenues@21`, `productivity@62`, `costs@356`, `net_revenues@446`
- `libforest/harvesting.py`: `combination@25`, `slope_computation@69`, `yield_pix_process@85`
- `r.green.biomassfor.co2/r.green.biomassfor.co2.py`: `yield_pix_process@266`, `avoided_CO2_emission@287`, `main@875`
- `r.green.biomassfor.financial/r.green.biomassfor.financial.py`: `main@372`
- `r.green.biomassfor.impact/r.green.biomassfor.impact.py`: `remove_map@390`, `yield_pix_process@440`, `fertility_maintenance@475`, `soil_water_protection@542`, `biodiversity_maintenance@751`, `sustainable_bioenergy@761`, `avoided_CO2_emission@770`, `fire_risk_reduction@1358`, `recreational_improvement@1374`, `tev@1394`, `main@1476`
- `r.green.biomassfor.legal/r.green.biomassfor.legal.py`: `main@102`
- `r.green.biomassfor.recommended/r.green.biomassfor.recommended.py`: `main@115`
- `r.green.biomassfor.technical/biomasfor.technical.py`: `main@123`
- `r.green.biomassfor.technical/r.green.biomassfor.technical.py`: `remove_map@197`, `main@212`
- `r.green.biomassfor.theoretical/r.green.biomassfor.theoretical.py`: `main@102`

