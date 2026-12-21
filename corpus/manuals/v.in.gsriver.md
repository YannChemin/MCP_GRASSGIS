<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.in.gsriver*** - Downloads and imports the GSriver global river vector dataset.

## KEYWORDS

[vector](vector.html), [import](topic_import.html), [hydrology](keywords.html#hydrology), [rivers](keywords.html#rivers), [network](keywords.html#network)

## SYNOPSIS

<div id="name">

**v.in.gsriver**  

</div>

**v.in.gsriver --help**  

<div id="synopsis">

**v.in.gsriver** \[-**rkp**\] **output**=*name* **continent**=*string*\[,*string*,...\] \[**input**=*name*\] \[**download_dir**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Restrict import to the current computational region extent

**-k**  
Keep downloaded and extracted files (do not delete download_dir)

**-p**  
Patch multiple imported continents into a single output map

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

**output**=*name* **\[required\]**  
Name for output vector map (a continent suffix is appended when several continents are imported)

**continent**=*string\[,*string*,...\]* **\[required\]**  
GSriver continent tile(s) to import

Options: *africa, asia_europe, north_america, oceania, russia, south_america*

**africa**: Africa

**asia_europe**: Asia and Europe (excluding Russia)

**north_america**: North America

**oceania**: Oceania

**russia**: Russia

**south_america**: South America

**input**=*name*  
Path to an already downloaded GSriver zip file (single continent only, skips download)

**download_dir**=*name*  
Directory to store downloaded and extracted files (default: a temporary directory, removed afterwards)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.in.gsriver* downloads and imports tiles of the **GSriver** global river vector dataset (Liu et al., 2025, *Scientific Data*, [doi:10.1038/s41597-025-06399-2](https://doi.org/10.1038/s41597-025-06399-2)). GSriver is an improved global river network built by fusing HydroRIVERS, OpenStreetMap waterways, and the Global River Topology (GRIT) dataset. It is distributed as continent-scale ESRI Shapefiles in WGS84 (EPSG:4326), hosted on figshare: <https://figshare.com/articles/dataset/GSriver/30119851>.

Data are downloaded per **continent** tile (option **continent**):

- `africa` — Africa (166,335 rivers)
- `asia_europe` — Asia and Europe, excluding Russia (209,528 rivers)
- `north_america` — North America (134,242 rivers)
- `oceania` — Oceania (45,738 rivers)
- `russia` — Russia, distributed separately due to shapefile size limits (95,122 rivers)
- `south_america` — South America (97,664 rivers)

Multiple continents can be given as a comma-separated list. Each continent is imported into its own map (named **output**\_*continent*) unless the **-p** flag is used to patch all requested continents into a single **output** map with *v.patch*.

Each imported river feature carries the following attributes (see the figshare dataset description for full details):

- **HydroID** — upstream HydroRIVERS reach ID, unique river identifier
- **Nextdown** — downstream receiving river code (0 = sea/lake/inland termination)
- **MAINRIVID** — watershed ID
- **Hydrocount** — number of original HydroRIVERS reaches merged
- **Rclass**, **RclassDISP** — river classification / display level
- **Rlenth** — river length (km)
- **Hydrolenth** — original HydroRIVERS reach length before fusion (km)
- **Rcatch** — drainage area of this reach, excluding tributaries (km²)
- **TCatch** — total drainage area including tributaries (km²)
- **OSMratio**, **GRITratio**, **Hydroratio** — percentage of vertices contributed by each source dataset
- **Rname**, **NameList** — river name(s)
- **OrignCNT** — country of river origin

If the data have already been downloaded, the **input** option can point to a local `GSriver-*-shp.zip` file to skip the download (requires exactly one **continent** value, to identify which tile it is). Downloaded zip files are verified against the published MD5 checksums.

By default, downloaded and extracted files are placed in a temporary directory removed at the end of the run; use **download_dir** to control the location, and the **-k** flag to keep the files (e.g. for reuse across several imports).

Use the **-r** flag to limit the import to the current computational region (passed through to *v.in.ogr* **-r**), which considerably speeds up import when only a subset of a continent is needed.

## <span id="notes">NOTES</span>

Continent zip files range from about 250 MB (Oceania) to 1.4 GB (Asia and Europe) — importing several continents, or an entire continent without **-r**, is data- and time-intensive. GSriver is licensed CC BY 4.0; cite the source publication when using the data.

## <span id="examples">EXAMPLES</span>

Import Africa only, into a project in a matching or compatible CRS:

<div class="code">

    v.in.gsriver output=rivers_africa continent=africa

</div>

Import North America but restrict to the current region, keeping the downloaded files for later reuse:

<div class="code">

    g.region n=50 s=25 w=-125 e=-65
    v.in.gsriver output=rivers_na continent=north_america -r -k \
        download_dir=$HOME/gsriver_cache

</div>

Import and merge Asia/Europe and Russia into a single map:

<div class="code">

    v.in.gsriver output=rivers_eurasia continent=asia_europe,russia -p

</div>

Import from a previously downloaded zip file, skipping the network download:

<div class="code">

    v.in.gsriver output=rivers_oceania continent=oceania \
        input=$HOME/Downloads/GSriver-OA-shp.zip

</div>

## <span id="references">REFERENCES</span>

Liu, Y., Wang, J., Liu, C. et al. An improved global river vector dataset based on multi-source river data fusion. *Scientific Data* (2025). [doi:10.1038/s41597-025-06399-2](https://doi.org/10.1038/s41597-025-06399-2)

## <span id="see-also">SEE ALSO</span>

*[v.in.ogr](v.in.ogr.html), [v.net](v.net.html), [v.patch](v.patch.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [v.in.gsriver source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/v.in.gsriver) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/v.in.gsriver))

Latest change: Thursday Aug 20 08:11:55 2026 in commit: 6d80ed6aa82e24f629073a64a855798284367c09

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
