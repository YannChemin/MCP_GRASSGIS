# r.green.biomassfor.financial

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.green/r.green.biomassfor`
> **Language**: make, python. Entry point: `r.green.biomassfor.financial/r.green.biomassfor.financial.py`.
> **Status**: local source; not necessarily published online.

Estimates bioenergy that can be collected to supply heating plants or biomass logistic centres and that is associated with a positive net revenue for the entire production process

## Interface (from parser directives / C definitions)

Flags:

- `-r` Remove all operational maps

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| forest | string | yes |  |  | Name of vector parcel map |
| dhp | string | yes |  |  | Name of vector district heating points |
| forest_column_yield | string | yes |  |  | Vector field of yield |
| forest_column_yield_surface | string | yes |  |  | Vector field of stand surface (ha) |
| forest_column_management | string | yes |  |  | Vector field of forest management (1: high forest, 2:coppice) |
| forest_column_treatment | string | yes |  |  | Vector field of forest treatment (1: final felling, 2:thinning) |
| forest_column_wood_price | string | yes |  |  | Vector field of wood prices |
| forest_roads | string | yes |  |  | Vector map of forest roads |
| main_roads | string | yes |  |  | Vector map of main roads |
| technical_bioenergy | string | no |  |  | Total technical biomass potential [MWh/year] |
| tech_bioc | string | no |  |  | Technical biomass potential for coppices [MWh/year] |
| tech_biohf | string | no |  |  | Technical biomass potential in high forest [MWh/year] |
| soilp2_map | string | no |  |  | Soil production map |
| tree_diam | string | no |  |  | Average tree diameter map |
| tree_vol | string | no |  |  | Average tree volume map |
| rivers | string | no |  |  | Vector map of rivers |
| lakes | string | no |  |  | Vector map of lakes |
| forest_column_roughness | string |  |  |  | Vector field of roughness |
| slp_min_cc | double |  |  | 30. | Percent slope lower limit with Cable Crane |
| slp_max_cc | double |  |  | 100. | Percent slope higher limit with Cable Crane |
| dist_max_cc | double |  |  | 800. | Maximum distance with Cable Crane |
| slp_max_fw | double |  |  | 30. | Percent slope higher limit with Forwarder |
| dist_max_fw | double |  |  | 600. | Maximum distance with Forwarder |
| slp_max_cop | double |  |  | 30. | Percent slope higher limit with other techniques for Coppices |
| dist_max_cop | double |  |  | 600. | Maximum distance with other techniques for Coppices |
| price_energy_woodchips | double |  |  | 19.50 | Price for energy from woodchips EUR/MWh |
| cost_chainsaw | double |  |  | 13.17 | Felling and/or felling-processing cost with chainsaw EUR/h |
| cost_processor | double |  |  | 87.42 | Processing cost with processor EUR/h |
| cost_harvester | double |  |  | 96.33 | Felling and processing cost with harvester EUR/h |
| cost_cablehf | double |  |  | 111.44 | Extraction cost with high power cable crane EUR/h |
| cost_cablec | double |  |  | 104.31 | Extraction cost with medium power cable crane EUR/h |
| cost_forwarder | double |  |  | 70.70 | Extraction cost with forwarder EUR/h |
| cost_skidder | double |  |  | 64.36 | Extraction cost with skidder EUR/h |
| cost_chipping | double |  |  | 150.87 | Chipping cost EUR/h |
| cost_transport | double |  |  | 64.90 | Transport with truck EUR/h |
| ton_tops_hf | double |  |  | 0.25 | BEF for tops and branches in high forest [ton/m3] |
| ton_vol_hf | double |  |  | 1 | BEF for the whole tree in high forest (tops, branches and stem) in ton/m3 |
| ton_tops_cop | double |  |  | 0.28 | BEF for tops and branches for Coppices in ton/m3 |
| name | string | yes |  |  | Name of raster map with the financial potential of bioenergy [Mwh/year] |
| name | string | yes |  | net_revenues | Name of raster map with the net present value [EUR/year] |
| name | string | no |  |  | Name of raster map with the total revenues [EUR/year] |
| name | string | no |  |  | Name of raster map with the total cost [EUR/year] |
| name | string | no |  |  | Name of raster map with the financial potential of bioenergy in high forest [Mwh/year] |
| name | string | no |  |  | Name of raster map with the financial potential of bioenergy for coppices[Mwh/year] |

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

