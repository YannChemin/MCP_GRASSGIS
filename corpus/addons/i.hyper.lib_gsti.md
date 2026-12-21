# i.hyper.lib_gsti

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/i.hyper.lib_gsti`
> **Language**: make, python. Entry point: `i.hyper.lib_gsti.py`.
> **Status**: local source; not necessarily published online.

Harvest a local GSTI (Global Spectra-Trait Initiative) leaf spectroscopy/trait database download into the shared local spectral database used by i.hyper.* modules

## Interface (from parser directives / C definitions)

Flags:

- `-f` Force re-ingestion of datasets already present in the library (default: skip datasets whose source record count hasn't grown since last ingestion)
- `-k` Keep going on a per-record parse error instead of aborting the whole run

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input_dir | string | yes |  |  | Root directory of a local GSTI database download/clone (containing a Database/ subdirectory with Database_p1.csv, Database_p2.csv, Database_p3.csv, e.g. a clone of github.com/plantphys/gsti) |
| output | string | no |  |  | Shared spectral library root directory (default: $HOME/grassdata/hyperspeclib -- the same fixed location used by i.hyper.lib_ecosis, i.hyper.lib_usgs and i.hyper.lib_relab) |
| format | string | no |  | parquet | Storage backend. parquet (GeoParquet, since GSTI records carry lat/lon) supports fast partitioned/parallel columnar access; sqlite is a zero-extra-dependency fallback |
| datasets | string | no | yes |  | Restrict ingestion to specific Dataset_name values (e.g. Serbin_et_al_2015,Rogers_et_al_2017; default: all) |
| stream_batch_size | integer | no |  | 2000 | Number of records buffered in memory per incremental write batch (bounds peak memory regardless of dataset size) |

## Source map

- `i.hyper.lib_gsti.py`: `_sanitize_id@107`, `_clean@114`, `_to_float@121`, `_doi_url@131`, `load_database_rows@153`, `group_by_dataset@190`, `build_row@212`, `iter_row_batches@248`, `load_manifest@279`, `save_manifest@287`, `manifest_key@293`, `_require_pyarrow@323`, `_has_shapely@335`, `_geoparquet_metadata@343`, `_rows_to_arrow_table@357`, `write_parquet_dataset_streaming@399`, `write_sqlite_dataset_streaming@473`, `main@501`

## Documentation found in the project

<!-- source: i.hyper.lib_gsti.html -->

## DESCRIPTION

*i.hyper.lib_gsti* is the fourth *i.hyper.lib\_\** harvester (after *i.hyper.lib_ecosis*, *i.hyper.lib_usgs* and *i.hyper.lib_relab*): it parses a local clone/download of the Global Spectra-Trait Initiative (GSTI) database – a collaborative repository of paired leaf hyperspectral reflectance and gas-exchange/photosynthetic-capacity trait measurements (Lamour et al., 2026, *Earth System Science Data*, [doi:10.5194/essd-18-245-2026](https://doi.org/10.5194/essd-18-245-2026)) – and writes it into the **same shared, source-tagged database** at `$HOME/grassdata/hyperspeclib`, using the exact same row schema as the other three harvesters – one `pyarrow.dataset` scan spans EcoSIS field spectra, USGS lab reference spectra, RELAB lab reference spectra and GSTI paired leaf spectra/traits together.

GSTI has no live query API – it is developed on GitHub and published as a static archive. **input_dir** must point at the root of a local clone/ download of that repository (e.g. `~/DBDATA/GlobalSpectraTraitInitiative/gsti`), containing its `Database/` subdirectory as distributed.

### Downloading the data

1.  Clone the GSTI GitHub repository:

    <div class="sourceCode">

    ``` sourceCode
    git clone https://github.com/plantphys/gsti.git
    ```

    </div>

    or download the archived release from ESS-DIVE: [doi:10.15485/2530733](https://doi.org/10.15485/2530733) (Lamour et al., 2025).

2.  The curated, standardized database lives at `Database/Database_p1.csv`, `Database_p2.csv` and `Database_p3.csv` (split into three parts only to stay under GitHub’s file size limit; all three share the same 2197-column header). This directory is what **input_dir**, one level up, must resolve to (i.e. point **input_dir** at the clone root, not at `Database/` itself).

3.  The repository also ships `Datasets/` (raw, per-contributor-study data as originally submitted) and `PLSR/`/`R/` (model code) – this harvester only reads the curated `Database/` CSVs, not the raw per-study data.

### Row schema

Each `Database_p*.csv` row is one paired leaf observation: 46 metadata columns (site, species, phenology, plant type, photosynthetic pathway, soil, leaf traits – LMA, Narea, Nmass, Parea, Pmass, LWC – fitted photosynthetic parameters – Vcmax25, Jmax25, TPU25, Rday25 and their standard errors – fitting/instrument metadata, lat/lon/elevation/biome, authors, DOIs) followed by 2151 `Wave_<nm>` columns spanning 350-2500 nm reflectance.

- **record_id** = `SampleID`; **dataset_id**/**dataset_title** = (sanitized) `Dataset_name` – the per-study grouping GSTI already uses internally, analogous to *i.hyper.lib_usgs*’s per-chapter and *i.hyper.lib_relab*’s per-`GeneralType1` grouping. Two `Dataset_name` values (`Doughty_et_al_2021`, `Ojo_et_al_2024`) straddle two of the three CSV parts, so all three files are scanned and grouped together before any writing happens.
- **organization** = `Authors`; **source_url** = `Publication_DOI`; **source_api_url** = `Dataset_DOI` – both normalized to resolvable `https://doi.org/...` URLs regardless of whether the source field was a bare DOI, a `doi:...`-prefixed string, or already a full URL.
- **longitude**/**latitude** come directly from GSTI’s own `Latitude`/ `Longitude` columns – unlike USGS/RELAB lab reference spectra, GSTI observations are real field/greenhouse leaf measurements and are genuinely geolocated for the large majority of records, so GeoParquet point geometry is populated (when `shapely` is available) exactly as for *i.hyper.lib_ecosis*.
- **wavelengths**/**values**: `Wave_<nm>` columns with a missing (`NA`) reflectance value are dropped from the pair rather than kept as `NaN`, so `n_bands` reflects only the bands actually measured for that sample.
- Every other metadata column (`Species`, `Sun_Shade`, `Phenological_stage`, `Plant_type`, `Photosynthetic_pathway`, `Soil`, `LMA`, `Narea`, …, `Site_name`) is carried into **extra_metadata** as JSON, lower-cased, with empty/`NA` values dropped.

