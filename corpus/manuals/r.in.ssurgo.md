<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.in.ssurgo*** - Download and import SSURGO data from the USDA for a specified soil survey area.

## KEYWORDS

[raster](raster.html), [import](topic_import.html), [soils](keywords.html#soils), [SSURGO](keywords.html#SSURGO), [raster3d](keywords.html#raster3d)

## SYNOPSIS

<div id="name">

**r.in.ssurgo**  

</div>

**r.in.ssurgo --help**  

<div id="synopsis">

**r.in.ssurgo** \[-**s**\] \[**ssurgo_path**=*name*\] **soils**=*name* \[**hydgrp**=*name*\] \[**ksat_h**=*name*\] \[**ksat_r**=*name*\] \[**ksat_l**=*name*\] \[**mukey**=*name*\] \[**sand**=*name*\] \[**silt**=*name*\] \[**clay**=*name*\] \[**bulk_density**=*name*\] \[**desgnmaster**=*string*\] \[**hzdept_r**=*float*\] \[**hzdepb_r**=*float*\] \[**depths**=*float*\[,*float*,...\]\] \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-s**  
Force the SQLite/OGR backend for local SSURGO import (skip DuckDB)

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

**ssurgo_path**=*name*  
Path to the SSURGO ZIP file downloaded from Web Soil Survey

**soils**=*name* **\[required\]**  
Name for output soil vector layer containing the source SSURGO map unit polygons and attributes.

**hydgrp**=*name*  
Hydrologic soil group (HSG) raster map output

**ksat_h**=*name*  
Saturated Hydraulic Conductivity of Soil Ksat (high) \[mm/hr\]

**ksat_r**=*name*  
Saturated Hydraulic Conductivity of Soil Ksat (regular) \[mm/hr\]

**ksat_l**=*name*  
Saturated Hydraulic Conductivity of Soil Ksat (low) \[mm/hr\]

**mukey**=*name*  
Map unit key

**sand**=*name*  
Sand content raster map \[percent\]

**silt**=*name*  
Silt content raster map \[percent\]

**clay**=*name*  
Clay content raster map \[percent\]

**bulk_density**=*name*  
Bulk density (one-third bar) raster map \[g/cm3\]

**desgnmaster**=*string*  
Designation of master horizon. Common values include O, A, B, C and E, but you can specify any master horizon designation present in the chorizon table.

Default: *A*

**hzdept_r**=*float*  
Horizon depth top (cm)

Default: *0*

**hzdepb_r**=*float*  
Horizon depth bottom (cm)

Default: *25.4*

**depths**=*float\[,*float*,...\]*  
Comma-separated depth boundaries in cm (\>=2 values, strictly increasing). When set, depth-weighted double precision outputs (ksat_l/r/h) become 3D rasters with slices defined by these boundaries; hzdept_r/hzdepb_r are ignored.

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#filtering-by-depth-or-master-horizon" class="toc">Filtering by depth or master horizon</a>
  - <a href="#aggregation-methods" class="toc">Aggregation methods</a>
  - <a href="#r3-(3d-raster)-output-for-depth-profiles" class="toc">r3 (3D raster) output for depth profiles</a>
  - <a href="#choosing-the-local-import-backend" class="toc">Choosing the local-import backend</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#import-from-a-local-ssurgo-geodatabase" class="toc">Import from a local SSURGO geodatabase</a>
  - <a href="#import-texture-and-estimate-hydraulic-parameters" class="toc">Import texture and estimate hydraulic parameters</a>
  - <a href="#force-the-sqlite/ogr-backend-(skip-duckdb)" class="toc">Force the SQLite/OGR backend (skip DuckDB)</a>
  - <a href="#import-via-the-sda-api-(no-local-file)" class="toc">Import via the SDA API (no local file)</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>
- <a href="#sponsors" class="toc">Sponsors</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.in.ssurgo* imports soil data from the USDA NRCS Soil Survey Geographic Database (SSURGO) into GRASS, either from a local copy of the SSURGO File Geodatabase or from the Soil Data Access (SDA) online API. The module is heavily inspired by the [soilDB](https://ncss-tech.github.io/soilDB/index.html) R package (Beaudette et al., 2025).

The tool uses the SDA API to query and download data for the current computational region by default, and switches to a local file when an **ssurgo_path** is given. The data can be downloaded from USDA NRCS:

- [SSURGO CONUS](https://nrcs.app.box.com/v/soils/folder/233395259341)
- [SSURGO by State](https://nrcs.app.box.com/v/soils/folder/233398887779)

The downloaded ZIP can be passed directly — \*r.in.ssurgo\* reads the geodatabase inside through GDAL's virtual file system:

<div class="code">

    ssurgo_path="path/to/gSSURGO_NC.zip"

</div>

You may also pass an unzipped `.gdb` directory:

<div class="code">

    ssurgo_path="path/to/gSSURGO_NC/gSSURGO_NC.gdb"

</div>

## <span id="notes">NOTES</span>

The module produces depth- and component-aggregated estimates of Saturated Hydraulic Conductivity (Ksat) and the Hydrologic Soil Group (HSG), keyed by the SSURGO Map Unit Key (mukey). Ksat values are reported in mm/hr as low (**ksat_l**), representative (**ksat_r**), and high (**ksat_h**) estimates per map unit.

HSG (**hydgrp**) classifies soils by runoff potential. It is consumed by rainfall-excess models such as the SCS Curve Number method (see *r.curvenumber*).

The soil texture separates (**sand**, **silt**, **clay**, in percent) and the bulk density at 1/3 bar (**bulk_density**, g/cm3) can also be written as rasters, aggregated the same way as Ksat. These match the inputs of the ROSETTA pedotransfer model, so they can be passed directly to *r.soils.rosetta* to estimate van Genuchten soil hydraulic parameters.

The **soils** output is the source SSURGO Map Unit polygon vector with all aggregated attributes attached. Use it for reference or to derive custom rasters from the SSURGO attribute set with `v.to.rast use=attr attribute_column=<field>`.

In addition to **mukey** / **mukey_int**, the soils vector carries the following dominant-component and depth-weighted attributes:

| Field                          | Type | Description                                                           |
|--------------------------------|------|-----------------------------------------------------------------------|
| `cokey`                        | TEXT | Component key of the dominant component                               |
| `comppct_r`                    | REAL | Dominant component's percentage of the map unit                       |
| `hydgrp`                       | TEXT | Hydrologic Soil Group                                                 |
| `compname`                     | TEXT | Component name                                                        |
| `drainagecl`                   | TEXT | Drainage class                                                        |
| `slope_r`                      | REAL | Component slope (%)                                                   |
| `ksat_l` / `ksat_r` / `ksat_h` | REAL | Saturated hydraulic conductivity (mm/hr); low / representative / high |
| `sandtotal_r`                  | REAL | Sand content (%)                                                      |
| `silttotal_r`                  | REAL | Silt content (%)                                                      |
| `claytotal_r`                  | REAL | Clay content (%)                                                      |
| `awc_r`                        | REAL | Available water capacity (cm/cm)                                      |
| `om_r`                         | REAL | Organic matter (%)                                                    |
| `dbthirdbar_r`                 | REAL | Bulk density at 1/3 bar (g/cm³)                                       |
| `ph1to1h2o_r`                  | REAL | Soil reaction (pH 1:1 H₂O)                                            |
| `cec7_r`                       | REAL | Cation exchange capacity at pH 7 (meq/100 g)                          |

Depth-weighted REAL fields are aggregated as `SUM(thk × value) / SUM(thk)` over horizons that overlap the requested depth range, where `thk` is each horizon's thickness clipped to that range.

### <span id="filtering-by-depth-or-master-horizon">Filtering by depth or master horizon</span>

A depth range (**hzdept_r**, **hzdepb_r** in cm) and/or a master horizon designation (**desgnmaster**) select the chorizon rows that contribute to the aggregation. Horizons whose depth interval overlaps the requested range are included; thickness is clipped to that range when computing the weighted mean.

### <span id="aggregation-methods">Aggregation methods</span>

Aggregation uses the dominant component (the largest `comppct_r` within each map unit). A weighted-component method is planned.

### <span id="r3-(3d-raster)-output-for-depth-profiles">r3 (3D raster) output for depth profiles</span>

When **depths** is set (a comma-separated, strictly-increasing list of cm boundaries with at least 2 values), the depth-weighted outputs (**ksat_l**, **ksat_r**, **ksat_h**, **sand**, **silt**, **clay**, **bulk_density**) are produced as **3D rasters** with one z-slice per depth bin instead of a single 2D average. The number of slices is `len(depths) - 1`. **hzdept_r** and **hzdepb_r** are ignored when **depths** is set; the aggregation runs once per slice.

**hydgrp** and **mukey** remain 2D — they're profile-level / identity values, not depth-dependent. The 3D region is set with `b=0, t=max(depths)` so the z-axis represents depth (cm) from the surface.

<div class="code">

    r.in.ssurgo \
        ssurgo_path="gSSURGO_NC.zip" \
        soils="soil_areas" \
        hydgrp="hydgrp" \
        ksat_r="ksat_r" \
        depths="0,15,30,60,100" \
        desgnmaster="A"
    # produces: hydgrp (2D), ksat_r (3D, 4 slices)

</div>

The intermediate per-slice columns (`ksat_r__s0`, `ksat_r__s1`, ...) also appear on the **soils** vector so you can query them with `v.db.select` or rasterize any one slice with `v.to.rast use=attr`.

### <span id="choosing-the-local-import-backend">Choosing the local-import backend</span>

For local-file imports, \*r.in.ssurgo\* uses [DuckDB](https://duckdb.org/) when the Python package is installed, and falls back to a pure `ogr2ogr` + Python stdlib `sqlite3` implementation otherwise. The **-s** flag forces the SQLite/OGR backend even when DuckDB is importable, which is useful for testing the fallback path. The flag has no effect on SDA queries.

## <span id="requirements">REQUIREMENTS</span>

- [GDAL ≥ 3.1](https://gdal.org/) — required by GRASS; provides `ogr2ogr` and the FlatGeobuf driver.
- [DuckDB ≥ 0.10](https://duckdb.org/) (Python package) — optional, accelerates local-file imports. Install with `pip install duckdb`. The SQLite fallback is used automatically when DuckDB is not available.

## <span id="examples">EXAMPLES</span>

### <span id="import-from-a-local-ssurgo-geodatabase">Import from a local SSURGO geodatabase</span>

<div class="code">

    r.in.ssurgo \
        ssurgo_path="gSSURGO_NC.zip" \
        soils="soil_areas" \
        hydgrp="hydgrp" \
        ksat_l="ksat_l" \
        ksat_r="ksat_r" \
        ksat_h="ksat_h" \
        mukey="mukey" \
        hzdept_r=0 \
        hzdepb_r=100 \
        desgnmaster="A"

</div>

Python (`grass.script`):

<div class="code">

    gs.run_command(
        "r.in.ssurgo",
        ssurgo_path="gSSURGO_NC.zip",
        soils="soils",
        hydgrp="hydgrp",
        ksat_l="ksat_l",
        ksat_r="ksat_r",
        ksat_h="ksat_h",
        mukey="mukey",
        hzdept_r=0,
        hzdepb_r=100,
        desgnmaster="A",
    )

</div>

Python (`grass.tools`):

<div class="code">

    tools = Tools()
    tools.r_in_ssurgo(
        ssurgo_path="../data/gSSURGO_CONUS.zip",
        soils="soils",
        hydgrp="hydgrp",
        ksat_l="ksat_l",
        ksat_r="ksat_r",
        ksat_h="ksat_h",
        mukey="mukey",
        hzdept_r=0,
        hzdepb_r=100,
        desgnmaster="A",
    )

</div>

### <span id="import-texture-and-estimate-hydraulic-parameters">Import texture and estimate hydraulic parameters</span>

Import soil texture and bulk density for the top 25.4 cm and estimate van Genuchten hydraulic parameters with *r.soils.rosetta* (see its manual for the full SSURGO-to-SIMWE workflow):

<div class="code">

    r.in.ssurgo \
        ssurgo_path="gSSURGO_NC.zip" \
        soils="soils" \
        sand="sand" \
        silt="silt" \
        clay="clay" \
        bulk_density="bd" \
        hzdept_r=0 \
        hzdepb_r=25.4
    r.soils.rosetta sand="sand" silt="silt" clay="clay" bulk_density="bd" \
        ksat="ksat_vg" version=3

</div>

### <span id="force-the-sqlite/ogr-backend-(skip-duckdb)">Force the SQLite/OGR backend (skip DuckDB)</span>

<div class="code">

    r.in.ssurgo -s \
        ssurgo_path="gSSURGO_NC.zip" \
        soils="soils" \
        hydgrp="hydgrp" \
        ksat_r="ksat_r" \
        hzdept_r=0 \
        hzdepb_r=100 \
        desgnmaster="A"

</div>

<div class="code">

    tools.r_in_ssurgo(
        ssurgo_path="../data/gSSURGO_CONUS.zip",
        soils="soils",
        hydgrp="hydgrp",
        ksat_r="ksat_r",
        hzdept_r=0,
        hzdepb_r=100,
        desgnmaster="A",
        flags="s",
    )

</div>

### <span id="import-via-the-sda-api-(no-local-file)">Import via the SDA API (no local file)</span>

<div class="code">

    r.in.ssurgo \
        soils="soils" \
        hydgrp="hydgrp" \
        ksat_l="ksat_l" \
        ksat_r="ksat_r" \
        ksat_h="ksat_h" \
        mukey="mukey" \
        hzdept_r=0 \
        hzdepb_r=100 \
        desgnmaster="A"

</div>

## <span id="references">REFERENCES</span>

- Beaudette, D., Skovlin, J., Roecker, S., Brown, A. (2025). soilDB — Soil Database Interface. R package version 2.8.9. <https://CRAN.R-project.org/package=soilDB>
- Soil Survey Staff, Natural Resources Conservation Service, USDA. Web Soil Survey. <https://websoilsurvey.nrcs.usda.gov/>

## <span id="see-also">SEE ALSO</span>

*[r.curvenumber](https://grass.osgeo.org/grass-stable/manuals/addons/r.curvenumber.html), [r.runoff](https://grass.osgeo.org/grass-stable/manuals/addons/r.runoff.html), [r.sim.water](https://grass.osgeo.org/grass-stable/manuals/r.sim.water.html), [r.soils.rosetta](https://grass.osgeo.org/grass-stable/manuals/addons/r.soils.rosetta.html)*

## <span id="authors">AUTHORS</span>

Corey T. White  

## <span id="sponsors">Sponsors</span>

- <a href="https://geospatial.ncsu.edu/geoforall/" target="_blank">NCSU GeoForAll Lab</a>

*r.in.ssurgo* was developed as part of an agreement between the U.S. Department of Agriculture (USDA), Natural Resources Conservation Service (NRCS) and North Carolina State University (NCSU) to adapt the SIMulation of Water and Erosion (SIMWE) model for the integration of Dynamic Soil Survey data.

## SOURCE CODE

Available at: [r.in.ssurgo source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.in.ssurgo) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.in.ssurgo))

Latest change: Thursday Sep 03 04:43:28 2026 in commit: 96c6e42cd95e800e6a2234a1b1d69fc2f0a05488

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
