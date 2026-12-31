# r.curvenumber

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.curvenumber`
> **Language**: c, make, python. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Name of input hydrologic soil group raster

**Label**: Generates curve number raster from landcover and 

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| landcover_source |  |  |  |  | Lookup table source |
| lookup |  |  |  |  | Path to custom lookup csv (used when landcover_source=custom) |
| hydrologic_condition |  |  |  | fair | Hydrologic Condition (groundcover density  |
| antecedent_runoff_condition |  |  |  | ii | Antecedent Runoff Condition (the degree of  |

## Source map

- `lut.c`: `init_cn_table@164`, `free_cn_table@171`, `init_arc_table@180`, `free_arc_table@187`, `arc_append@222`, `parse_hc@245`, `load_custom_lut@257`, `load_nlcd_lut@320`, `load_esa_lut@334`, `load_builtin_arc@348`, `resolve_dual_hsg@363`, `convert_arc_from_table@404`
- `main.c`: `main@27`

## Documentation found in the project

<!-- source: r.curvenumber.html -->

## DESCRIPTION

Generates a Curve Number (CN) raster using landcover and hydrologic soil group (HSG) rasters, along with user-specified hydrologic condition and antecedent runoff condition.

### Landcover Source

Select the source of the landcover classification and corresponding lookup table:

- **nlcd**: Built-in NLCD lookup
- **esa**: Built-in ESA WorldCover 2021 lookup
- **custom**: Custom lookup table provided as a CSV file

For custom, the CSV must include the following columns:  
`lc,hsg,hc,cn`

### Hydrologic Soil Groups (HSG)

The HSG raster must contain only:

- 1 – Group A: High infiltration, low runoff
- 2 – Group B: Moderate infiltration
- 3 – Group C: Low infiltration
- 4 – Group D: Very low infiltration, high runoff
- 11–14 – Dual groups: A/D, B/D, C/D, D/D (for drained/undrained soils)

Curve Number increases from HSG A to D due to reduced infiltration associated with increasing clay content and compaction.

Dual hydrologic soil groups (A/D, B/D, C/D) represent soils that behave differently depending on drainage. By default, the undrained (second) group is used (e.g., A/D → D). Use the **-d** flag to use the drained (first) group instead (e.g., A/D → A).

When the soil raster contains null values but a valid landcover value exists, the module falls back to HSG D (the most conservative group with highest runoff potential).

If you are using SSURGO soil data, Hydrologic Soil Group (HSG) values are typically provided directly. For other soil datasets that do not include HSG classifications, see Reference 1 (Chapter 7) for guidance on assigning HSGs based on soil texture, hydraulic conductivity, and water table depth. This information can be used to develop a custom HSG raster.

### Hydrologic Condition (HC)

Hydrologic condition reflects the percentage of surface groundcover and affects runoff potential. Generally:

- **poor**: Less than 30% cover — compacted or bare
- **fair**: 30–70% cover — partial vegetation (default)
- **good**: More than 70% cover — dense and healthy vegetation

Curve Number decreases from poor to good due to improved infiltration with more vegetation.  
See Reference 2 for further discussion.

**Note:** Curve Number for Cropland under fair hydrologic condition is provided as the average of the Curve Numbers for poor and good conditions.

### Antecedent Runoff Condition (ARC)

The variability in Curve Number (CN) arises from factors such as rainfall intensity and duration, total precipitation, soil moisture conditions, vegetative cover density, growth stage, and temperature. These factors collectively define the Antecedent Runoff Condition (ARC), which is classified into three categories:

- **ARC I** – Dry conditions (low antecedent moisture)
- **ARC II** – Average conditions (typical or normal moisture, default)
- **ARC III** – Wet conditions (high antecedent moisture)

Curve Number increases from ARC I to ARC III as runoff potential rises.

A standard conversion table is used within the script to adjust CN values from ARC II to ARC I or ARC III, based on empirical relationships. This corresponds to Table 10-1 in Reference 3.

### Sensitivity and CN Hierarchy

The CN is more sensitive to ARC than to HC.  
Typical curve number values for a soil-cover complex follow this order:

#### CN Hierarchy

    p_iii > f_iii > g_iii > p_ii > f_ii > g_ii > p_i > f_i > g_i

Where:

- `p`, `f`, `g` denote **poor**, **fair**, and **good** hydrologic conditions
- `i`, `ii`, `iii` denote **dry**, **average**, and **wet** antecedent runoff conditions

## EXAMPLES

    # Example 1: NLCD lookup (built-in)
    r.curvenumber \
      landcover=nlcd \
      hsg=soil_hsg \
      landcover_source=nlcd \
      h_c=poor \
      arc=iii \
      output=cn_nlcd

    # Example 2: ESA WorldCover lookup (built-in)
    r.curvenumber \
      landcover=esa \
      hsg=soil_hsg \
      landcover_source=esa \
      h_c=fair \
      arc=ii \
      output=cn_esa

    # Example 3: Custom CSV lookup
    r.curvenumber \
      landcover=custom_lc_map \
      soil=custom_hsg_map \
      landcover_source=custom \
      lookup=cn_table.csv \
      h_c=good \
      arc=i \
      output=cn_custom

<div style="text-align:center;">

<img src="r_curvenumber_output.png" style="max-width:80%; height:auto;" alt="Example output from r.curvenumber" />

*Figure: Example output from `r.curvenumber`*

</div>

## REFERENCES

- United States Department of Agriculture, Natural Resources Conservation Service. (2009). *National Engineering Handbook*, Part 630 Hydrology: Chapter 7 – Hydrologic Soil Groups (210-VI-NEH).
- United States Department of Agriculture, Natural Resources Conservation Service. (2004). *National Engineering Handbook*, Part 630 Hydrology: Chapter 9 – Hydrologic Soil-Cover Complexes (210-VI-NEH).
- United States Department of Agriculture, Natural Resources Conservation Service. (2004). *National Engineering Handbook*, Part 630 Hydrology: Chapter 10 – Estimation of Direct Runoff from Storm Rainfall (210-VI-NEH).

## SEE ALSO

*[r.timeofconcentration](https://grass.osgeo.org/grass-stable/manuals/addons/r.timeofconcentration.html), [r.runoff](https://grass.osgeo.org/grass-stable/manuals/addons/r.runoff.html)*

## AUTHORS

Abdullah Azzam ([CLAWRIM](https://clawrim.isnew.info/), Department of Civil and Environmental Engineering, New Mexico State University)

<!-- source: r.curvenumber.md -->

## DESCRIPTION

Generates a Curve Number (CN) raster using
landcover and hydrologic soil group (HSG) rasters,
along with user-specified hydrologic condition
and antecedent runoff condition.

### Landcover Source

Select the source of the landcover
classification and corresponding lookup table:

- nlcd: Built-in NLCD lookup
- esa: Built-in ESA WorldCover 2021 lookup
- custom: Custom lookup table provided as a CSV file

For custom, the CSV must include the following columns:  
`lc,hsg,hc,cn`

### Hydrologic Soil Groups (HSG)

The HSG raster must contain only:

- 1 – Group A: High infiltration, low runoff
- 2 – Group B: Moderate infiltration
- 3 – Group C: Low infiltration
- 4 – Group D: Very low infiltration, high runoff
- 11–14 – Dual groups: A/D, B/D, C/D, D/D (for drained/undrained soils)

Curve Number increases from HSG A to D
due to reduced infiltration associated
with increasing clay content and compaction.

Dual hydrologic soil groups (A/D, B/D, C/D) represent soils that behave
differently depending on drainage. By default, the undrained (second) group
is used (e.g., A/D → D). Use the **-d** flag to use the drained (first)
group instead (e.g., A/D → A).

When the soil raster contains null values but a valid landcover value exists,
the module falls back to HSG D (the most conservative group with highest
runoff potential).

If you are using SSURGO soil data,
Hydrologic Soil Group (HSG) values are
typically provided directly. For other
soil datasets that do not include HSG
classifications, see Reference 1 (Chapter 7)
for guidance on assigning HSGs based on soil texture,
hydraulic conductivity, and water table depth.
This information can be used to develop a custom HSG raster.

### Hydrologic Condition (HC)

Hydrologic condition reflects the percentage of
surface groundcover and affects runoff potential.
Generally:

- poor: Less than 30% cover — compacted or bare
- fair: 30–70% cover — partial vegetation (default)
- good: More than 70% cover — dense and healthy vegetation

Curve Number decreases from poor to good due to
improved infiltration with more vegetation.  
See Reference 2 for further discussion.

Note: Curve Number for Cropland for fair condition
is provided as the average of Curve Number of poor
and good hydrologic conditions.

### Antecedent Runoff Condition (ARC)

The variability in Curve Number (CN) arises
from factors such as rainfall intensity and duration,
total precipitation, soil moisture conditions,
vegetative cover density, growth stage, and
temperature. These factors collectively define
the Antecedent Runoff Condition (ARC),
which is classified into three categories:

- ARC I – Dry conditions (low antecedent moisture)
- ARC II – Average conditions (typical or normal moisture, default)
- ARC III – Wet conditions (high antecedent moisture)

Curve Number increases from ARC I to ARC III as runoff potential rises.

A standard conversion table is used
within the script to adjust CN values
from ARC II to ARC I or ARC III, based on
empirical relationships. This corresponds to
Table 10-1 in Reference 3.

### Sensitivity and CN Hierarchy

The CN is more sensitive to ARC than to HC.  
Typical curve number values for a soil-cover complex follow this order:

`p_iii > f_iii > g_iii > p_ii > f_ii > g_ii > p_i > f_i > g_i`

Where:

- `p`, `f`, `g` denote **poor**, **fair**, and **good** hydrologic conditions
- `i`, `ii`, `iii` denote **dry**, **average**, and **wet** antecedent runoff conditions

## EXAMPLES

```sh
# Example 1: NLCD lookup (built-in)
r.curvenumber \
  landcover=nlcd \
  hsg=soil_hsg \
  landcover_source=nlcd \
  h_c=poor \
  arc=iii \
  output=cn_nlcd