### Incremental re-runs and streaming

Same conventions as the other three harvesters: a shared `_manifest.json` at the database root (keyed `gsti:<dataset_id>`) tracks each dataset’s *source* record count (`expected_total`) to decide whether a re-run can skip it (**-f** to force), and records are batched (**stream_batch_size**, default 2000) and written incrementally via the same `ParquetWriter`/`executemany()` per-batch pattern.

## NOTES

Use **-k** to keep going past a record that raises a build error instead of aborting the whole run. A record with no `SampleID` or with zero non-missing reflectance bands is always skipped silently regardless of **-k**, since that is an expected, not exceptional, condition.

GSTI's own missing-value convention is inconsistent across columns: most numeric trait columns use `NA`, but `Dataset_DOI`/`Publication_DOI` (and some other text columns) use a bare `-` instead. Both are treated as missing throughout this harvester.

## EXAMPLES

### Ingest a single (small) dataset, GeoParquet backend

<div class="sourceCode">

``` sourceCode
i.hyper.lib_gsti input_dir=$HOME/DBDATA/GlobalSpectraTraitInitiative/gsti \
    output=/tmp/test_gsti_lib format=parquet datasets=Croft_2021
```

</div>

``` text
Scanning GSTI Database_p1/p2/p3.csv…
Found 24 observations across 1 dataset(s).
Wrote 24 record(s) for 'Croft_2021' →
/tmp/test_gsti_lib/source_database=gsti/dataset_Croft_2021.parquet
Done: 1 dataset(s) ingested (24 records), 0 already up to date, library at
/tmp/test_gsti_lib (format=parquet).
```

