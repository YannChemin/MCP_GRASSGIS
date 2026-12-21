<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.in.ecmwf*** - Downloads ECMWF open-data forecasts (IFS 0.25 or 0.1 degree, AIFS 0.25 degree) and imports them as space-time raster datasets.

## KEYWORDS

[temporal](temporal.html), [import](topic_import.html), [forecast](keywords.html#forecast), [weather](keywords.html#weather), [ECMWF](keywords.html#ECMWF)

## SYNOPSIS

<div id="name">

**t.in.ecmwf**  

</div>

**t.in.ecmwf --help**  

<div id="synopsis">

**t.in.ecmwf** \[-**bdl**\] **datasets**=*string*\[,*string*,...\] \[**resolution**=*string*\] \[**parameters**=*string*\[,*string*,...\]\] \[**levels**=*string*\[,*string*,...\]\] \[**members**=*string*\[,*string*,...\]\] \[**steps**=*string*\[,*string*,...\]\] \[**date**=*string*\] \[**time**=*string*\] \[**area**=*north,west,south,east*\[,*north,west,south,east*,...\]\] \[**source**=*string*\] \[**output_prefix**=*string*\] \[**resample**=*string*\] \[**cache_dir**=*name*\] \[**nprocs**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-b**  
Bundle: download every available step of the run, up to 15 days (360 h)

**-d**  
De-accumulate accumulated fields (tp, cp, sf, ro, ssrd, ...) into amounts per step interval

**-l**  
List the run, steps, parameters, levels and members of each dataset, then exit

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

**datasets**=*string\[,*string*,...\]* **\[required\]**  
Forecast datasets to download, processed one after the other in the given order

Options: *ifs_oper, ifs_enfo, ifs_enfo_ep, ifs_wave, ifs_waef, ifs_waef_ep, aifs_single, aifs_ens, aifs_ens_cf*

Default: *ifs_oper*

**ifs_oper**: IFS control forecast (oper/fc, formerly HRES)

**ifs_enfo**: IFS ensemble perturbed members (enfo/ef)

**ifs_enfo_ep**: IFS ensemble probabilities (enfo/ep)

**ifs_wave**: IFS wave control forecast (wave/fc)

**ifs_waef**: IFS wave ensemble members (waef/ef)

**ifs_waef_ep**: IFS wave ensemble probabilities (waef/ep)

**aifs_single**: AIFS Single forecast (0.25 degree only)

**aifs_ens**: AIFS ENS perturbed members (0.25 degree only)

**aifs_ens_cf**: AIFS ENS control member (0.25 degree only)

**resolution**=*string*  
Grid spacing in degrees

Options: *0.25, 0.1, best*

Default: *0.25*

**0.25**: 0.25 degree grid (all datasets)

**0.1**: 0.1 degree grid (IFS datasets only, published 2 hours after 0.25)

**best**: 0.1 degree where the run is already published at 0.1, 0.25 degree otherwise

**parameters**=*string\[,*string*,...\]*  
ECMWF parameter short names (for example 2t,tp,10u,10v,msl,ro,swh); use -l to list what a dataset offers

Default: *2t,tp*

**levels**=*string\[,*string*,...\]*  
Levels to keep for multi-level parameters (pressure levels in hPa, soil layers 1-4); default all levels

**members**=*string\[,*string*,...\]*  
Ensemble members to keep, as numbers or ranges (for example 1-10,25); default all members

**steps**=*string\[,*string*,...\]*  
Forecast steps in hours to download, as numbers or ranges (for example 0-72,96); ignored with -b

Default: *0-24*

**date**=*string*  
Forecast run date, YYYY-MM-DD (default the latest complete run)

**time**=*string*  
Forecast run hour in UTC (default the latest complete run)

Options: *00, 06, 12, 18*

**area**=*north,west,south,east\[,*north,west,south,east*,...\]*  
Bounding box in WGS84 degrees (default the current region)

**source**=*string*  
Server to download from

Options: *ecmwf, aws, google*

Default: *ecmwf*

**ecmwf**: data.ecmwf.int (rolling archive of about 4 days)

**aws**: Amazon S3 mirror

**google**: Google Cloud Storage mirror

**output_prefix**=*string*  
Prefix of the output STRDS names, \<output_prefix\>\_\<dataset\>\_\<parameter\>\[\_\<level\>\]

Default: *ecmwf*

**resample**=*string*  
Resampling method used by r.import when the project is not in WGS84

Options: *nearest, bilinear, bicubic, lanczos, bilinear_f, bicubic_f, lanczos_f*

Default: *nearest*

**cache_dir**=*name*  
Directory to keep downloaded GRIB fields in, reused by later runs (default a temporary directory)

**nprocs**=*integer*  
Number of threads for parallel computing

Number of parallel downloads within a dataset

Default: *4*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#datasets" class="toc">Datasets</a>
  - <a href="#resolution" class="toc">Resolution</a>
  - <a href="#run-and-steps" class="toc">Run and steps</a>
  - <a href="#parameters,-levels-and%0Amembers" class="toc">Parameters, levels and members</a>
  - <a href="#output" class="toc">Output</a>
  - <a href="#cache" class="toc">Cache</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*t.in.ecmwf* downloads real-time forecasts from the [ECMWF open data](https://www.ecmwf.int/en/forecasts/datasets/open-data) service and imports each requested parameter as a space-time raster dataset (STRDS). It covers the IFS forecasts at 0.25 degree and, since 20 October 2026, at 0.1 degree, and the AIFS (machine learning) forecasts at 0.25 degree.

Only the requested fields are transferred. Each forecast file comes with a JSON index giving the byte offset and length of every GRIB message, and the module fetches just those messages with HTTP range requests. They are cropped to the area (by default the current region, plus one grid cell on each side), imported with *r.import*, and registered with their valid time.

### <span id="datasets">Datasets</span>

The **datasets** option takes one or more of:

| Dataset     | Model       | Stream/type | Content                          | 0.1 degree |
|-------------|-------------|-------------|----------------------------------|------------|
| ifs_oper    | IFS         | oper/fc     | Control forecast (formerly HRES) | yes        |
| ifs_enfo    | IFS         | enfo/ef     | Ensemble, 50 perturbed members   | yes        |
| ifs_enfo_ep | IFS         | enfo/ep     | Ensemble probabilities           | yes        |
| ifs_wave    | IFS         | wave/fc     | Wave control forecast            | yes        |
| ifs_waef    | IFS         | waef/ef     | Wave ensemble, 50 members        | yes        |
| ifs_waef_ep | IFS         | waef/ep     | Wave ensemble probabilities      | yes        |
| aifs_single | AIFS Single | oper/fc     | ML deterministic forecast        | no         |
| aifs_ens    | AIFS ENS    | enfo/pf     | ML ensemble perturbed members    | no         |
| aifs_ens_cf | AIFS ENS    | enfo/cf     | ML ensemble control member       | no         |

With several datasets, they are queued: each dataset is downloaded and imported completely before the next one starts. A parameter missing from one dataset (for example *swh* in *ifs_oper*, or *tp* in *ifs_wave*) is skipped there with a warning. The module fails when a dataset offers none of the parameters, or when a parameter is in none of the datasets.

### <span id="resolution">Resolution</span>

**resolution=0.25** (the default) uses the 0.25 degree grid, available for every dataset. **resolution=0.1** uses the 0.1 degree grid (IFS only). The module fails for an AIFS dataset at that resolution. **resolution=best** takes 0.1 degree when the run is already published at 0.1 degree, and 0.25 degree otherwise. ECMWF publishes the 0.1 degree files 2 hours after the 0.25 degree ones, so right after a new run the 0.25 degree grid of the newest run is preferred to the 0.1 degree grid of the previous run. AIFS datasets always use 0.25 degree under *best*.

At 0.1 degree, ECMWF splits each step into a surface file (`-sfc`) and a pressure-level file (`-pl`). The module reads the surface index first and the pressure-level index only for parameters not found there.

### <span id="run-and-steps">Run and steps</span>

By default the latest complete run is used. A run counts as complete when its last step is on the server. **date** and **time** select a given run, and both must be given. The ECMWF server keeps about four days of runs. The mirrors (**source=aws** or **source=google**) keep more.

**steps** selects forecast steps in hours, as numbers and ranges (`0-72,96`). Steps that a run does not publish are ignored. The IFS publishes 0-144 h every 3 hours and 150-360 h every 6 hours for the 00 and 12 UTC runs, and 0-144 h every 3 hours for the 06 and 18 UTC runs. AIFS publishes 0-360 h every 6 hours. Probabilities (*\_ep* datasets) come as intervals (such as 0-24 h) in two files (240 h and 360 h), and **steps** selects the intervals by their end.

The **-b** flag (bundle) downloads every available step of the run, up to 15 days (360 h), in place of **steps**. Without **date** and **time**, it takes the latest run that reaches 15 days (00 or 12 UTC for the IFS, as the 06 and 18 UTC runs stop at 144 h). Combined with several datasets, the bundles are downloaded one after the other.

### Parameters, levels and members

**parameters** takes ECMWF short names (2t, tp, 10u, 10v, msl, ro, swh, ...). The **-l** flag prints, for each dataset, the chosen resolution and run, the published steps, and every parameter with its level type, levels and size per step, then exits without downloading.

For multi-level parameters (pressure levels, soil layers), **levels** restricts the levels; by default all levels of the parameter are kept. For ensembles, **members** restricts the members (`1-10,25`); by default all members are kept. An ensemble at 0.1 degree is large (about 1.7 MB per member, parameter and step before cropping), and the module reports the download size before starting.

### <span id="output">Output</span>

One STRDS is created per parameter and level, named `<output_prefix>_<dataset>_<parameter>[_<level>]`, for example *ecmwf_ifs_oper_2t* or *ecmwf_ifs_oper_t_850*. Maps are named `<strds>_<run YYYYMMDDHH>_<step>` for points in time and `<strds>_<run>_<start>_<end>` for intervals. Ensemble members go into the same STRDS and carry the semantic label `mNN`, so that `ecmwf_ifs_enfo_2t.m07` selects member 7 in the temporal modules.

Values are in the native ECMWF units (K, m, Pa, J m-2, ...), and the STRDS description gives the unit. Precipitation and snowfall are in m of water in the IFS datasets, but in kg m-2 (mm) in the AIFS datasets. The time stamps follow the meaning of each field:

- instantaneous fields (2t, msl, swh, ...) get a point in time at the valid time;
- fields accumulated since the start of the forecast (tp, cp, sf, ro, ssrd, ssr, str, strd, ttr, ewss, nsss, ...) get the interval from the run time to the valid time. Step 0 is skipped, as it is zero;
- with **-d**, accumulated fields are de-accumulated into the amount of each interval between two consecutive downloaded steps. Packing noise makes small negative differences, which are clipped to zero for fields that cannot be negative (precipitation, snowfall, runoff, downward radiation);
- *mx2t3*, *mn2t3*, *10fg3* (and the 6 hour versions) get their 3 or 6 hour window, and *10fg* the interval since the previous published step;
- probabilities get their interval.

The STRDS semantic type is *sum* for accumulated fields, *max* or *min* for extremes, and *mean* otherwise. An existing STRDS is replaced, with its maps, only with **--overwrite**.

### <span id="cache">Cache</span>

Downloaded GRIB messages are stored under **cache_dir**, one file per message, by resolution, run, dataset and step. A later call with the same **cache_dir** reuses them, for example to import another area or to add de-accumulation. Without **cache_dir**, a temporary directory is used and removed at the end.

## <span id="notes">NOTES</span>

The module needs the GDAL Python bindings with the GRIB driver, and no other extra Python package. Downloads run in parallel within a dataset (**nprocs**, default 4). Please keep this number small: the ECMWF server is shared.

In a project that is not in WGS84, *r.import* reprojects the fields with the **resample** method, at a resolution it estimates from the grid (about 25 km or 10 km), not at the resolution of the region.

An area crossing the antimeridian is not supported. Import the east and west parts separately.

ECMWF open data is distributed under the CC-BY-4.0 licence. Credit ECMWF in products derived from it.

## <span id="examples">EXAMPLES</span>

List what the 0.1 degree control forecast offers:

<div id="cb1" class="sourceCode">

``` sourceCode
t.in.ecmwf -l datasets=ifs_oper resolution=0.1
```

</div>

Download the 15-day forecast of temperature, precipitation and runoff for Nepal and Bangladesh at the best resolution, with precipitation and runoff per step, for the control forecast and then the AIFS:

<div id="cb2" class="sourceCode">

``` sourceCode
g.region n=31 s=20 w=80 e=93 res=0.1
t.in.ecmwf -b -d datasets=ifs_oper,aifs_single resolution=best \
    parameters=2t,tp,ro cache_dir=$HOME/RSDATA/ecmwf_cache
t.rast.list ecmwf_ifs_oper_tp columns=name,start_time,end_time
```

</div>

Ensemble members 1 to 10 of the 2 m temperature for the next 3 days, and the probability of more than 10 mm and 25 mm of rain in 24 hours:

<div id="cb3" class="sourceCode">

``` sourceCode
t.in.ecmwf datasets=ifs_enfo,ifs_enfo_ep resolution=0.1 \
    parameters=2t,tpg10,tpg25 members=1-10 steps=0-72
t.rast.list ecmwf_ifs_enfo_2t.m03
```

</div>

Temperature at 850 and 500 hPa, at 0.1 degree:

<div id="cb4" class="sourceCode">

``` sourceCode
t.in.ecmwf datasets=ifs_oper resolution=0.1 parameters=t levels=850,500
```

</div>

## <span id="see-also">SEE ALSO</span>

*[r.import](https://grass.osgeo.org/grass-stable/manuals/r.import.html), [t.create](https://grass.osgeo.org/grass-stable/manuals/t.create.html), [t.in.era5](t.in.era5.html), [t.rast.list](https://grass.osgeo.org/grass-stable/manuals/t.rast.list.html), [t.register](https://grass.osgeo.org/grass-stable/manuals/t.register.html)*

[ECMWF open data: real-time forecasts from IFS and AIFS](https://confluence.ecmwf.int/spaces/DAC/pages/272310539/ECMWF+open+data+real-time+forecasts+from+IFS+and+AIFS), [What's new at 0.1°](https://confluence.ecmwf.int/spaces/DAC/pages/738041087/ECMWF+open+data+what+s+new+at+0.1%C2%B0)

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [t.in.ecmwf source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/t.in.ecmwf) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/t.in.ecmwf))

Latest change: Friday Oct 23 08:39:03 2026 in commit: 5ee76c9a25ab2a0b5bf3e5a9c46e25564bc30cbe

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
