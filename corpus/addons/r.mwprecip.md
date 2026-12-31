# r.mwprecip

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.mwprecip`
> **Language**: make, python. Entry point: `r.mwprecip.py`.
> **Status**: local source; not necessarily published online.

Module for working with microwave links

## Interface (from parser directives / C definitions)

Flags:

- `-g` Run GRASS analysis
- `-q` Do not set region from modul settings
- `-p` Print info about timestamp(first,last) in db
- `-r` Remove temporary working schema and data folder

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| name | string | yes |  |  | PostgreSQL database containing input data |
| statfce |  |  |  | mode | Choose method for compute bs from time intervals |
| quantile | integer |  |  | 96 | Set quantile |
| roundm | integer |  |  | 3 | Round to "m" decimal places for computing mode |
| aw | double |  |  | 1.5 | Wetting antenna value Aw[dB] |
| baseltime |  | no |  |  | Set interval or just time when not raining (see the manual) |
| baselfile |  | no |  |  | Baseline values in format "linkid,baseline" |
| interval |  |  |  | minute | Summing precipitation per |
| fromtime | string |  |  |  | Set first timestamp to create timewindows |
| totime | string |  |  |  | Set last timestamp to create timewindows |
| lignore |  | no |  |  | Linkid ignore list |
| rgauges |  | no |  |  | Path to folder with rain rauge files |
| interpolation |  |  |  | rst | Type of interpolation |
| isettings | string |  |  |  | Additional settings for choosen interpolation (see manual) |
| pmethod |  |  |  | count | Type of interpolation |
| step | integer |  |  | 1 | Setting for parameter pmethod |
| color |  | no |  |  | Set color table |
| user | string | no |  |  | Connect to the database as the user username instead of the default. |
| password | string | no |  |  | Password will be stored in file! |
| schema | string |  |  | temp4 | Name of db schema for results |

## Source map

- `r.mwprecip.py`: `intrpolatePoints@263`, `destinationPointWGS@404`, `bearing@470`, `isTimeValid@488`, `print_message@493`, `randomWord@498`, `st@502`, `getFilesInFoldr@512`, `removeTemp@526`, `printTime@534`, `firstRun@556`, `dbConnGrass@632`, `dbConnPy@675`, `isAttributExist@706`, `isTableExist@717`, `removeLines@729`, `readRaingauge@736`, `isCurrSetT@836`, `isCurrSetP@869`, `getBaselDict@904`, `computeBaselinFromMode@926`, `computeBaselineFromTime@965`, `computeBaselineFromQuentile@1157`, `readBaselineFromText@1197`, `grassWork@1208`, `precipInterpolationCustom@1317`, `precipInterpolationDefault@1327`, `computePrecip@1371`, `makeTimeWin@1455`, `computeAlphaK@1685`, `main@1766`

## Documentation found in the project

<!-- source: r.mwprecip.html -->

## DESCRIPTION

## AUTHOR

Matej Krejci, Czech Technical University in Prague, Czech Republic

<!-- source: r.mwprecip.md -->

## DESCRIPTION

## AUTHOR

Matej Krejci, Czech Technical University in Prague, Czech Republic

