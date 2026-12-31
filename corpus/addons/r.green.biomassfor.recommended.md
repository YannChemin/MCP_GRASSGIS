# r.green.biomassfor.recommended

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.green/r.green.biomassfor`
> **Language**: make, python. Entry point: `r.green.biomassfor.recommended/r.green.biomassfor.recommended.py`.
> **Status**: local source; not necessarily published online.

Estimates potential bioenergy according to environmental restriction

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| hfmap |  |  |  |  | Bioenergy potential map for High Forest in MWh/m3 |
| cmap | string | yes |  |  | Bioenergy potential map for Coppice in MWh/m3 |
| name | string | yes |  |  | Basename for final recommended maps of bioenergy (HF,CC and total) |
| management | string | yes |  |  | Map of forest management (1: high forest, 2:coppice) |
| treatment | string | yes |  |  | Map of forest treatment (1: final felling, 2:thinning) |
| restrictions | string | no |  |  | Area with absolute restrictions (protected areas, urban parks etc.) |
| hydro | string | no |  |  | Rivers network |
| buffer_hydro | integer | no |  | 0 | Buffer area for rivers |
| zone_less | string | no |  |  | Civic use |
| energy_tops_hf | double |  |  | 0.49 | Energy for tops and branches in high forest in MWh/m3 |
| energy_cormometric_vol_hf | double |  |  | 1.97 | Energy for tops and branches for high forest in MWh/m3 |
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

