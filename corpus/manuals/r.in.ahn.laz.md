<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.in.ahn.laz*** - Downloads LAZ tiles from the AHN (Actueel Hoogtebestand Nederland (AHN), versions 2–6, and optionally processes each tile with a user-provided script.

## KEYWORDS

[lidar](lidar.html), [point cloud](topic_point_cloud.html), [import](keywords.html#import)

## SYNOPSIS

<div id="name">

**r.in.ahn.laz**  

</div>

**r.in.ahn.laz --help**  

<div id="synopsis">

**r.in.ahn.laz** \[-**k**\] **version**=*string* \[**vector**=*name*\] \[**directory**=*name*\] \[**laz_files**=*name*\] \[**script**=*name*\] \[**output**=*name*\] \[**memory**=*memory in MB*\] \[**nprocs**=*integer*\] \[**max_inputs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-k**  
Keep downloaded LAZ files

Do not delete LAZ files after processing with the user script. By default, each LAZ file is deleted after the script has been run on it.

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

**version**=*string* **\[required\]**  
AHN version

AHN version to download

Options: *2, 3, 4, 5, 6*

**vector**=*name*  
Vector layer to filter tiles

If provided, only AHN tiles that overlap with this vector layer (and the computational region) will be downloaded and processed.

**directory**=*name*  
Output directory for LAZ data

Output directory to which the LAZ data is downloaded (default = working directory)

**laz_files**=*name*  
CSV file with list of downloaded LAZ files

Save the path + names of the downloaded LAZ files to a file

**script**=*name*  
Python script to run for each LAZ tile

Python script to process each LAZ tile.

**output**=*name*  
Name of the final patched output raster

If a script is provided, this is used as the base name for the final patched output raster(s). For multi-output scripts, the suffix from each raster is appended.

**memory**=*memory in MB*  
Maximum memory to be used (in MB)

Cache size for raster rows

Default: *300*

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

**max_inputs**=*integer*  
Maximum number of rasters passed to a single r.patch call

Larger values reduce number of intermediate batches but may exceed OS command length limits

Default: *250*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#modes-of-operation" class="toc">Modes of operation</a>
  - <a href="#user-script-interface" class="toc">User script interface</a>
- <a href="#note" class="toc">NOTE</a>
  - <a href="#projection-and-extent" class="toc">Projection and extent</a>
  - <a href="#parallel-processing-and-masks" class="toc">Parallel processing and masks</a>
  - <a href="#disk-usage" class="toc">Disk usage</a>
  - <a href="#batching-of-patch-operations" class="toc">Batching of patch operations</a>
  - <a href="#requirements" class="toc">Requirements</a>
  - <a href="#known-issues" class="toc">KNOWN ISSUES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#example-1" class="toc">Example 1</a>
  - <a href="#example-2" class="toc">Example 2</a>
  - <a href="#example-3" class="toc">Example 3</a>
  - <a href="#example-4" class="toc">Example 4</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

\_r.in.ahn.laz\_: Downloads 1 x 1 km LAZ tiles from the AHN (Actueel Hoogtebestand Nederland (AHN), versions 2–6) overlapping with the computational region. Optionally runs a user-provided Python script for each downloaded tile, and patches the resulting raster layers.

### <span id="modes-of-operation">Modes of operation</span>

\_r.in.ahn.laz\_ has two modes of operation, selected by whether the **script=** option is given. If the **script=** parameter is not provided, the module just downloads every LAZ tile that intersects the current region and either prints their full paths to standard output or, if **laz_files=** is given, writes them to that file. No raster output is produced.

If **script=**, a user Python script, is given, the module download the tile(s), and runs for each tile the script. After all tiles are processed, the per-tile outputs are patched into one or more final maps whose names are built from **output=** and the suffixes declared by the script (see \_User script interface\_ below). In this mode, **output=** is required.

### <span id="user-script-interface">User script interface</span>

A user script is a plain Python file that should have the following structure:

I. The **first non-comment, non-blank line** must be a `SUFFIXES` declaration. This is a list of strings, one per output map the script produces. For example ,if the script creates a dtm and dsm, the line could be: `SUFFIXES = ["_dtm", "_dsm"]`. For a single-output script, use `SUFFIXES = [""]`.

II\. The rest of the file is Python code you want to be executed. When the script runs, the following names are pre-injected into its global namespace.

- `LAZ`: Full path to the LAZ tile file that was just downloaded.
- `OUTPUT`: Unique per-tile name prefix. Every map the script creates whose name starts with `OUTPUT + suffix` (where suffix is one of the strings in `SUFFIXES`) is collected for patching.
- `THREADS`: Per-tile thread budget. Scripts that run internally parallel work, for example, a threaded PDAL reader, should size it with `THREADS` so that workers x per-tile-threads does not oversubscribe the CPU when **nprocs** \> 1. With **nprocs=1** it equals all cores. Scripts that ignore `THREADS` are unaffected.

In addition, `os` and `gs` are both pre-imported for convenience, so there is no need to import them in the script.

The script must produce one raster or vector map per declared suffix, named exactly `OUTPUT + suffix`. Maps whose names match `OUTPUT*` but whose suffix is not in `SUFFIXES` are treated as intermediate and removed automatically after the tile completes (the module warns once, on the first tile, when this happens). Maps that do not start with `OUTPUT` are left alone. The user script is responsible for cleaning those up itself.

After all tiles are processed, each declared suffix produces one patched map named **output + suffix**. For a single-output script with `SUFFIXES = [""]`, the final map is simply **output**.

## <span id="note">NOTE</span>

### <span id="projection-and-extent">Projection and extent</span>

The current project must use EPSG:28992 (Amersfoort / RD New). The module aborts otherwise. This is the native AHN CRS; reprojecting LAZ data on the fly is out of scope.

Note that if the computational region extends outside the AHN extent, a warning is emitted and only the overlap is imported. If the region lies entirely outside, the module aborts.

### <span id="parallel-processing-and-masks">Parallel processing and masks</span>

When a raster mask is active in the mapset, parallel processing is not supported. If **nprocs=** is set to more than 1 and a mask is active, the module warns and falls back to **nprocs=1** for the entire run. Disable the mask if parallel processing is needed.

### <span id="disk-usage">Disk usage</span>

Each LAZ tile is downloaded to **directory=** (or the current working directory if not set). By default, each tile is deleted after the user script has processed it. Use **-k** to keep the LAZ files on disk.

### <span id="batching-of-patch-operations">Batching of patch operations</span>

When many tiles are requested, \_r.in.ahn.laz\_ patches raster outputs in batches of at most **max_inputs=** inputs (default 50), recursing until a single mosaic remains. This avoids hitting the OS command-line length limit and the "too many open files" limit. If you do hit the latter, lower **max_inputs=**, lower **nprocs=**, or raise your OS file-descriptor limit (`ulimit -n`).

**max_inputs=** is not implemented for the patching of vetor outputs. Therefore, vector outputs are patched in a single \_v.patch\_ call, and **max_inputs=** has no effect on them. If the number of per-tile vectors is large enough to exceed an OS limit, \_r.in.ahn.laz\_ aborts with a clear fatal message naming the limit.

### <span id="requirements">Requirements</span>

- GRASS GIS ≥ 8.5 (uses `gs.RegionManager`, which was introduced in version 8.5).
- Network access to the AHN LAZ object storage bucket.
- Whatever the user script itself needs. For instance, \_r.in.pdal\_ must be installed if the script uses it.

### <span id="known-issues">KNOWN ISSUES</span>

A single failed tile download is reported as a warning and the tile is skipped; the module continues with the remaining tiles. If \_all\_ downloads fail, the module aborts.

## <span id="examples">EXAMPLES</span>

All examples assume the current project is in EPSG:28992 and the computational region has been set to an area of interest inside the Netherlands.

### <span id="example-1">Example 1</span>

Download every AHN4 LAZ tile that intersects the current region into `/tmp/laz`, and save the list of file paths to `ahn_files.txt`:

<div class="code">

    g.region n=436948 s=430912 w=90450 e=98479 res=0.5
    r.in.ahn.laz version=4 directory=/tmp/laz laz_files=ahn_files.txt

</div>

No GRASS raster is produced; the downloaded files remain on disk.

### <span id="example-2">Example 2</span>

Create a DTM mosaic with the user script `make_dtm.py`:

<div class="code">

    SUFFIXES = [""]

    gs.run_command(
        "r.in.pdal",
        input=LAZ,
        output=OUTPUT,
        method="mean",
        resolution=0.5,
        class_filter="2",
        flags="o",
    )

</div>

Run it:

<div class="code">

    g.region n=436948 s=430912 w=90450 e=98479 res=0.5
    r.in.ahn.laz \
        version=4 \
        script=make_dtm.py \
        output=ahn4_dtm \
        nprocs=4 \
        memory=8000

</div>

Result: a single raster **ahn4_dtm** covering the region, patched from per-tile rasters. The LAZ files are deleted as they are processed. Note, normally one would want to import the AHN DTM directly using the `r.in.ahn` module.

### <span id="example-3">Example 3</span>

DTM + DSM in one pass with user script `dtm_dsm.py`:

<div class="code">

    SUFFIXES = ["_dtm", "_dsm"]

    # DTM from ground points
    gs.run_command(
        "r.in.pdal",
        input=LAZ,
        output=OUTPUT + "_dtm",
        method="mean",
        resolution=0.5,
        class_filter="2",
        flags="o",
    )

    # DSM from first returns
    gs.run_command(
        "r.in.pdal",
        input=LAZ,
        output=OUTPUT + "_dsm",
        method="max",
        resolution=0.5,
        return_filter="first",
        flags="o",
    )

</div>

Run it:

<div class="code">

    r.in.ahn.laz \
        version=5 \
        script=dtm_dsm.py \
        output=zuiderpark \
        nprocs=8 memory=20000 max_inputs=25

</div>

Result: two rasters, **zuiderpark\\dtm** and **zuiderpark\\dsm**. The suffixes declared in `SUFFIXES` are appended to **output=** to form the final map names. Note, normally one would want to import the AHN DTM and DSM directly using the `r.in.ahn` module.

### <span id="example-4">Example 4</span>

If the user script produces extra maps whose suffix is not in `SUFFIXES`, those are cleaned up automatically. This lets a script use intermediate maps without polluting the mapset: user script `chm.py`:

<div class="code">

    SUFFIXES = ["_chm"]

    # Intermediate DTM (ground points, class 2).
    # These are not in SUFFIXES, so they will beremoved
    # after this tile.
    gs.run_command(
        "r.in.pdal",
        input=LAZ, output=OUTPUT + "_dtm",
        method="mean", resolution=0.5,
        class_filter="2",
        flags="o",
    )

    # Intermediate DSM (first returns, highest surface). Also not in SUFFIXES.
    gs.run_command(
        "r.in.pdal",
        input=LAZ, output=OUTPUT + "_dsm",
        method="max", resolution=0.5,
        return_filter="first",
        flags="o",
    )

    # Final output is the Canopy Height Model = DSM - DTM.
    gs.mapcalc(
        f"{OUTPUT}_chm = max(0.0, {OUTPUT}_dsm - {OUTPUT}_dtm)",
    )

</div>

The `_dtm` and `_dsm` per-tile rasters are intermediates and get cleaned up after each tile; only `_chm` is kept and patched into the final mosaic `output_chm`.

<div class="code">

    r.in.ahn.laz \
        version=5 \
        script=chm.py \
        output=zuiderpark \
        nprocs=8 memory=20000 max_inputs=25

</div>

Result: a raster **zuiderpark\\chm**. Note, in most cases it will be faster to use the `r.in.ahn` module to obtain the CHM. Use the example above if you want the CHM at an higher resultion.

## <span id="see-also">SEE ALSO</span>

[\_r.in.pdal\_](https://grass.osgeo.org/grass-stable/manuals/r.in.pdal.html)\_,\_ [\_r.in.ahn\_](https://grass.osgeo.org/grass-stable/manuals/addons/r.in.ahn.html)

## <span id="author">AUTHOR</span>

[Paulo van Breugel](https://ecodiv.earth), [HAS green academy](https://has.nl), [Innovative Biomonitoring research group](https://www.has.nl/en/research/professorships/innovative-bio-monitoring-professorship/), [Climate-robust Landscapes research group](https://www.has.nl/en/research/professorships/climate-robust-landscapes-professorship/)

## SOURCE CODE

Available at: [r.in.ahn.laz source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.in.ahn.laz) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.in.ahn.laz))

Latest change: Wednesday Sep 30 02:05:52 2026 in commit: c9c0885192ac1674bdb2516c91c6e5e0d5396c0e

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
