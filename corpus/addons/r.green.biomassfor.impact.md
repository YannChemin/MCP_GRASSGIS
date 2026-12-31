# r.green.biomassfor.impact

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.green/r.green.biomassfor`
> **Language**: make, python. Entry point: `r.green.biomassfor.impact/r.green.biomassfor.impact.py`.
> **Status**: local source; not necessarily published online.

Calculates impact and multifunctionality values

## Interface (from parser directives / C definitions)

Flags:

- `-r` Remove all operational maps

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| forest | string | yes |  |  | Name of vector parcel map |
| boundaries | string | yes |  |  | Name of vector boundaries map (boolean map) |
| forest_column_yield | string | yes |  |  | Vector field of yield |
| forest_column_yield_surface | string | yes |  |  | Vector field of stand surface (ha) |
| forest_column_management | string | yes |  |  | Vector field of forest management (1: high forest, 2:coppice) |
| forest_column_treatment | string | yes |  |  | Vector field of forest treatment (1: final felling, 2:thinning) |
| forest_roads | string | yes |  |  | Vector map of forest roads |
| forest_column_roughness | string | no |  |  | Vector field of roughness |
| rivers | string | no |  |  | Vector map of rivers |
| lakes | string | no |  |  | Vector map of lakes |
| energy_tops_hf | double |  |  | 0.49 | Energy for tops and branches in high forest in MWh/m3 |
| energy_cormometric_vol_hf | double |  |  | 1.97 | Energy for tops and branches for high forest in MWh/m3 |
| energy_tops_cop | double |  |  | 0.55 | Energy for tops and branches for Coppices in MWh/m3 |
| energy_map |  | yes |  |  | Bioenergy map in MWh/m3 |
| dhp | string | yes |  |  | Name of vector district heating points |
| name | string |  |  |  | Name for output soil and water reduction bioenergy map |
| dtm | string | no |  |  | Name of Digital terrain model map |
| soiltx_map | string | no |  |  | Soil texture map |
| soild_map | string | no |  |  | Soil depth map |
| soilcmp_map | string | no |  |  | Soil compaction risk map |
| name | string |  |  |  | Name for output CO2 emissions map |
| name | string |  |  |  | Name for output avoided CO2 emissions map |
| name | string |  |  |  | Name for output net CO2 emissions map |
| dtm2 | string | no |  |  | Name of Digital terrain model map |
| forest_column_roughness | string | no |  |  | Vector field of roughness |
| soilp2_map | string | no |  |  | Soil production map |
| tree_diam | string | no |  |  | Average tree diameter map |
| tree_vol | string | no |  |  | Average tree volume map |
| main_roads | string | no |  |  | Vector map of main roads |
| slp_min_cc | double | no |  | 30. | Percent slope lower limit with Cable Crane |
| slp_max_cc | double | no |  | 100. | Percent slope higher limit with Cable Crane |
| dist_max_cc | double | no |  | 800. | Maximum distance with Cable Crane |
| slp_max_fw | double | no |  | 30. | Percent slope higher limit with Forwarder |
| dist_max_fw | double | no |  | 600. | Maximum distance with Forwarder |
| slp_max_cop | double | no |  | 30. | Percent slope higher limit with other techniques for Coppices |
| dist_max_cop | double | no |  | 600. | Maximum distance with other techniques for Coppices |
| name | string | no |  |  | Name for output reduction map of fire risk |
| firerisk_map | string | no |  |  | Fire risk map |
| name | string | no |  |  | Name for output total recreational map |
| name | string | no |  |  | Name for output improved recreational map |
| touristic_map | string | no |  |  | Touristic map |
| tev | string | no |  |  | Name of vector Total Economic Value map |
| name | string |  |  |  | Name of field with TEV value |
| name | string |  |  |  | Area of TEV polygons |
| name | string | no |  |  | TEV result |
| name | string |  |  |  | Exploited areas [Energy/m2] |
| impact | double |  |  | 0 | Percentange of the impact |
| name | string |  |  |  | Map of the reference situation for the impact |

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

