# db.join

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/db`
> **Language**: make, python. Entry point: `db.join/db.join.py`.
> **Status**: local source; not necessarily published online.

Joins a database table to another database table.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| other_table |  | yes |  |  | Other table name |
| other_column |  | yes |  |  | Identifier column (e.g.: id) in the other table used for join |
| subset_columns |  | no | yes |  | Subset of columns from the other table |

## Source map

- `db.join/db.join.py`: `main@68`