### Full library: all datasets into the shared database

<div class="sourceCode">

``` sourceCode
i.hyper.lib_gsti input_dir=$HOME/DBDATA/GlobalSpectraTraitInitiative/gsti
```

</div>

``` text
Scanning GSTI Database_p1/p2/p3.csv…
Found 7561 observations across 37 dataset(s).
Wrote 1285 record(s) for 'Coast_et_al_2019' → .../dataset_Coast_et_al_2019.parquet
Wrote 837 record(s) for 'Ojo_et_al_2024' → .../dataset_Ojo_et_al_2024.parquet
...
Done: 37 dataset(s) ingested (7561 records), 0 already up to date, library
at /home/yann/grassdata/hyperspeclib (format=parquet).
```

Re-running the same command afterward is fully idempotent (`0 dataset(s) ingested ... 37 already up to date`).

### Querying across all four harvested sources at once

With *i.hyper.lib_ecosis*, *i.hyper.lib_usgs* and *i.hyper.lib_relab* having already populated the same library root, all four sources live side by side under their own `source_database=` partition, queryable together in one scan:

<div class="sourceCode">

``` sourceCode
import pyarrow.dataset as ds

dataset = ds.dataset("/home/yann/grassdata/hyperspeclib", format="parquet", partitioning="hive")
table = dataset.to_table(columns=["source_database"])
print(table.to_pandas()["source_database"].value_counts())
```

</div>

## SEE ALSO

*[i.hyper.lib_ecosis](i.hyper.lib_ecosis.html), [i.hyper.lib_relab](i.hyper.lib_relab.html), [i.hyper.lib_usgs](i.hyper.lib_usgs.html), [i.hyper.spectroscopy](i.hyper.spectroscopy.html), [i.hyper.endmembers](i.hyper.endmembers.html)*

