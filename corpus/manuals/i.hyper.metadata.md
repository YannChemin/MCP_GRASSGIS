<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hyper.metadata*** - View and manage hyperspectral metadata for 3D raster maps.

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [metadata](keywords.html#metadata)

## SYNOPSIS

<div id="name">

**i.hyper.metadata**  

</div>

**i.hyper.metadata --help**  

<div id="synopsis">

**i.hyper.metadata** \[-**q**\] **map**=*name* \[**operation**=*string*\] \[**source_map**=*name*\] \[**overrides**=*string*\] \[**overrides_file**=*string*\] \[**command**=*string*\] \[**format**=*string*\] \[**wavelength_range**=*string*\] \[**resolve_names**=*string*\] \[**extended_select**=*string*\[,*string*,...\]\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-q**  
Quiet mode for operation=copy — do not add a history entry for the copy operation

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

**map**=*name* **\[required\]**  
Input 3D raster map

**operation**=*string*  
Operation to perform

Options: *summary, full, resolved, extended, bands, history, validate, copy, derive, merge-overrides, add-history*

Default: *summary*

**summary**: Print concise metadata summary

**full**: Print raw metadata for current map

**resolved**: Print metadata with inherited values materialized and form-value fields unwrapped

**extended**: Print selected parts of extended_metadata

**bands**: List source bands

**history**: Show full recursive ordered history

**validate**: Check metadata and lineage consistency

**copy**: Copy metadata from another hyperspectral cube and preserve this map's last local processing step

**derive**: Create derived metadata from one source map with a new dataset ID and one local history entry

**merge-overrides**: Apply top-level metadata overrides and merge extended_metadata into an existing map

**add-history**: Append a processing history entry to an existing map

**source_map**=*name*  
Source 3D raster map (required for operation=copy, operation=derive, and operation=add-history)

**overrides**=*string*  
JSON string of metadata overrides for operation=derive or operation=merge-overrides

**overrides_file**=*string*  
JSON metadata overrides file for operation=derive, or - to read standard input

**command**=*string*  
Command line string to store in processing history (for operation=derive or operation=add-history)

**format**=*string*  
Output format

Options: *json, text, csv, kv*

Default: *json*

**wavelength_range**=*string*  
Filter bands by wavelength range (e.g., 400-700)

**resolve_names**=*string*  
Resolve map names by dataset_id for display (full and history)

Options: *yes, no*

Default: *no*

**extended_select**=*string\[,*string*,...\]*  
Selector for operation=extended: all, branch, or dot path (e.g., acquisition,geometry.sun_zenith_deg)

Default: *all*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#api-(cli)" class="toc">API (CLI)</a>
  - <a href="#json-metadata-structure" class="toc">JSON metadata structure</a>
  - <a href="#extended-metadata-branches" class="toc">Extended Metadata Branches</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.hyper.metadata* reads and manages metadata for hyperspectral 3D raster maps created by the *i.hyper* toolchain. Metadata is loaded from `hyper.json`.

## <span id="notes">NOTES</span>

Supported operations:

- `summary`: concise metadata summary for current dataset
- `full`: raw metadata object for current dataset
- `resolved`: metadata with inherited values materialized and form-value fields unwrapped
- `extended`: selected `extended_metadata` only (all, branch, key path, or multiple selectors; resolved through lineage inheritance for derived datasets)
- `bands`: list source bands (optionally filtered by wavelength range)
- `history`: recursive aggregated lineage history, ordered by timestamp (uses `input_datasets_metadata` snapshots when referenced inputs are unavailable in current LOCATION)
- `validate`: metadata and lineage consistency checks
- `copy`: initialize or replace metadata from another hyperspectral cube; with existing target metadata, `--overwrite` is required and this map's last local processing step is preserved; the copy action itself is added to history
- `derive`: create output metadata from `source_map=`, with a new dataset ID, `derived=true`, one local source-to-output history entry from `command=`, and optional generic overrides; replacing metadata requires `--overwrite`
- `merge-overrides`: apply top-level metadata overrides (e.g. `radiometric_quantity`) and deep-merge `extended_metadata` from the `overrides=` JSON into an existing map, saving in-place
- `add-history`: append a `processing_history` entry to an existing map; uses `source_map=` as input and `command=` as the command string

Output format (`format`) is global except that `kv` is available only for `operation=resolved`:

- `json` (default)
- `text`
- `csv`
- `kv` for `operation=resolved`

For `full` and `history`, `resolve_names=yes` resolves `inputs/outputs` map names from current maps by `dataset_id` (display only; stored command is unchanged).

For `operation=extended`, option `extended_select=` supports:

- `all` (default): full `extended_metadata`
- one branch (e.g., `acquisition`)
- one key path (e.g., `geometry.sun_zenith_deg`)
- multiple selectors at once (comma-separated), e.g. `acquisition,geometry.sun_zenith_deg,processing`
- selectors with `extended_metadata.` prefix are also accepted (for example, `extended_metadata.geometry.sun_zenith_deg`)

Selectors are evaluated on resolved `extended_metadata` (current dataset overrides plus inherited values from lineage).

Dataset provenance is stored in top-level key `derived`:

- `derived=false`: original imported dataset
- `derived=true`: any dataset created from other dataset(s)

### <span id="api-(cli)">API (CLI)</span>

Main options:

- `map=`: input `raster_3d` map
- `operation=`: `summary|full|resolved|extended|bands|history|validate|copy|derive|merge-overrides|add-history`
- `source_map=`: source `raster_3d` map for `operation=copy`, `operation=derive`, and `operation=add-history`
- `format=`: `json|text|csv|kv`; `kv` is restricted to `operation=resolved`
- `resolve_names=`: `yes|no` (for `full` and `history`)
- `wavelength_range=`: for `operation=bands` (example: `400-700`)
- `extended_select=`: for `operation=extended` (all/branch/path/multiple)
- `overrides=`: JSON string of metadata overrides for `operation=derive` or `operation=merge-overrides`; may contain top-level keys like `radiometric_quantity` and an `extended_metadata` key
- `overrides_file=`: JSON overrides file for `operation=derive`, or `-` for standard input; mutually exclusive with `overrides=`
- `command=`: command line string to store in processing history for `operation=derive` or `operation=add-history`

API examples:

<div class="code">

    # Full metadata as JSON
    i.hyper.metadata map=my_cube operation=full format=json

    # Bands as CSV in 700-900 nm
    i.hyper.metadata map=my_cube operation=bands wavelength_range=700-900 format=csv

    # One extended branch
    i.hyper.metadata map=my_cube operation=extended extended_select=geometry

    # Multiple extended selectors
    i.hyper.metadata map=my_cube operation=extended \
      extended_select=acquisition,geometry.sun_zenith_deg,atmosphere.aod_550

    # Initialize metadata on a target cube from another hypercube
    i.hyper.metadata map=my_output_cube operation=copy source_map=my_source_cube

    # Replace existing target metadata and preserve the target's last local step
    i.hyper.metadata map=my_output_cube operation=copy source_map=my_source_cube --overwrite

    # Derive output metadata with generic overrides
    i.hyper.metadata map=my_output_cube operation=derive \
      source_map=my_input_cube command="my.module input=my_input_cube output=my_output_cube" \
      overrides_file=metadata-overrides.json

    # Append processing history entry
    i.hyper.metadata map=my_output_cube operation=add-history \
      source_map=my_input_cube command="i.hyper.atcorr input=my_input_cube output=my_output_cube sza=35.2"

</div>

### <span id="json-metadata-structure">JSON metadata structure</span>

Imported datasets store full dataset description at top level. Derived datasets store mandatory provenance keys and only local overrides.

<div class="code">

    {
      "schema_version": "1.0",
      "dataset_id": "5bc6cb5c55b44993afeb78f2da5c8ccf",
      "derived": true,
      "processing_history": [
        {
          "command": "i.hyper.preproc input=enmap output=enmap_sg steps=sav_gol window_length=7 polyorder=3",
          "timestamp": "2026-03-25T12:41:05.281173",
          "inputs": [{"id": "7da4f3e02b8f4ef2bc2a06fb0fe4bb8d", "map_name": "enmap@PERMANENT"}],
          "outputs": [{"id": "5bc6cb5c55b44993afeb78f2da5c8ccf", "map_name": "enmap_sg@PERMANENT"}]
        }
      ],
      "input_datasets_metadata": {
        "7da4f3e02b8f4ef2bc2a06fb0fe4bb8d": { "...": "full parent metadata snapshot" }
      }
    }

</div>

Derived dataset required top-level keys:

- `schema_version`
- `dataset_id`
- `derived`
- `processing_history`

Optional local override keys in derived datasets:

- `data_type`
- `sensor`
- `wavelength_units`
- `radiometric_quantity`
- `radiometric_units`
- `region`
- `bands`
- `extended_metadata`
- `dimensionality_reduction` (written only for outputs where dimensionality reduction is applied)

Inheritance rule:

- if an optional key is missing in a derived dataset, value is inherited through lineage
- for multiple direct inputs, value is inherited only when all direct inputs resolve to the same value
- `dimensionality_reduction` is not inherited; it is present only when DR is applied for the current output dataset

### <span id="extended-metadata-branches">Extended Metadata Branches</span>

- Common unified branches: `acquisition`, `geometry`, `radiometry`, `atmosphere`, `quality`, `processing`, `uncertainty`
- Product-specific branches: `enmap`, `prisma`, `tanager`
- Dimensionality reduction metadata is stored in top-level `dimensionality_reduction`, not in `extended_metadata.processing`.
- For derived datasets, top-level `input_datasets_metadata` stores full metadata snapshots for all input datasets recursively to origin, keyed by `dataset_id`. Embedded snapshots exclude nested `input_datasets_metadata`. `operation=history` uses these snapshots when referenced input metadata are unavailable in the current LOCATION.
- Unified branches store cross-product keys. Product-specific branches store source product keys used to derive unified values (provenance). The same value may appear in both locations by design.
- Only unified geometry keys under `extended_metadata.geometry` are used.

For key mapping and provenance rules, see `extended_metadata_unification.md`.

## <span id="examples">EXAMPLES</span>

View metadata summary:

<div class="code">

    i.hyper.metadata map=my_hyper_cube operation=summary format=text

</div>

Show bands in visible range:

<div class="code">

    i.hyper.metadata map=my_hyper_cube operation=bands wavelength_range=400-700

</div>

Show full recursive history with current map names:

<div class="code">

    i.hyper.metadata map=my_hyper_cube operation=history resolve_names=yes

</div>

Show all extended metadata:

<div class="code">

    i.hyper.metadata map=my_hyper_cube operation=extended extended_select=all

</div>

Show one specific extended metadata key:

<div class="code">

    i.hyper.metadata map=my_hyper_cube operation=extended \
      extended_select=geometry.sun_zenith_deg

</div>

Show selected branches and key paths at the same time:

<div class="code">

    i.hyper.metadata map=my_hyper_cube operation=extended \
      extended_select=acquisition,geometry.sun_zenith_deg,processing

</div>

Copy metadata from another hypercube while preserving the current cube's last local processing step:

<div class="code">

    i.hyper.metadata map=my_output_cube operation=copy source_map=my_source_cube

</div>

Show ATCORR-ready metadata subset (geometry + atmosphere + timing):

<div class="code">

    i.hyper.metadata map=my_hyper_cube operation=extended \
      extended_select=acquisition.start_time_utc,acquisition.day_of_year,geometry.sun_zenith_deg,geometry.sun_azimuth_deg,geometry.view_zenith_deg,geometry.view_azimuth_deg,geometry.relative_azimuth_deg,atmosphere.aod_550,atmosphere.h2o_g_cm2,atmosphere.ozone_du \
      format=json

</div>

## <span id="see-also">SEE ALSO</span>

*[i.hyper](i.hyper.html), [i.hyper.import](i.hyper.import.html), [i.hyper.preproc](i.hyper.preproc.html), [i.hyper.explore](i.hyper.explore.html)*

## <span id="author">AUTHOR</span>

Alen Mangafić and Tomaž Žagar, Geodetic Institute of Slovenia  
Anna Petrášová, NCSU GeoForAll Lab

## SOURCE CODE

Available at: [i.hyper.metadata source code](https://github.com/OSGeo/grass-addons/tree/imagery/i.hyper/i.hyper.metadata) ([history](https://github.com/OSGeo/grass-addons/commits/imagery/i.hyper/i.hyper.metadata))

Latest change: Wednesday Sep 16 14:49:52 2026 in commit: 9b0a4cb558447a91cfe9f598fe6f0f1a20013b93

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
