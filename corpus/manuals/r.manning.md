<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.manning*** - Converts land cover raster to Manning's roughness coefficient raster.

## KEYWORDS

[raster](raster.html), [hydrology](topic_hydrology.html), [Manning](keywords.html#Manning), [roughness](keywords.html#roughness), [land cover](keywords.html#land%20cover)

## SYNOPSIS

<div id="name">

**r.manning**  

</div>

**r.manning --help**  

<div id="synopsis">

**r.manning** **input**=*name* **output**=*name* **landcover**=*string* \[**source**=*string*\] \[**method**=*string*\] \[**rules**=*name*\] \[**seed**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**input**=*name* **\[required\]**  
Name of input land cover raster map

**output**=*name* **\[required\]**  
Name of output Manning's n raster map

**landcover**=*string* **\[required\]**  
Land cover classification system

Options: *nlcd, worldcover, custom*

**nlcd**: National Land Cover Database (NLCD)

**worldcover**: ESA WorldCover

**custom**: custom created land cover

**source**=*string*  
Land cover-specific source of Manning's n coefficients

Options: *kalyanapu, hecras*

Default: *kalyanapu*

**kalyanapu**: Kalyanapu et al. 2009 (shallow overland flow, NLCD only)

**hecras**: HEC-RAS 2D Manual for NLCD (deep flow, NLCD only)

**method**=*string*  
Roughness output type

Options: *low, medium, high, random*

Default: *medium*

**low**: Lower bound estimate

**medium**: Typical conditions

**high**: Upper bound estimate

**random**: Uniform random distribution

**rules**=*name*  
Path to custom rules file (CSV with columns: code,n)

**seed**=*integer*  
Seed value for the random number generator

Using the same seed ensures identical results, while a randomly generated seed produces different outcomes in each run.

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#source-of-values" class="toc">Source of values</a>
  - <a href="#custom-rules-file" class="toc">Custom rules file</a>
  - <a href="#uncertainty-analysis" class="toc">Uncertainty Analysis</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#basic-usage-with-nlcd-land-cover" class="toc">Basic usage with NLCD land cover</a>
  - <a href="#deep-flow-modeling" class="toc">Deep flow modeling</a>
  - <a href="#esa-worldcover-for-global-applications" class="toc">ESA WorldCover for global applications</a>
  - <a href="#conservative-high-roughness-estimate" class="toc">Conservative high roughness estimate</a>
  - <a href="#stochastic-manning&#39;s-n-values" class="toc">Stochastic Manning's n values</a>
  - <a href="#integration-with-r.sim.water" class="toc">Integration with r.sim.water</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.manning* converts a land cover raster to a Manning's roughness coefficient raster for use in hydraulic and hydrological modeling.

Manning's roughness coefficient (Manning's n) quantifies the resistance to flow over a surface and is a key parameter in hydraulic simulations such as flood modeling, overland flow, and channel flow calculations.

The **input** parameter specifies the land cover raster map. The tool supports two standard land cover classification systems specified by **landcover**: NLCD (National Land Cover Database) used in the United States, and ESA WorldCover used globally.

Manning's coefficients for ESA WorldCover are based on values used by [QGIS Manning's Roughness Generator plugin by Azzam](https://github.com/mabdazzam/mannings_roughness_generator). For NLCD, the **source** parameter selects the source of Manning's n coefficients:

- **kalyanapu**: Values from Kalyanapu et al. (2009), suitable for shallow overland flow modeling (flow depths in mm to cm range). Available for NLCD only. This is the default for NLCD.
- **hecras**: Values from the HEC-RAS 2D User's Manual, suitable for deep flow and floodplain modeling (flow depths \> 0.3 m). Available for NLCD.

The **method** parameter controls which roughness estimate to use:

- **low**: Lower bound estimate (minimal surface resistance)
- **medium**: Typical conditions (default)
- **high**: Upper bound estimate (maximum surface resistance)
- **random**: Uniform random value between low and high bounds

For custom land cover classifications, use **landcover=custom** with a **rules** file in CSV format.

## <span id="notes">NOTES</span>

### <span id="source-of-values">Source of values</span>

Kalyanapu et al. (2009) does not include ranges for Manning's n values. These were estimated using 0.75/1.33 multipliers on the original single values to reflect ranges from Chow (1959). These multipliers were also used to estimate default values from ranges in the HEC-RAS 2D User's Manual.

Kalyanapu et al. (2009) does not include NLCD value for cultivated crops, this tool uses conventional tillage from McCuen (2005).

### <span id="custom-rules-file">Custom rules file</span>

For custom land cover classifications, provide a CSV file with the **rules** parameter. Two formats are supported:

Single value (used for all methods):

<div class="code">

    # code,n
    1,0.035
    2,0.120
    3,0.050

</div>

Three values (low, medium, high):

<div class="code">

    # code,n_low,n_medium,n_high
    1,0.025,0.035,0.045
    2,0.080,0.120,0.160
    3,0.040,0.050,0.060

</div>

Lines starting with `#` are treated as comments.

### <span id="uncertainty-analysis">Uncertainty Analysis</span>

Manning's n values are inherently uncertain due to spatial and temporal variability in vegetation density, surface conditions, and flow characteristics. The **method=random** option generates spatially uniform random values between low and high bounds for each land cover class, which can be used for Monte Carlo uncertainty analysis.

## <span id="examples">EXAMPLES</span>

### <span id="basic-usage-with-nlcd-land-cover">Basic usage with NLCD land cover</span>

Import NLCD into North Carolina sample dataset and convert it to Manning's n using Kalyanapu values for shallow overland flow:

<div class="code">

    r.manning input=nlcd_landcover output=mannings_n \
              landcover=nlcd source=kalyanapu

</div>

<div align="center" style="margin: 10px">

[<img src="r_manning.png" data-border="0" width="600" alt="Map of Manning&#39;s n values" />](r_manning.png)  
*Figure: Manning's n values for 2024 NLCD using Kalyanapu et al.*

</div>

### <span id="deep-flow-modeling">Deep flow modeling</span>

Use HEC-RAS values for flood modeling:

<div class="code">

    r.manning input=nlcd_landcover output=mannings_n \
              landcover=nlcd source=hecras

</div>

### <span id="esa-worldcover-for-global-applications">ESA WorldCover for global applications</span>

<div class="code">

    r.manning input=worldcover output=mannings_n \
              landcover=worldcover

</div>

### <span id="conservative-high-roughness-estimate">Conservative high roughness estimate</span>

<div class="code">

    r.manning input=nlcd_landcover output=mannings_n \
              landcover=nlcd source=kalyanapu method=high

</div>

### <span id="stochastic-manning's-n-values">Stochastic Manning's n values</span>

Generate random Manning's n values for stochastic simulation:

<div class="code">

    from grass.tools import Tools

    tools = Tools()

    for i in range(100):
        tools.r_manning(
            input="nlcd_landcover",
            output=f"mannings_n_{i}",
            landcover="nlcd",
            source="kalyanapu",
            method="random",
            seed=i,
        )

</div>

### <span id="integration-with-r.sim.water">Integration with r.sim.water</span>

Use the output with GRASS hydrological simulation:

<div class="code">

    r.manning input=nlcd_landcover output=mannings_n \
              landcover=nlcd source=kalyanapu

    r.sim.water elevation=dem dx=dx dy=dy \
                man=mannings_n depth=water_depth

</div>

## <span id="references">REFERENCES</span>

- HEC-RAS 2D User's Manual, Version 6.6. U.S. Army Corps of Engineers, Hydrologic Engineering Center. <https://www.hec.usace.army.mil/software/hec-ras/documentation.aspx>
- Kalyanapu, A. J., Burian, S. J., and McPherson, T. N. (2009). Effect of land use-based surface roughness on hydrologic model output. *Journal of Spatial Hydrology*, 9(2), 51-71. <https://scholarsarchive.byu.edu/josh/vol9/iss2/2/>
- McCuen, R. H. (2005). *Hydrologic Analysis and Design* (3rd ed.). Pearson Prentice Hall.
- Chow, V. T. (1959). *Open-Channel Hydraulics*. McGraw-Hill.
- Azzam, A. QGIS Manning's Roughness Generator plugin. <https://github.com/mabdazzam/mannings_roughness_generator>

## <span id="see-also">SEE ALSO</span>

*[r.sim.water](https://grass.osgeo.org/grass-stable/manuals/r.sim.water.html)*, *[r.recode](https://grass.osgeo.org/grass-stable/manuals/r.recode.html)*

## <span id="authors">AUTHORS</span>

Anna Petrasova, NCSU Center for Geospatial Analytics

## SOURCE CODE

Available at: [r.manning source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.manning) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.manning))

Latest change: Thursday Mar 12 16:41:53 2026 in commit: 3ddc671dc85d6fcd278d5abecfb3c0ddfd1b146c

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
