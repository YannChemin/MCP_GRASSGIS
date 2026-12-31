<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.stereo*** - Stereo DEM production from two overlapping planetary images via NASA ASP stereo + point2dem.

## KEYWORDS

[Planetary](Planetary.html), [Topography](topic_Topography.html), [stereo](keywords.html#stereo), [DEM](keywords.html#DEM), [ASP](keywords.html#ASP), [shape-from-stereo](keywords.html#shape-from-stereo)

## SYNOPSIS

<div id="name">

**p.stereo**  

</div>

**p.stereo --help**  

<div id="synopsis">

**p.stereo** \[-**bko**\] **left**=*string* **right**=*string* **output**=*name* **body**=*string* \[**workdir**=*string*\] \[**alignment**=*string*\] \[**algorithm**=*string*\] \[**spacing**=*float*\] \[**stereo_opts**=*string*\] \[**point2dem_opts**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-b**  
Run bundle_adjust before stereo

Improves relative camera alignment. Adds significant runtime. Requires bundle_adjust in PATH (part of ASP).

**-k**  
Keep intermediate ASP files after import

By default the stereo output directory is removed after the DEM is imported into GRASS.

**-o**  
Orthorectify both images after DEM production (mapproject)

Runs ASP mapproject to project each image onto the DEM. Imports orthorectified results as named_output_left and named_output_right.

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

**left**=*string* **\[required\]**  
Left input image (ISIS .cub, PDS .img, or GeoTIFF)

First (left/reference) overlapping image. Must be SPICE-initialised (.cub) for ISIS stereo mode.

**right**=*string* **\[required\]**  
Right input image (ISIS .cub, PDS .img, or GeoTIFF)

Second (right/match) overlapping image, same sensor and orbit pair.

**output**=*name* **\[required\]**  
Output GRASS DEM raster name

Name for output raster map

**body**=*string* **\[required\]**  
Planetary body

Target body — used to set semi-major and semi-minor axes for point2dem.

Options: *mars, moon, mercury, venus, titan, europa, enceladus, ceres*

**workdir**=*string*  
Working directory for ASP intermediate files

ASP writes large intermediate files (disparity, point cloud). Defaults to \$HOME/RSDATA/\<body\>/stereo/\<basename\>/.

**alignment**=*string*  
Stereo alignment method (--alignment-method)

affineepipolar works well for orbital nadir/oblique pairs; local_epipolar for very oblique or wide-baseline pairs.

Options: *affineepipolar, homography, local_epipolar, epipolar, none*

Default: *affineepipolar*

**algorithm**=*string*  
Stereo correlation algorithm (--stereo-algorithm)

asp_mgm (default) is accurate and memory-efficient for orbital imagery. asp_bm is fastest but less accurate. msmw2 handles large radiometric differences.

Options: *asp_bm, asp_sgm, asp_mgm, asp_final_mgm, msmw, msmw2, opencv_bm, opencv_sgbm*

Default: *asp_mgm*

**spacing**=*float*  
Output DEM posting/resolution in metres (--dem-spacing)

Defaults to 0 (point2dem auto-selects from point cloud density).

**stereo_opts**=*string*  
Extra options passed verbatim to stereo

E.g. "--corr-kernel 25 25 --subpixel-mode 2 --threads 8"

**point2dem_opts**=*string*  
Extra options passed verbatim to point2dem

E.g. "--median-filter-params 3 3 --erode-length 1"

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#pipeline" class="toc">PIPELINE</a>
- <a href="#input-images" class="toc">INPUT IMAGES</a>
- <a href="#parameters" class="toc">PARAMETERS</a>
- <a href="#flags" class="toc">FLAGS</a>
- <a href="#algorithms" class="toc">ALGORITHMS</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*p.stereo* produces a topographic DEM from a pair of overlapping planetary images using the [NASA Ames Stereo Pipeline (ASP)](https://github.com/NeoGeographyToolkit/StereoPipeline). It wraps the ASP `stereo` + `point2dem` pipeline, supplying the correct planetary ellipsoid parameters from the bodies/ JSON library, and imports the resulting DEM into the current GRASS mapset.

ASP must be installed separately and its binaries (`stereo`, `point2dem`) must be in the PATH or a standard location (see NOTES).

## <span id="pipeline">PIPELINE</span>

Three steps in sequence:

1.  **bundle_adjust** (optional, flag `-b`) — refines relative camera orientation to reduce residual pointing errors before correlation. Recommended for HiRISE and CaSSIS pairs.
2.  **stereo** — full stereo correlation producing a dense disparity map and point cloud (`run-PC.tif`). Algorithm and alignment method configurable.
3.  **point2dem** — converts the point cloud to a raster DEM using the body semi-major and semi-minor axes. Output GeoTIFF imported into GRASS via `r.import`.

The optional `-o` flag additionally runs `mapproject` on both input images, projecting them onto the DEM and importing as `<output>_left` and `<output>_right`.

## <span id="input-images">INPUT IMAGES</span>

Input images must be either:

- ISIS cubes (`.cub`) run through `spiceinit` (via *p.spiceinit* or ISIS3 directly)
- PDS raw images (`.img`) with matching label files — ASP reads these directly
- GeoTIFFs with RPC or map-projected coordinates

For HiRISE, HRSC, and CaSSIS stereo, use ISIS `.cub` files.

## <span id="parameters">PARAMETERS</span>

| Parameter         | Default                              | Description                                                                  |
|-------------------|--------------------------------------|------------------------------------------------------------------------------|
| `left=`           | required                             | Left/reference input image path                                              |
| `right=`          | required                             | Right/match input image path                                                 |
| `output=`         | required                             | Output GRASS DEM raster name                                                 |
| `body=`           | required                             | Planetary body (mars, moon, mercury, venus, titan, europa, enceladus, ceres) |
| `workdir=`        | `$HOME/RSDATA/<body>/stereo/<name>/` | Working directory for ASP intermediate files                                 |
| `alignment=`      | affineepipolar                       | Stereo alignment method                                                      |
| `algorithm=`      | asp_mgm                              | Stereo correlation algorithm                                                 |
| `spacing=`        | (auto)                               | Output DEM resolution in metres                                              |
| `stereo_opts=`    | (none)                               | Extra options passed verbatim to stereo                                      |
| `point2dem_opts=` | (none)                               | Extra options passed verbatim to point2dem                                   |

## <span id="flags">FLAGS</span>

| Flag | Effect                                               |
|------|------------------------------------------------------|
| `-b` | Run bundle_adjust before stereo (improves alignment) |
| `-k` | Keep intermediate ASP files after import             |
| `-o` | Orthorectify both images onto the DEM (mapproject)   |

## <span id="algorithms">ALGORITHMS</span>

| Algorithm        | Notes                                                             |
|------------------|-------------------------------------------------------------------|
| `asp_mgm`        | More Global Matching — best quality for orbital imagery (default) |
| `asp_sgm`        | Semi-Global Matching — good balance of speed/quality              |
| `asp_bm`         | Block matching — fastest, least accurate                          |
| `asp_final_mgm`  | MGM with final refinement pass                                    |
| `msmw` / `msmw2` | Multi-scale — handles large radiometric differences               |

## <span id="notes">NOTES</span>

- ASP is not included in the Planetary GRASS add-ons package. Download a binary release from [github.com/NeoGeographyToolkit/StereoPipeline](https://github.com/NeoGeographyToolkit/StereoPipeline/releases) and place `bin/` in your PATH.
- The module searches for ASP binaries in PATH and in `~/asp/bin`, `~/StereoPipeline/bin`, `/usr/local/asp/bin`, `/opt/asp/bin`.
- Stereo processing can require tens to hundreds of GB of temporary disk space. Use `workdir=` to direct intermediate files to a volume with sufficient space.
- Working directory structure:
  <div class="code">

      $workdir/stereo/    ← stereo correlation output (run-PC.tif, etc.)
      $workdir/ba/        ← bundle adjustment output (if -b)
      $workdir/dem/       ← point2dem output DEM GeoTIFF
      $workdir/ortho_*/   ← mapproject output (if -o)

  </div>
- Pass additional ASP flags via `stereo_opts=` and `point2dem_opts=`.
- For the Moon: `point2dem_opts="--datum D_MOON"` uses the LOLA areoid.

## <span id="example">EXAMPLE</span>

<div class="code">

    # HiRISE stereo pair already spiceinit'd as ISIS cubes

    p.stereo \
        left=ESP_011531_1755_RED.cub \
        right=ESP_019853_1755_RED.cub \
        output=hirise_dem \
        body=mars \
        alignment=affineepipolar \
        algorithm=asp_mgm \
        workdir=$HOME/RSDATA/Mars/stereo/mawrth \
        -b -o

    r.colors map=hirise_dem color=srtm
    d.shade shade=hirise_dem color=hirise_dem_left brighten=40

</div>

## <span id="references">REFERENCES</span>

Beyer, R.A., Alexandrov, O., & McMichael, S. (2018). "The Ames Stereo Pipeline: NASA's open source software for deriving and processing terrain data." *Earth and Space Science*, 5, 537–548.

Moratto, Z., Broxton, M., Beyer, R.A., Lundy, M., & Husmann, K. (2010). "Ames Stereo Pipeline, NASA's Open Source Automated Stereogrammetry Software." *Lunar and Planetary Science Conference*, 41, abstract 2364.

## <span id="see-also">SEE ALSO</span>

*p.in.archive*, *p.spiceinit*, *p.cam2map*, *p.photoclinometry*, *r.import*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.stereo source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.stereo) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.stereo))

Latest change: Wednesday Dec 02 18:36:42 2026 in commit: 80dd16a76cacb7f786d8d809112a9539692ee185

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.7.0dev Reference Manual

</div>
