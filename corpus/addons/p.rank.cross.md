# p.rank.cross

> **Provenance**: r_Landing_Planet: nested folder (local repo (not necessarily online)) - `/home/yann/dev/r_Landing_Planet/p.rank.cross`
> **Language**: make, python. Entry point: `p.rank.cross.py`.
> **Status**: local source; not necessarily published online.

Cross-region ranking of landing-site candidates from multiple p.rank reports.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| reports |  | yes |  |  | Each file is read; its `candidates` array is merged into the cross ranking. Region id defaults to the report filename stem and can be overridden via `region_ids`. |
| region_ids | string | no |  |  | Comma-separated region ids matching `reports` order (overrides filename stems) |
| weights | string | no |  | suit:0.6,area:0.25,borda:0.15 | Each component is normalised to [0,1] across all merged candidates before being weighted. Component weights are renormalised to sum=1. Defaults: suit:0.6, area:0.25, borda:0.15. |
| area_transform | string | no |  | log | log compresses orders-of-magnitude differences (typical when a region has both ~1 km² and ~1000 km² patches); linear preserves them. |
| n_top | integer | no |  | 20 | Maximum candidates retained in the cross-ranked output |
| output |  | no |  | cross_ranking_report.json | Output JSON report (unified cross-region ranking) |

## Source map

- `p.rank.cross.py`: `_parse_weights@81`, `_transform_area@105`, `_normalise@115`, `_borda_from_reports@126`, `_region_id_from_path@155`, `main@163`
- `testsuite/test_p_rank_cross.py`: `_write_report@22`

## Documentation found in the project

<!-- source: p.rank.cross.html -->

## DESCRIPTION

*p.rank.cross* ingests multiple *p.rank* JSON reports — one per region or per mission variant — and produces a single ranked table of the best candidates across all of them. It is the natural top-of-pipeline step when the same toolkit is run independently on N candidate regions (e.g. the NASA Artemis III shortlist of ~13 polar regions) and a unified ranking is needed for mission planning.

The composite score per candidate is a weighted combination of three normalised components:

<div class="code">

    composite = w_suit  · norm(suit_mean)
              + w_area  · norm(transform(area_km2))
              + w_borda · norm(borda_score)

</div>

where `borda_score` is an intra-region rank-based score (top candidate in a region with K candidates gets K points, …, last gets 1), optionally multiplied by the candidate's Monte-Carlo `rank1_probability` (from *p.rank*) so weight-uncertainty information from the per-region analyses survives the cross-rank step.

The area transform defaults to `log(1+area)` which compresses the typical orders-of-magnitude spread between small inter-crater patches and ellipse-sized safe regions; `linear` and `sqrt` are also supported.

## PARAMETERS

| Parameter      | Default                       | Description                                              |
|----------------|-------------------------------|----------------------------------------------------------|
| reports        | *required*                    | Comma-separated list of p.rank JSON report files         |
| region_ids     | *report stems*                | Override region labels (must match reports order)        |
| weights        | suit:0.6,area:0.25,borda:0.15 | Composite-score component weights; renormalised to sum=1 |
| area_transform | log                           | linear, sqrt or log (log1p)                              |
| n_top          | 20                            | Maximum candidates retained in the cross-ranked output   |
| output         | cross_ranking_report.json     | Output JSON path                                         |

## OUTPUT FORMAT

The output JSON has the schema tag `p.rank.cross/v1` and contains `weights`, `area_transform`, `n_regions`, `n_candidates`, `n_returned`, a `regions[]` array of per-region metadata, and a `candidates[]` array of top-`n_top` entries with cross-rank, region id, intra-region rank, composite score, the original p.rank fields, and the three normalised component scores under `components`.

## EXAMPLES

### Default cross-rank of three regions

<div class="code">

    p.rank.cross reports=region_a_report.json,region_b_report.json,region_c_report.json \
                 output=cross_ranking.json

</div>

### Up-weight area when small patches are not operationally viable