# Example 2: ESA WorldCover lookup (built-in)
r.curvenumber \
  landcover=esa \
  hsg=soil_hsg \
  landcover_source=esa \
  h_c=fair \
  arc=ii \
  output=cn_esa

# Example 3: Custom CSV lookup
r.curvenumber \
  landcover=custom_lc_map \
  soil=custom_hsg_map \
  landcover_source=custom \
  lookup=cn_table.csv \
  output=cn_custom
```

![r.curvenumber example](r_curvenumber_output.png)
*Figure: Example output from r.curvenumber*

## REFERENCES

1. United States Department of Agriculture,
   Natural Resources Conservation Service. (2009).
   *National Engineering Handbook, Part 630 Hydrology:
   Chapter 7 – Hydrologic Soil Groups* (210-VI-NEH)

2. United States Department of Agriculture,
   Natural Resources Conservation Service. (2004).
   *National Engineering Handbook, Part 630 Hydrology:
   Chapter 9 – Hydrologic Soil-Cover Complexes* (210-VI-NEH)

3. United States Department of Agriculture,
   Natural Resources Conservation Service. (2004).
   *National Engineering Handbook, Part 630 Hydrology:
   Chapter 10 – Estimation of Direct Runoff from Storm Rainfall* (210-VI-NEH)

## SEE ALSO

[r.timeofconcentration](https://grass.osgeo.org/grass-stable/manuals/addons/r.timeofconcentration.html),
[r.runoff](https://grass.osgeo.org/grass-stable/manuals/addons/r.runoff.html)

## AUTHORS

[Abdullah Azzam](mailto:mabdazzam@outlook.com)
([CLAWRIM](https://clawrim.isnew.info/), Department of Civil and Environmental
Engineering, New Mexico State University)

