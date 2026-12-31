# v.link.precip

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.link.precip`
> **Language**: make, python. Entry point: `v.link.precip.py`.
> **Status**: local source; not necessarily published online.

Links time-windows to vector link map.

## Interface (from parser directives / C definitions)

Flags:

- `-c` Create vector map
- `-a` Create vector maps for all timewin
- `-p` Print attribut table
- `-r` Remove temp file

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| schema | string | yes |  |  | Set schema name containing timewindows |
| time | string |  |  |  | Set time "YYYY-MM-DD H:M:S" |
| type |  | yes | yes | links | Choose object type to connect |
| vector |  | yes | yes | points | Choose MV representation |
| layername | string |  |  |  | Name of points layer to connect |
| color |  | no |  |  | Set color table |

## Source map

- `v.link.precip.py`: `print_message@112`, `setFirstRun@117`, `firstConnect@126`, `nextConnect@160`, `setColor@171`, `createVect@182`, `run@227`, `isTimeValid@280`, `main@285`

## Documentation found in the project

<!-- source: v.link.precip.html -->

## DESCRIPTION

## AUTHOR

Matej Krejci, Czech Technical University in Prague, Czech Republic

<!-- source: v.link.precip.md -->

## DESCRIPTION

## AUTHOR

Matej Krejci, Czech Technical University in Prague, Czech Republic