<div class="code">

    p.rank.cross reports=r1.json,r2.json,r3.json \
                 weights=suit:0.4,area:0.5,borda:0.1 \
                 area_transform=linear output=area_first.json

</div>

### NASA Artemis-style multi-region shortlist

<div class="code">

    # Run p.landing once per region with separate mapsets, then aggregate
    p.rank.cross \
      reports=$(ls ~/grassdata/Moon_SouthPole_5m/artemis_*_report.json | paste -sd,) \
      region_ids=connecting_ridge,de_gerlache,malapert_massif,nobile_rim,mons_mouton \
      n_top=30 output=artemis_shortlist.json

</div>

## SEE ALSO

*[p.rank](p.rank.html), [p.landing](p.landing.html), [p.mcdm.score](p.mcdm.score.html)*

## AUTHOR

Yann Chemin

<!-- source: p.rank.cross.md -->

# p.rank.cross — Cross-region ranking of landing-site candidates

## DESCRIPTION

**p.rank.cross** ingests multiple `p.rank` JSON reports — one per region or
per mission variant — and produces a single ranked table of the best
candidates across all of them. It is the natural top-of-pipeline step when
the same toolkit is run independently on N candidate regions (e.g. the
NASA Artemis III shortlist of ~13 polar regions) and a unified ranking is
needed for mission planning.

The composite score per candidate is a weighted combination of three
normalised components:

```
composite = w_suit  · norm(suit_mean)
          + w_area  · norm(transform(area_km2))
          + w_borda · norm(borda_score)
```

where `borda_score` is an intra-region rank-based score (top candidate in
a region with K candidates gets K points, …, last gets 1), optionally
multiplied by the candidate's Monte-Carlo `rank1_probability` (from
`p.rank`) so that weight-uncertainty information from the per-region
analyses survives the cross-rank step.

The area transform defaults to `log(1+area)` which compresses the
typical orders-of-magnitude spread between small inter-crater patches
and ellipse-sized safe regions; `linear` and `sqrt` are also supported.

## PARAMETERS

| Parameter | Default | Description |
|-----------|---------|-------------|
| `reports` | *required* | Comma-separated list of `p.rank` JSON report files |
| `region_ids` | *report stems* | Override region labels (must match reports order) |
| `weights` | `suit:0.6,area:0.25,borda:0.15` | Composite-score component weights; renormalised to sum=1 |
| `area_transform` | `log` | `linear`, `sqrt` or `log` (`log1p`) |
| `n_top` | `20` | Maximum candidates retained in the cross-ranked output |
| `output` | `cross_ranking_report.json` | Output JSON path |

## OUTPUT FORMAT

The output JSON has the schema tag `p.rank.cross/v1` and contains:

- `weights`, `area_transform`, `n_regions`, `n_candidates`, `n_returned`
- `regions[]`: per-region metadata (id, source report path, candidate count)
- `candidates[]`: top-`n_top` entries, each carrying `cross_rank`,
  `region`, `intra_region_rank`, `composite_score`, the original
  `suit_mean`, `suit_std`, `area_km2`, `rank1_probability`, and the
  three normalised component scores under `components`.

## EXAMPLES

### Default cross-rank of three regions

```bash
p.rank.cross reports=region_a_report.json,region_b_report.json,region_c_report.json \
             output=cross_ranking.json
```

### Up-weight area when small patches are not operationally viable

```bash
p.rank.cross reports=r1.json,r2.json,r3.json \
             weights=suit:0.4,area:0.5,borda:0.1 \
             area_transform=linear  output=area_first.json
```

### NASA Artemis-style multi-region shortlist

```bash
# Run p.landing once per region with separate mapsets, then aggregate
p.rank.cross \
  reports=$(ls ~/grassdata/Moon_SouthPole_5m/artemis_*_report.json | paste -sd,) \
  region_ids=connecting_ridge,de_gerlache,malapert_massif,nobile_rim,mons_mouton \
  n_top=30 output=artemis_shortlist.json
```

## SEE ALSO

*p.rank*, *p.landing*, *p.mcdm.score*

## AUTHOR

Yann Chemin

