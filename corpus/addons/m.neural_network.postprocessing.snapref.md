# m.neural_network.postprocessing.snapref

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/m.neural_network/m.neural_network.postprocessing.snapref`
> **Language**: make, python. Entry point: `m.neural_network.postprocessing.snapref.py`.
> **Status**: local source; not necessarily published online.

Merges classification vector with reference data.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| a_input_classification |  | yes |  |  | Input vector classification (a_<...> for attribute columns) |
| b_input_reference |  | yes |  |  | Reference data for merging (b_<...> for attribute columns) |
| output |  | yes |  |  | merged vector output |
| class_col |  | yes |  | class_number | Attribute column containing attribute of class number |
| merge_col |  | yes |  |  | Attribute column containing attribute of reference data, along which should be merged |
| merge_col_null_value | integer | no |  | -1 | Dummy value for null value areas of reference data (should be value, which is not contained within the not-null attributes) |
| rmarea_thres_inside | double | yes |  |  | Threshold for removing small areas, inside reference area |
| rmarea_where_inside |  | yes |  |  | User specific SQL query for cleaning up, inside reference area (Use a_ and b_ attributes) |
| rmarea_thres_outside | double | yes |  |  | Threshold for removing small areas, outside reference area |
| snap | double | no |  | 0.0001 | Snapping threshold in map units |
| rmarea_where_outside |  | yes |  |  | User specific SQL query for cleaning up, outside reference area (Use a_ and b_ attributes) |

## Source map

- `m.neural_network.postprocessing.snapref.py`: `cleanup@104`, `get_attributes@111`, `main@122`

