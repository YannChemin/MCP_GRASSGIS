<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hyper.lib_zenodo*** - Harvest curated spectral libraries published on Zenodo into the shared local spectral database used by i.hyper.\* modules

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [spectral library](keywords.html#spectral%20library), [Zenodo](keywords.html#Zenodo), [Mediterranean](keywords.html#Mediterranean)

## SYNOPSIS

<div id="name">

**i.hyper.lib_zenodo**  

</div>

**i.hyper.lib_zenodo --help**  

<div id="synopsis">

**i.hyper.lib_zenodo** \[-**lnf**\] \[**dataset**=*string*\[,*string*,...\]\] \[**record**=*string*\[,*string*,...\]\] \[**cache_dir**=*name*\] \[**output**=*string*\] \[**format**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-l**  
List the registry and exit without downloading anything

**-n**  
Report what would be harvested without writing to the store

**-f**  
Re-harvest a dataset already recorded in the manifest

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

**dataset**=*string\[,*string*,...\]*  
Registry key(s) of the dataset(s) to harvest (default: all). Use the -l flag to list them with their species, licence and citation

**record**=*string\[,*string*,...\]*  
Zenodo record id(s) to harvest instead of a registry key. Only records whose format one of the readers understands can be harvested

**cache_dir**=*name*  
Directory for the downloaded Zenodo files (default: \$HOME/grassdata/hyperspeclib/\_cache/zenodo). Files already present are reused

**output**=*string*  
Shared spectral library root directory (default: \$HOME/grassdata/hyperspeclib -- the same fixed location used by the other i.hyper.lib\_\* harvesters)

**format**=*string*  
Storage backend. parquet supports fast partitioned/parallel columnar access; sqlite is a zero-extra-dependency fallback

Options: *parquet, sqlite*

Default: *parquet*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#why-this-module-exists" class="toc">Why this module exists</a>
  - <a href="#the-registry" class="toc">The registry</a>
  - <a href="#where-the-species-goes,-and-why-it-is-said-explicitly" class="toc">Where the species goes, and why it is said explicitly</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.hyper.lib_zenodo* harvests curated spectral libraries published on **Zenodo** into the same shared, source-tagged, partitioned local spectral database used by *i.hyper.lib_ecosis*, *i.hyper.lib_gsti*, *i.hyper.lib_relab* and *i.hyper.lib_usgs*. The default store is `$HOME/grassdata/hyperspeclib`, written as Hive-partitioned Parquet under `source_database=zenodo`, with a `_manifest.json` so a second run is incremental.

### <span id="why-this-module-exists">Why this module exists</span>

The five libraries already harvested are global or North American. Between them they hold almost no Mediterranean vegetation. A search of the local store for the species of a Provence site returned **4** spectra of *Quercus ilex*, **20** of *Quercus pubescens* and **10** of *Laurus nobilis*, and nothing at all for *Pinus halepensis*, *Olea europaea*, *Cupressus*, *Pistacia*, *Arbutus unedo*, *Cistus* or *Rosmarinus*.

That matters more than a gap usually does. A spectral match always returns a nearest neighbour, so matching a Mediterranean canopy against a North American library does not return *no answer*: it returns a confident wrong one. The regional libraries that fill the gap are published as individual Zenodo records rather than as a single database, which is what this module is for.

### <span id="the-registry">The registry</span>

Zenodo has no common spectral schema, so each dataset is read by its own reader and declared in a registry carrying its record id, licence, site, instrument and the species it actually contains, verified against the dataset's own metadata rather than its abstract. Adding a library means adding a registry entry and a reader. Run with **-l** to print the registry.

| Key                       | Record   | Licence   | Level           | Material                                                                                                                                                                                                                                                                                                        |
|---------------------------|----------|-----------|-----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `mediterranean_woodlands` | 5176824  | CC-BY-4.0 | canopy and leaf | *Quercus suber*, *Cistus salviifolius*, *Ulex europaeus*, C3 grass mixture                                                                                                                                                                                                                                      |
| `montesinho`              | 10798148 | CC-BY-4.0 | leaf            | *Quercus rotundifolia*, *Quercus pyrenaica*, *Arbutus unedo*, *Cistus ladanifer*, *Erica arborea*, *Castanea sativa*, *Fraxinus angustifolia*, *Crataegus monogyna*, *Alnus glutinosa*, *Frangula alnus*, *Cytisus multiflorus*, *Genista falcata*, *Acacia dealbata*, *Dactylis glomerata*, *Trifolium repens* |
| `memi_mine`               | 22251025 | CC-BY-4.0 | ground surface  | not vegetation: weathered mine waste, named `surface soil, <mineral>-dominant` from the XRD assemblage, plus one chalk reference target                                                                                                                                                                         |

Two points about what these contain. **974 of the 1216 observations** in `mediterranean_woodlands` are *canopy* rather than leaf measurements, which is the reason to prefer it: a drone crown is a canopy, and a laboratory leaf spectrum is not comparable to one. And *Quercus rotundifolia* in `montesinho` is the Iberian holm oak of the *Quercus ilex* complex, the nearest reference this harvest can offer to a Provence holm oak.

The registry is no longer vegetation-only. `memi_mine` is the m4mining ground-truth campaign at the Memi legacy mine in Cyprus, a volcanogenic massive sulphide deposit in the Troodos Ophiolite: **30 ASD field spectra** of weathered surface soil, each joined to the **XRD mineral assemblage** of its sample and to the surveyed position of its ground control point. Three things about it are worth stating.

First, **only three files of that record are fetched** --- the ASD library, the XRD table and the coordinates --- totalling about 4.5 MB. The record also holds **34 GB of UAS hyperspectral imagery**, which is imagery rather than a spectral library and is deliberately left alone.

Second, the material name is `surface soil, quartz-dominant` rather than `Quartz`. These are mixed weathered soils whose dominant phase runs from 43 % to 73 %, and naming a mixture after a pure mineral is how a library comes to answer a query with a reference that does not describe the sample. The full assemblage is kept in `mineralogy_pct`, the dominant phase in `dominant_mineral`, and the category reaching the index is **soil**, not mineral. Where two samples were analysed at one ground control point --- CY1, analysed left and right --- no dominant mineral is attributed at all, and the row says so in `xrd_ambiguous`.

Third, **four spectra carry neither mineralogy nor a position** and are reported as a warning: the three replicates of `Memi_UAS_10`, whose ground control point is absent from the coordinate table, and the blue chalk reference target. They are harvested without a name rather than joined to a neighbouring point on a guess.

### <span id="where-the-species-goes,-and-why-it-is-said-explicitly">Where the species goes, and why it is said explicitly</span>

Each spectrum carries its species in `extra_metadata` under the key **`species`**. That is the key the `openspeclib` loader reads to give a spectrum its material name, and writing it anywhere else loses the species between the store and the index. This is not hypothetical: the LOPEX93 and ANGERS records already in the store hold their species under `Latin Name`, which the loader does not read, so all **1212** of those named spectra reach the index carrying their dataset title instead and cannot be found by species.

## <span id="notes">NOTES</span>

Downloads are cached in `_cache/zenodo` under the store root and reused on a later run. Each download is checked against the size Zenodo reports, because a truncated file is otherwise parsed into a silently incomplete library.

A dataset already recorded in the manifest is skipped; pass **-f** to re-harvest it. Use **-n** to see what would be fetched without writing.

As harvested, both datasets give a species to every spectrum: 538 of 538 for `montesinho` and 1216 of 1216 for `mediterranean_woodlands`. Six of the latter need recovering, because the 2012-03-10 session is missing from the dataset's metadata table although its spectra are in the data file. Their species comes from the target `ID` instead, which is sound because species and measurement level are constant across all 27 targets, and each such row says so in `species_source` and is reported as a warning rather than passed off silently.

One value in that dataset is not a taxon: `c3mixture`, a mixed C3 herbaceous sward, carried in the genus column. It is renamed to `C3 grass mixture` and marked `is_taxon: false` on its 251 rows, so a mixture is not matched against as though it named a plant.

`format=parquet` needs `pyarrow`; `format=sqlite` has no extra dependency.

**The Memi spectra carry out-of-range values, and they are kept.** Although the archive calls them filtered, 3.56 % of the values lie outside \[0, 1\], reaching -62 and +38. They are confined to three band ranges --- **1361-1390** and **1821-1939 nm**, the two atmospheric water-vapour absorptions where the reference denominator approaches zero, and **2460-2500 nm**, the noisy far end of the SWIR. The harvest keeps them verbatim and records the ranges on every row in `bad_band_ranges_nm`, with the per-spectrum count in `out_of_range_bands`, so a consumer can mask them. Clipping or interpolating a measurement during harvest would hide a known instrument artefact behind a plausible number, which is worse than carrying a flagged one.

These are **leaf and canopy reference** spectra of Iberian and Mediterranean flora, not of Provence itself. They narrow the gap; they do not close it. A match against them is still a match against another site's plants, and the only thing that settles a species on the ground is identification in the field.

## <span id="examples">EXAMPLES</span>

List the registry without downloading anything:

    i.hyper.lib_zenodo -l

    Harvest everything into the default shared store:

    i.hyper.lib_zenodo

    Harvest one dataset into a chosen store, as SQLite:

    i.hyper.lib_zenodo dataset=montesinho output=$HOME/grassdata/hyperspeclib \ format=sqlite

    Check what a record would cost before fetching it:

    i.hyper.lib_zenodo record=5176824 -n

    SEE ALSO
    [i.hyper.lib_ecosis](i.hyper.lib_ecosis.md), [i.hyper.lib_gsti](i.hyper.lib_gsti.md), [i.hyper.lib_relab](i.hyper.lib_relab.md), [i.hyper.lib_usgs](i.hyper.lib_usgs.md), [i.hyper.speclookup](i.hyper.speclookup.md), [i.hyper.spectroscopy](i.hyper.spectroscopy.md)
    REFERENCES

    Cerasoli, S., Campagnolo, M., Faria, J., Nogueira, C., Caldeira, M.C. (2021). Spectral library of vegetation from Mediterranean woodlands. Zenodo. https://doi.org/10.5281/zenodo.5176824 (CC-BY-4.0)
    Poças, I., et al. (2024). *Spectral Library of Plant Species from Montesinho Natural Park in Portugal.* Data 9(5), 65. https://doi.org/10.3390/data9050065; dataset https://doi.org/10.5281/zenodo.10798148 (CC-BY-4.0)
    Savinova, E., Koerting, F., Schlapfer, D., Koellner, N., Georgiadou Gavrilovic, I., Christoforou, I.C., Hildebrand, J.C. (2026). *Multiscale Remote Sensing and Ground Truth Dataset for Mine Waste Characterisation at Memi Mine, Republic of Cyprus (m4mining project).* Zenodo. https://doi.org/10.5281/zenodo.22251025 (CC-BY-4.0)

    AUTHORS
    Spectral Feature Extraction and Interpretation Engine
    SOURCE CODE

      Available at:
      i.hyper.lib_zenodo source code
      (history)


      Latest change: Wednesday Nov 04 14:39:08 2026 in commit: a7ce532d6cda83202b5f87cf138e10ceb20f302f



    Main index |
    Imagery index |
    Topics index |
    Keywords index |
    Graphical index |
    Full index


    © 2003-2026
    GRASS Development Team,
    GRASS 8.6.0dev Reference Manual




</div>
