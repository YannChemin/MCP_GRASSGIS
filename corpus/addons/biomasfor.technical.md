# biomasfor.technical

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.green/r.green.biomassfor`
> **Language**: make, python. Entry point: `r.green.biomassfor.technical/biomasfor.technical.py`.
> **Status**: local source; not necessarily published online.

Assess the technical biomass availability

## Interface (from parser directives / C definitions)

Flags:

- `-u` technical bioenergy can be considered to be spread uniformly over the entire surface or to be concentrated in accessible areas.

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| dtm | string | yes |  |  | Name of Digital terrain model map |
| slp_min_cc | double | no |  | 30. | Percent slope lower limit with Cable Crane |
| slp_max_cc | double | no |  | 100. | Percent slope higher limit with Cable Crane |
| dist_max_cc | double | no |  | 800. | Maximum distance with Cable Crane |
| slp_max_fw | double | no |  | 30. | Percent slope higher limit with Forwarder |
| dist_max_fw | double | no |  | 600. | Maximum distance with Forwarder |
| slp_max_cop | double | no |  | 30. | Percent slope higher limit with other techniques for Coppices |
| dist_max_cop | double | no |  | 600. | Maximum distance with other techniques for Coppices |
| energy_tops_hf | double | no |  | 0.49 | Energy for tops and branches in high forest in MWh/m³ |
| energy_cormometric_vol_hf | double | no |  | 1.97 | Energy for tops and branches for high forest in MWh/m³ |
| energy_tops_cop | double | no |  | 0.55 | Energy for tops and branches for Coppices in MWh/m³ |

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