Global Spectra-Trait Initiative (GSTI): [github.com/plantphys/gsti](https://github.com/plantphys/gsti)

Lamour, J. et al. (2026). The Global Spectra-Trait Initiative: A database of paired leaf spectroscopy and functional traits associated with leaf photosynthetic capacity. *Earth System Science Data*, 18(1), 245-265. [doi:10.5194/essd-18-245-2026](https://doi.org/10.5194/essd-18-245-2026)

GeoParquet specification: <https://geoparquet.org>

## AUTHOR

Spectral Feature Extraction and Interpretation Engine

<!-- source: i.hyper.lib_gsti.md -->

# i.hyper.lib_gsti

## NAME

*i.hyper.lib_gsti* - Harvest a local GSTI (Global Spectra-Trait Initiative)
database download into the same shared local spectral database used by
*i.hyper.lib_ecosis*, *i.hyper.lib_usgs* and *i.hyper.lib_relab*, for use by
*i.hyper.\** modules.

## SYNOPSIS

**i.hyper.lib_gsti**
**input_dir**=*string* [**output**=*string*] [**format**=*string*]
[**datasets**=*string*[,*string*,...]] [**stream_batch_size**=*value*]
[**-f**] [**-k**]

## DESCRIPTION

*i.hyper.lib_gsti* is the fourth *i.hyper.lib_\** harvester (after
*i.hyper.lib_ecosis*, *i.hyper.lib_usgs* and *i.hyper.lib_relab*): it parses
a local clone/download of the Global Spectra-Trait Initiative (GSTI)
database -- a collaborative repository of paired leaf hyperspectral
reflectance and gas-exchange/photosynthetic-capacity trait measurements
(Lamour et al., 2026, *Earth System Science Data*,
[doi:10.5194/essd-18-245-2026](https://doi.org/10.5194/essd-18-245-2026))
-- and writes it into the **same shared, source-tagged database** at
`$HOME/grassdata/hyperspeclib`, using the exact same row schema as the
other three harvesters -- one `pyarrow.dataset` scan spans EcoSIS field
spectra, USGS lab reference spectra, RELAB lab reference spectra and GSTI
paired leaf spectra/traits together.

GSTI has no live query API -- it is developed on GitHub and published as a
static archive. **input_dir** must point at the root of a local clone/
download of that repository (e.g. `~/DBDATA/GlobalSpectraTraitInitiative/gsti`),
containing its `Database/` subdirectory as distributed.

### Downloading the data

1. Clone the GSTI GitHub repository:
   ```sh
   git clone https://github.com/plantphys/gsti.git
   ```
   or download the archived release from ESS-DIVE:
   [doi:10.15485/2530733](https://doi.org/10.15485/2530733) (Lamour et al.,
   2025).
2. The curated, standardized database lives at
   `Database/Database_p1.csv`, `Database_p2.csv` and `Database_p3.csv`
   (split into three parts only to stay under GitHub's file size limit; all
   three share the same 2197-column header). This directory is what
   **input_dir**, one level up, must resolve to (i.e. point **input_dir**
   at the clone root, not at `Database/` itself).
3. The repository also ships `Datasets/` (raw, per-contributor-study data
   as originally submitted) and `PLSR/`/`R/` (model code) -- this harvester
   only reads the curated `Database/` CSVs, not the raw per-study data.

### Row schema

Each `Database_p*.csv` row is one paired leaf observation: 46 metadata
columns (site, species, phenology, plant type, photosynthetic pathway,
soil, leaf traits -- LMA, Narea, Nmass, Parea, Pmass, LWC -- fitted
photosynthetic parameters -- Vcmax25, Jmax25, TPU25, Rday25 and their
standard errors -- fitting/instrument metadata, lat/lon/elevation/biome,
authors, DOIs) followed by 2151 `Wave_<nm>` columns spanning 350-2500 nm
reflectance.

- **record_id** = `SampleID`; **dataset_id**/**dataset_title** =
  (sanitized) `Dataset_name` -- the per-study grouping GSTI already uses
  internally, analogous to *i.hyper.lib_usgs*'s per-chapter and
  *i.hyper.lib_relab*'s per-`GeneralType1` grouping. Two `Dataset_name`
  values (`Doughty_et_al_2021`, `Ojo_et_al_2024`) straddle two of the three
  CSV parts, so all three files are scanned and grouped together before
  any writing happens.
- **organization** = `Authors`; **source_url** = `Publication_DOI`;
  **source_api_url** = `Dataset_DOI` -- both normalized to resolvable
  `https://doi.org/...` URLs regardless of whether the source field was a
  bare DOI, a `doi:...`-prefixed string, or already a full URL.
- **longitude**/**latitude** come directly from GSTI's own `Latitude`/
  `Longitude` columns -- unlike USGS/RELAB lab reference spectra, GSTI
  observations are real field/greenhouse leaf measurements and are
  genuinely geolocated for the large majority of records, so GeoParquet
  point geometry is populated (when `shapely` is available) exactly as for
  *i.hyper.lib_ecosis*.
- **wavelengths**/**values**: `Wave_<nm>` columns with a missing (`NA`)
  reflectance value are dropped from the pair rather than kept as `NaN`,
  so `n_bands` reflects only the bands actually measured for that sample.
- Every other metadata column (`Species`, `Sun_Shade`,
  `Phenological_stage`, `Plant_type`, `Photosynthetic_pathway`, `Soil`,
  `LMA`, `Narea`, ..., `Site_name`) is carried into **extra_metadata** as
  JSON, lower-cased, with empty/`NA` values dropped.

### Incremental re-runs and streaming

Same conventions as the other three harvesters: a shared `_manifest.json`
at the database root (keyed `gsti:<dataset_id>`) tracks each dataset's
*source* record count (`expected_total`) to decide whether a re-run can
skip it (**-f** to force), and records are batched
(**stream_batch_size**, default 2000) and written incrementally via the
same `ParquetWriter`/`executemany()` per-batch pattern.

## NOTES

Use **-k** to keep going past a record that raises a build error instead
of aborting the whole run. A record with no `SampleID` or with zero
non-missing reflectance bands is always skipped silently regardless of
**-k**, since that is an expected, not exceptional, condition.

GSTI's own missing-value convention is inconsistent across columns: most
numeric trait columns use `NA`, but `Dataset_DOI`/`Publication_DOI` (and
some other text columns) use a bare `-` instead. Both are treated as
missing throughout this harvester.

## EXAMPLES

### Ingest a single (small) dataset, GeoParquet backend

```sh
i.hyper.lib_gsti input_dir=$HOME/DBDATA/GlobalSpectraTraitInitiative/gsti \
    output=/tmp/test_gsti_lib format=parquet datasets=Croft_2021
```

```text
Scanning GSTI Database_p1/p2/p3.csv…
Found 24 observations across 1 dataset(s).
Wrote 24 record(s) for 'Croft_2021' →
/tmp/test_gsti_lib/source_database=gsti/dataset_Croft_2021.parquet
Done: 1 dataset(s) ingested (24 records), 0 already up to date, library at
/tmp/test_gsti_lib (format=parquet).
```

### Full library: all datasets into the shared database

```sh
i.hyper.lib_gsti input_dir=$HOME/DBDATA/GlobalSpectraTraitInitiative/gsti
```

```text
Scanning GSTI Database_p1/p2/p3.csv…
Found 7561 observations across 37 dataset(s).
Wrote 1285 record(s) for 'Coast_et_al_2019' → .../dataset_Coast_et_al_2019.parquet
Wrote 837 record(s) for 'Ojo_et_al_2024' → .../dataset_Ojo_et_al_2024.parquet
...
Done: 37 dataset(s) ingested (7561 records), 0 already up to date, library
at /home/yann/grassdata/hyperspeclib (format=parquet).
```

Re-running the same command afterward is fully idempotent (`0 dataset(s)
ingested ... 37 already up to date`).

### Querying across all four harvested sources at once

With *i.hyper.lib_ecosis*, *i.hyper.lib_usgs* and *i.hyper.lib_relab*
having already populated the same library root, all four sources live
side by side under their own `source_database=` partition, queryable
together in one scan:

```python
import pyarrow.dataset as ds

dataset = ds.dataset("/home/yann/grassdata/hyperspeclib", format="parquet", partitioning="hive")
table = dataset.to_table(columns=["source_database"])
print(table.to_pandas()["source_database"].value_counts())
```

## SEE ALSO

*[i.hyper.lib_ecosis](i.hyper.lib_ecosis.md),
[i.hyper.lib_relab](i.hyper.lib_relab.md),
[i.hyper.lib_usgs](i.hyper.lib_usgs.md),
[i.hyper.spectroscopy](i.hyper.spectroscopy.md),
[i.hyper.endmembers](i.hyper.endmembers.md)*

Global Spectra-Trait Initiative (GSTI):
[github.com/plantphys/gsti](https://github.com/plantphys/gsti)

Lamour, J. et al. (2026). The Global Spectra-Trait Initiative: A database
of paired leaf spectroscopy and functional traits associated with leaf
photosynthetic capacity. *Earth System Science Data*, 18(1), 245-265.
[doi:10.5194/essd-18-245-2026](https://doi.org/10.5194/essd-18-245-2026)

GeoParquet specification: [https://geoparquet.org](https://geoparquet.org)

## AUTHOR

Spectral Feature Extraction and Interpretation Engine

