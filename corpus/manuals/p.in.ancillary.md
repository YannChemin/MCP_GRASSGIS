<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.in.ancillary*** - Import ancillary planetary data layers for landing-site analysis.

## KEYWORDS

[Planetary](Planetary.html), [Import & Export](topic_Import_&_Export.html), [import](keywords.html#import), [ancillary](keywords.html#ancillary)

## SYNOPSIS

<div id="name">

**p.in.ancillary**  

</div>

**p.in.ancillary --help**  

<div id="synopsis">

**p.in.ancillary** \[-**nid**\] **input**=*name* **output**=*name* **type**=*string* \[**scale**=*float*\] \[**offset**=*float*\] \[**resample**=*string*\] \[**memory**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-n**  
Normalize output to \[0,1\]

**-i**  
Invert normalization (high input = low suitability)

**-d**  
Generate companion crater density raster (type=craters only)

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
Input file (raster, vector, or crater CSV)

Name of input file

**output**=*name* **\[required\]**  
Output GRASS map name (raster or vector)

Name for output raster map

**type**=*string* **\[required\]**  
Data type

Options: *thermal_inertia, temperature, albedo, feo, tio2, omat, mineralogy, crust_thickness, gravity_gradient, weh, volatile_proxy, craters, geology_units, custom*

Default: *custom*

**thermal_inertia**: Thermal inertia (TIU)

**temperature**: Surface temperature (K)

**albedo**: Surface albedo

**feo**: FeO abundance (wt-%)

**tio2**: TiO2 abundance (wt-%)

**omat**: Optical maturity index

**mineralogy**: Generic mineralogy raster

**crust_thickness**: Crustal thickness (km)

**gravity_gradient**: Gravity gradient (Eotvos)

**weh**: Water equivalent hydrogen (wt-%)

**volatile_proxy**: Generic volatile proxy

**craters**: Impact crater database CSV

**geology_units**: Geologic unit vector/raster

**custom**: User-defined

**scale**=*float*  
Multiplicative scale factor (0 = auto from type defaults)

Default: *0*

**offset**=*float*  
Additive offset applied after scale

Default: *0*

**resample**=*string*  
Resampling method for reprojection

Options: *nearest, bilinear, bicubic, bilinear_f, bicubic_f*

Default: *bilinear_f*

**memory**=*integer*  
Maximum memory in MB

Default: *300*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#crater-database-import" class="toc">Crater database import</a>
  - <a href="#weh-and-volatile-proxies-(turchinskaya-&amp;-slyuta-2024)" class="toc">WEH and volatile proxies (Turchinskaya &amp; Slyuta 2024)</a>
- <a href="#parameters" class="toc">PARAMETERS</a>
- <a href="#flags" class="toc">FLAGS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

**p.in.ancillary** imports ancillary planetary data layers — thermal inertia, surface temperature, albedo, elemental abundances (FeO, TiO2, OMAT), mineral maps, crustal thickness, gravity gradients, water equivalent hydrogen (WEH), volatile proxies, impact crater databases, and geologic unit maps — into GRASS GIS.

The `type=` parameter selects appropriate scale factors and import strategies so common datasets arrive in standard physical units without manual configuration.

### <span id="crater-database-import">Crater database import</span>

When `type=craters` the input is a Robbins & Hynek (2012) or similar CSV file. Columns used (1-indexed): 1 (crater ID), 2 (latitude), 3 (longitude), 4 (diameter km), 5 (depth km), 6 (morphology). Output is a GRASS vector point map with attributes.

### <span id="weh-and-volatile-proxies-(turchinskaya-&-slyuta-2024)">WEH and volatile proxies (Turchinskaya & Slyuta 2024)</span>

WEH data (e.g., from LRO/LEND neutron spectrometry) is imported as a raster. Turchinskaya & Slyuta (2024) rank Luna-27 candidate sites by WEH concentration (0.1–0.2 wt% and 0.2–0.3 wt%) as the primary scientific criterion.

## <span id="parameters">PARAMETERS</span>

| Parameter  | Default      | Description                                                                                                                                                                                      |
|------------|--------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `input`    | *required*   | Input file (raster, vector, or crater CSV)                                                                                                                                                       |
| `output`   | *required*   | Output GRASS map name                                                                                                                                                                            |
| `type`     | *required*   | Data type: `thermal_inertia`, `temperature`, `albedo`, `feo`, `tio2`, `omat`, `mineralogy`, `crust_thickness`, `gravity_gradient`, `weh`, `volatile_proxy`, `craters`, `geology_units`, `custom` |
| `scale`    | 0 (auto)     | Multiplicative scale factor; 0 = auto from type defaults                                                                                                                                         |
| `offset`   | 0            | Additive offset applied after scale                                                                                                                                                              |
| `resample` | `bilinear_f` | Resampling method for reprojection                                                                                                                                                               |
| `memory`   | 300          | Maximum memory in MB                                                                                                                                                                             |

## <span id="flags">FLAGS</span>

| Flag | Description                                        |
|------|----------------------------------------------------|
| `-n` | Normalise output to \[0, 1\]                       |
| `-r` | Set computational region to match the imported map |

## <span id="examples">EXAMPLES</span>

<div class="code">

    # Import Clementine-derived FeO abundance
    p.in.ancillary input=lunar_feo.tif output=feo type=feo

    # Import LRO/LEND WEH raster, normalise to [0,1]
    p.in.ancillary input=lend_weh.tif output=weh type=weh -n

    # Import Robbins crater database
    p.in.ancillary input=Lunar_Impact_Crater_Database_v08Sep2015.csv \
                   output=craters type=craters

</div>

## <span id="notes">NOTES</span>

Scale factors and physical units for each `type=` value are hardcoded to match the canonical planetary dataset distributions (LRO, MESSENGER, Dawn, Cassini). Verify the applied conversion by checking the output map's history metadata (`r.support -h`) after import. The crater-database import path creates a GRASS vector map; the spatial index is built automatically.

## <span id="see-also">SEE ALSO</span>

*[p.in.pds](p.in.pds.html), [p.in.dem](p.in.dem.html), [r.import](https://grass.osgeo.org/grass-stable/manuals/r.import.html)*

## <span id="references">REFERENCES</span>

- Robbins, S.J. & Hynek, B.M. (2012) A new global database of Mars impact craters ≥1 km. *Journal of Geophysical Research: Planets* 117, E05004. \[crater database format\]
- Lucey, P.G. et al. (2000) Lunar iron and titanium abundance algorithms based on final processing of Clementine UV-VIS images. *Journal of Geophysical Research: Planets* 105(E8), 20297–20305. doi:10.1029/1999JE001117
- Turchinskaya, O.I. & Slyuta, E.N. (2024) Landing site choice for Luna-27 mission in the Moon South Polar Region. *Acta Astronautica* 222, 346–358. doi:10.1016/j.actaastro.2024.06.011 *(WEH as primary science criterion)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.in.ancillary source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.in.ancillary) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.in.ancillary))

Latest change: Saturday Jun 13 17:04:44 2026 in commit: 3a6599987904297998606f4d5095b58b112ed0e0

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
