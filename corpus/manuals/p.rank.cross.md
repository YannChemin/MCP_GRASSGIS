<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.rank.cross*** - Cross-region ranking of landing-site candidates from multiple p.rank reports.

## KEYWORDS

[Planetary](Planetary.html), [Decision Support](topic_Decision_Support.html), [ranking](keywords.html#ranking), [landing](keywords.html#landing)

## SYNOPSIS

<div id="name">

**p.rank.cross**  

</div>

**p.rank.cross --help**  

<div id="synopsis">

**p.rank.cross** **reports**=*name* \[**region_ids**=*string*\] \[**weights**=*string*\] \[**area_transform**=*string*\] \[**n_top**=*integer*\] \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**reports**=*name* **\[required\]**  
Comma-separated p.rank JSON report files (one per region)

Each file is read; its \`candidates\` array is merged into the cross ranking. Region id defaults to the report filename stem and can be overridden via \`region_ids\`.

**region_ids**=*string*  
Comma-separated region ids matching \`reports\` order (overrides filename stems)

**weights**=*string*  
Composite-score weights as suit:\<w\>,area:\<w\>,borda:\<w\>

Each component is normalised to \[0,1\] across all merged candidates before being weighted. Component weights are renormalised to sum=1. Defaults: suit:0.6, area:0.25, borda:0.15.

Default: *suit:0.6,area:0.25,borda:0.15*

**area_transform**=*string*  
Pre-normalisation transform for area_km2

log compresses orders-of-magnitude differences (typical when a region has both ~1 km² and ~1000 km² patches); linear preserves them.

Options: *linear, log, sqrt*

Default: *log*

**n_top**=*integer*  
Maximum candidates retained in the cross-ranked output

Default: *20*

**output**=*name*  
Output JSON report (unified cross-region ranking)

Name for output file

Default: *cross_ranking_report.json*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#parameters" class="toc">PARAMETERS</a>
- <a href="#output-format" class="toc">OUTPUT FORMAT</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#default-cross-rank-of-three-regions" class="toc">Default cross-rank of three regions</a>
  - <a href="#up-weight-area-when-small-patches-are-not-operationally-viable" class="toc">Up-weight area when small patches are not operationally viable</a>
  - <a href="#nasa-artemis-style-multi-region-shortlist" class="toc">NASA Artemis-style multi-region shortlist</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

**p.rank.cross** ingests multiple `p.rank` JSON reports — one per region or per mission variant — and produces a single ranked table of the best candidates across all of them. It is the natural top-of-pipeline step when the same toolkit is run independently on N candidate regions (e.g. the NASA Artemis III shortlist of ~13 polar regions) and a unified ranking is needed for mission planning.

The composite score per candidate is a weighted combination of three normalised components:

<div class="code">

    composite = w_suit  · norm(suit_mean)
              + w_area  · norm(transform(area_km2))
              + w_borda · norm(borda_score)

</div>

where `borda_score` is an intra-region rank-based score (top candidate in a region with K candidates gets K points, …, last gets 1), optionally multiplied by the candidate's Monte-Carlo `rank1_probability` (from `p.rank`) so that weight-uncertainty information from the per-region analyses survives the cross-rank step.

The area transform defaults to `log(1+area)` which compresses the typical orders-of-magnitude spread between small inter-crater patches and ellipse-sized safe regions; `linear` and `sqrt` are also supported.

## <span id="parameters">PARAMETERS</span>

| Parameter        | Default                         | Description                                              |
|------------------|---------------------------------|----------------------------------------------------------|
| `reports`        | *required*                      | Comma-separated list of `p.rank` JSON report files       |
| `region_ids`     | *report stems*                  | Override region labels (must match reports order)        |
| `weights`        | `suit:0.6,area:0.25,borda:0.15` | Composite-score component weights; renormalised to sum=1 |
| `area_transform` | `log`                           | `linear`, `sqrt` or `log` (`log1p`)                      |
| `n_top`          | `20`                            | Maximum candidates retained in the cross-ranked output   |
| `output`         | `cross_ranking_report.json`     | Output JSON path                                         |

## <span id="output-format">OUTPUT FORMAT</span>

The output JSON has the schema tag `p.rank.cross/v1` and contains:

- `weights`, `area_transform`, `n_regions`, `n_candidates`, `n_returned`
- `regions[]`: per-region metadata (id, source report path, candidate count)
- `candidates[]`: top-`n_top` entries, each carrying `cross_rank`, `region`, `intra_region_rank`, `composite_score`, the original `suit_mean`, `suit_std`, `area_km2`, `rank1_probability`, and the three normalised component scores under `components`.

## <span id="examples">EXAMPLES</span>

### <span id="default-cross-rank-of-three-regions">Default cross-rank of three regions</span>

<div class="code">

    p.rank.cross reports=region_a_report.json,region_b_report.json,region_c_report.json \
                 output=cross_ranking.json

</div>

### <span id="up-weight-area-when-small-patches-are-not-operationally-viable">Up-weight area when small patches are not operationally viable</span>

<div class="code">

    p.rank.cross reports=r1.json,r2.json,r3.json \
                 weights=suit:0.4,area:0.5,borda:0.1 \
                 area_transform=linear  output=area_first.json

</div>

### <span id="nasa-artemis-style-multi-region-shortlist">NASA Artemis-style multi-region shortlist</span>

<div class="code">

    # Run p.landing once per region with separate mapsets, then aggregate
    p.rank.cross \
      reports=$(ls ~/grassdata/Moon_SouthPole_5m/artemis_*_report.json | paste -sd,) \
      region_ids=connecting_ridge,de_gerlache,malapert_massif,nobile_rim,mons_mouton \
      n_top=30 output=artemis_shortlist.json

</div>

## <span id="notes">NOTES</span>

All input JSON files must have been produced by the same version of *p.rank* because the schema is validated for required keys. Per-region normalisation is applied before cross-region aggregation, so absolute suitability values need not be comparable across regions. The output JSON can be passed directly to *g.gui.landing* for visualisation.

## <span id="see-also">SEE ALSO</span>

*[p.rank](p.rank.html), [p.landing](p.landing.html), [p.mcdm.score](p.mcdm.score.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.rank.cross source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.rank.cross) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.rank.cross))

Latest change: Sunday Jun 07 22:59:23 2026 in commit: 5742cda5d262f960bfa5dd6244853cd0d8ad2239

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
