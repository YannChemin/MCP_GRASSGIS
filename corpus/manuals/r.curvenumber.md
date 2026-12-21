<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.curvenumber*** - Generates curve number raster from landcover and hydrologic soil group  
Implements scs curve number lookup based on landcover, hydrologic soil group, hydrologic condition, and antecedent runoff

## KEYWORDS

[raster](raster.html), [hydrology](topic_hydrology.html), [curve number](keywords.html#curve%20number)

## SYNOPSIS

<div id="name">

**r.curvenumber**  

</div>

**r.curvenumber --help**  

<div id="synopsis">

**r.curvenumber** \[-**d**\] **landcover**=*name* **soil**=*name* **landcover_source**=*string* \[**lookup**=*string*\] \[**hydrologic_condition**=*string*\] \[**antecedent_runoff_condition**=*string*\] **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-d**  
Use drained condition for dual hydrologic soil groups (e.g. A/D)

**--overwrite**  
Allow output files to overwrite existing files

**--help**  
Print usage summary

**--verbose**  
Verbose module output

**--quiet**  
Quiet module output

**--ui**  
Force launching GUI dialog

</div>

<div id="parameters">

### Parameters:

**landcover**=*name* **\[required\]**  
Name of input landcover raster

**soil**=*name* **\[required\]**  
Name of input hydrologic soil group raster

**landcover_source**=*string* **\[required\]**  
Lookup table source

Options: *nlcd, esa, custom*

**lookup**=*string*  
Path to custom lookup csv (used when landcover_source=custom)

**hydrologic_condition**=*string*  
Hydrologic Condition (groundcover density affecting runoff potential)

Options: *poor, fair, good*

Default: *fair*

**antecedent_runoff_condition**=*string*  
Antecedent Runoff Condition (the degree of wetness of a watershed before a rainfall event)

Options: *i, ii, iii*

Default: *ii*

**output**=*name* **\[required\]**  
Name for output curve number raster

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#landcover-source" class="toc">Landcover Source</a>
  - <a href="#hydrologic-soil-groups-(hsg)" class="toc">Hydrologic Soil Groups (HSG)</a>
  - <a href="#hydrologic-condition-(hc)" class="toc">Hydrologic Condition (HC)</a>
  - <a href="#antecedent-runoff-condition-(arc)" class="toc">Antecedent Runoff Condition (ARC)</a>
  - <a href="#sensitivity-and-cn-hierarchy" class="toc">Sensitivity and CN Hierarchy</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

Generates a Curve Number (CN) raster using landcover and hydrologic soil group (HSG) rasters, along with user-specified hydrologic condition and antecedent runoff condition.

### <span id="landcover-source">Landcover Source</span>

Select the source of the landcover classification and corresponding lookup table:

- **nlcd**: Built-in NLCD lookup
- **esa**: Built-in ESA WorldCover 2021 lookup
- **custom**: Custom lookup table provided as a CSV file

For custom, the CSV must include the following columns:  
`lc,hsg,hc,cn`

### <span id="hydrologic-soil-groups-(hsg)">Hydrologic Soil Groups (HSG)</span>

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

### <span id="hydrologic-condition-(hc)">Hydrologic Condition (HC)</span>

Hydrologic condition reflects the percentage of surface groundcover and affects runoff potential. Generally:

- **poor**: Less than 30% cover — compacted or bare
- **fair**: 30–70% cover — partial vegetation (default)
- **good**: More than 70% cover — dense and healthy vegetation

Curve Number decreases from poor to good due to improved infiltration with more vegetation.  
See Reference 2 for further discussion.

**Note:** Curve Number for Cropland under fair hydrologic condition is provided as the average of the Curve Numbers for poor and good conditions.

### <span id="antecedent-runoff-condition-(arc)">Antecedent Runoff Condition (ARC)</span>

The variability in Curve Number (CN) arises from factors such as rainfall intensity and duration, total precipitation, soil moisture conditions, vegetative cover density, growth stage, and temperature. These factors collectively define the Antecedent Runoff Condition (ARC), which is classified into three categories:

- **ARC I** – Dry conditions (low antecedent moisture)
- **ARC II** – Average conditions (typical or normal moisture, default)
- **ARC III** – Wet conditions (high antecedent moisture)

Curve Number increases from ARC I to ARC III as runoff potential rises.

A standard conversion table is used within the script to adjust CN values from ARC II to ARC I or ARC III, based on empirical relationships. This corresponds to Table 10-1 in Reference 3.

### <span id="sensitivity-and-cn-hierarchy">Sensitivity and CN Hierarchy</span>

The CN is more sensitive to ARC than to HC.  
Typical curve number values for a soil-cover complex follow this order:

#### CN Hierarchy

    p_iii > f_iii > g_iii > p_ii > f_ii > g_ii > p_i > f_i > g_i

Where:

- `p`, `f`, `g` denote **poor**, **fair**, and **good** hydrologic conditions
- `i`, `ii`, `iii` denote **dry**, **average**, and **wet** antecedent runoff conditions

## <span id="examples">EXAMPLES</span>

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

## <span id="references">REFERENCES</span>

- United States Department of Agriculture, Natural Resources Conservation Service. (2009). *National Engineering Handbook*, Part 630 Hydrology: Chapter 7 – Hydrologic Soil Groups (210-VI-NEH).
- United States Department of Agriculture, Natural Resources Conservation Service. (2004). *National Engineering Handbook*, Part 630 Hydrology: Chapter 9 – Hydrologic Soil-Cover Complexes (210-VI-NEH).
- United States Department of Agriculture, Natural Resources Conservation Service. (2004). *National Engineering Handbook*, Part 630 Hydrology: Chapter 10 – Estimation of Direct Runoff from Storm Rainfall (210-VI-NEH).

## <span id="see-also">SEE ALSO</span>

*[r.timeofconcentration](https://grass.osgeo.org/grass-stable/manuals/addons/r.timeofconcentration.html), [r.runoff](https://grass.osgeo.org/grass-stable/manuals/addons/r.runoff.html)*

## <span id="authors">AUTHORS</span>

Abdullah Azzam ([HydroCS](https://hydro.isnew.info/), Department of Civil and Environmental Engineering, New Mexico State University)

## SOURCE CODE

Available at: [r.curvenumber source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.curvenumber) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.curvenumber))

Latest change: Tuesday Jun 16 09:49:40 2026 in commit: bd77ea488d45bb27d0eb68aa592723df06c163fa

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
