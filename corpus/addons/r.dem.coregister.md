# r.dem.coregister

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/ncsu-geoforall-lab/r.dem/src/r.dem.coregister`
> **Language**: make, python. Entry point: `r.dem.coregister.py`.
> **Status**: local source; not necessarily published online.

Co-register post-event DSM to reference DEM using PGCPs

## Interface (from parser directives / C definitions)

Flags:

- `-v` Verbose: write per-PGCP residuals to bias_output CSV

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| dem |  | yes |  |  | Post-event DSM to co-register |
| reference |  | yes |  |  | Reference DEM (e.g., pre-event LiDAR DTM/DSM) |
| pgcp |  | yes |  |  | Pseudo ground control points (PGCPs) (e.g. roads, buildings, fire hydrants) vector for PGCP extraction |
| output |  | yes |  |  | Co-registered DSM output name |
| method | string | no |  | pgcp_vertical | Co-registration method |
| buffer | double | no |  | 2.0 | Buffer distance (m) around PGCP features for residual sampling |
| min_points | integer | no |  | 30 | Minimum number of PGCPs required to proceed |
| stable_mask |  | no |  |  | Stable-terrain mask (1=stable); required by method nk and nk_icp |
| bias_output |  | no |  |  | CSV file path for per-PGCP residual statistics |
| transform_output |  | no |  |  | Write the solved transform (PGCP, N&K, ICP components) to a file |
| apply_transform |  | no |  |  | Replay a saved transform onto dem (shared horizontal, per-surface vertical) instead of solving |

## Source map

- `r.dem.coregister.py`: `cleanup@116`, `read_keyval@135`, `write_combined_transform@148`, `pgcp_vertical_correction@164`, `apply_saved_transform@258`, `main@337`
- `tests/conftest.py`: `session@9`
- `tests/r_dem_coregister_test.py`: `_exists@10`, `test_pgcp_vertical_removes_bias@14`, `test_pgcp_vertical_writes_residual_csv@40`, `test_nk_requires_stable_mask@65`, `test_nk_runs@81`, `test_nk_icp_runs@101`, `test_icp_runs@121`, `test_icp_runs_without_stable_mask@141`, `test_transform_output_and_replay@161`, `test_icp_transform_output_and_replay@249`

## Documentation found in the project

<!-- source: r.dem.coregister.html -->

## DESCRIPTION

*r.dem.coregister* co-registers a post-event DSM to a reference DEM using pseudo ground control points (PGCPs) sampled from stable features, terrain assumed unchanged between surveys. Roads are the typical source, but any stable feature works: buildings, parking lots, or fire hydrants. It removes a robust vertical bias and can optionally chain horizontal (Nuth and Kaab) and ICP refinement.

### method=pgcp_vertical (default)

The **pgcp** vector is buffered by **buffer** metres and rasterized, the elevation residual `dem - reference` is sampled within that PGCP mask, and a robust median vertical bias is estimated. The bias is removed with `output = dem - median_bias`. Robust statistics (median bias, NMAD, RMSE) are reported, and with the **-v** flag per-PGCP residuals are written to **bias_output** as CSV.

If fewer than **min_points** PGCP samples are found the tool warns and proceeds.

### method=nk and method=nk_icp

These chain additional alignment after the PGCP vertical step, operating on the PGCP-corrected DSM: `nk` adds a horizontal and vertical Nuth and Kaab correction (*r.dem.nk*), and `nk_icp` further adds a point-to-plane ICP refinement (*r.dem.icp*). The full chain is PGCP vertical, then N&K, then ICP.

Both methods require a **stable_mask** raster (1=stable). The Nuth and Kaab method regresses the elevation difference against slope and aspect, so the mask must cover **broad, sloped, unchanged terrain**. The flat PGCP features used for the PGCP step are unsuitable here (they are filtered out by the N&K slope limits), so a separate stable mask must be supplied. The same mask is passed to *r.dem.icp* to restrict ICP to stable terrain.

### method=icp

This chains a point-to-plane ICP refinement (*r.dem.icp*) directly onto the PGCP-corrected DSM, skipping the Nuth and Kaab step. The chain is PGCP vertical, then ICP. Unlike `nk` and `nk_icp`, **stable_mask** is **optional** for this method: when supplied it is passed to *r.dem.icp* to restrict the alignment to unchanged terrain (recommended in change-detection contexts); when omitted, ICP aligns over all valid terrain.

### Solving once and replaying onto another surface

**transform_output** writes the composed PGCP, N&K, and ICP transform to a file. **apply_transform** replays a saved transform onto another DEM, skipping the solve. This is intended for surfaces from the same acquisition (for example a DSM and a DTM): solve the alignment on the cleaner bare-earth DTM, then replay it onto the DSM so both share the same horizontal alignment. On replay the **horizontal** components (N&K dx, dy and ICP dx, dy, yaw) are shared, while the **vertical** bias is re-estimated per surface with the PGCP step, since the DSM and DTM vertical offsets differ. Replay therefore still needs **pgcp** but not a **stable_mask**.

## NOTES

The PGCP approach assumes the supplied features are stable reference surfaces. When using roads, choose **buffer** to stay within the paved surface and avoid curbs, vegetation, and vehicles. The computational region should match the input DEM resolution.

## EXAMPLES

The commands below use the example scene built in the *[r.dem](r.dem.html)* toolset manual, which is derived from the North Carolina sample dataset. Build it there first.

Remove the vertical bias from road PGCPs alone, writing the per-PGCP residuals to CSV:

<div class="code">

    g.region raster=elev_lid792_1m

    r.dem.coregister dem=dsm_offset reference=elev_lid792_1m \
        pgcp=pgcp_roads output=dsm_pgcp method=pgcp_vertical \
        buffer=2.0 bias_output=pgcp_residuals.csv -v

</div>

Roads are flat, so the horizontal shift contributes almost nothing to the elevation residual there and the median bias recovers the applied 1.32 m:

<div class="code">

    N samples: 9725
    Median bias: 1.3150 m
    NMAD: 0.1014 m

</div>

Chain the Nuth and Kääb step to remove the horizontal offset as well. This needs a **stable_mask** of broad sloped terrain, separate from the flat PGCP features:

<div class="code">

    r.dem.coregister dem=dsm_offset reference=elev_lid792_1m \
        pgcp=pgcp_roads stable_mask=stable_terrain \
        output=dsm_coreg method=nk

</div>

<div align="center" style="margin: 10px">

[<img src="r_dem_coregister_residuals.png" data-border="0" width="600" alt="r.dem.coregister example" />](r_dem_coregister_residuals.png)  
*Figure: Stable-terrain residual before co-registration, after r.dem.nk, and after r.dem.icp.*

</div>

## SEE ALSO

*[r.dem](r.dem.html)*, *[r.dem.change](r.dem.change.html)*, *[r.dem.icp](r.dem.icp.html)*, *[r.dem.nk](r.dem.nk.html)*, *[v.buffer](v.buffer.html)*, *[v.to.rast](v.to.rast.html)*

## AUTHORS

Corey T. White, Center for Geospatial Analytics, NC State University

<!-- source: r.dem.coregister.md -->

## DESCRIPTION

*r.dem.coregister* co-registers a post-event DSM to a reference DEM using
pseudo ground control points (PGCPs) sampled from stable features, terrain
assumed unchanged between surveys. Roads are the typical source, but any stable
feature works: buildings, parking lots, or fire hydrants. It removes a robust
vertical bias and can optionally chain horizontal (Nuth and Kaab) and ICP
refinement.

### method=pgcp_vertical (default)

The **pgcp** vector is buffered by **buffer** metres and rasterized, the
elevation residual `dem - reference` is sampled within that PGCP mask, and a
robust median vertical bias is estimated. The bias is removed with
`output = dem - median_bias`. Robust statistics (median bias, NMAD, RMSE) are
reported, and with the **-v** flag per-PGCP residuals are written to
**bias_output** as CSV.

If fewer than **min_points** PGCP samples are found the tool warns and proceeds.

### method=nk and method=nk_icp

These chain additional alignment after the PGCP vertical step, operating on the
PGCP-corrected DSM: `nk` adds a horizontal and vertical Nuth and Kaab correction
(*r.dem.nk*), and `nk_icp` further adds a point-to-plane ICP refinement
(*r.dem.icp*). The full chain is PGCP vertical, then N&K, then ICP.

Both methods require a **stable_mask** raster (1=stable). The Nuth and Kaab
method regresses the elevation difference against slope and aspect, so the mask
must cover **broad, sloped, unchanged terrain**. The flat PGCP features used
for the PGCP step are unsuitable here (they are filtered out by the N&K slope
limits), so a separate stable mask must be supplied. The same mask is passed to
*r.dem.icp* to restrict ICP to stable terrain.

### method=icp

This chains a point-to-plane ICP refinement (*r.dem.icp*) directly onto the
PGCP-corrected DSM, skipping the Nuth and Kaab step. The chain is PGCP vertical,
then ICP. Unlike `nk` and `nk_icp`, **stable_mask** is **optional** for this
method: when supplied it is passed to *r.dem.icp* to restrict the alignment to
unchanged terrain (recommended in change-detection contexts); when omitted, ICP
aligns over all valid terrain.

### Solving once and replaying onto another surface

**transform_output** writes the composed PGCP, N&K, and ICP transform to a file.
**apply_transform** replays a saved transform onto another DEM, skipping the
solve. This is intended for surfaces from the same acquisition (for example a
DSM and a DTM): solve the alignment on the cleaner bare-earth DTM, then replay it
onto the DSM so both share the same horizontal alignment. On replay the
**horizontal** components (N&K dx, dy and ICP dx, dy, yaw) are shared, while the
**vertical** bias is re-estimated per surface with the PGCP step, since the DSM
and DTM vertical offsets differ. Replay therefore still needs **pgcp** but not
a **stable_mask**.

## NOTES

The PGCP approach assumes the supplied features are stable reference surfaces.
When using roads, choose **buffer** to stay within the paved surface and avoid
curbs, vegetation, and vehicles. The computational region should match the input
DEM resolution.

## EXAMPLES

The commands below use the example scene built in the
*[r.dem](r.dem.md)* toolset manual, which is derived from the North
Carolina sample dataset. Build it there first.

Remove the vertical bias from road PGCPs alone, writing the per-PGCP
residuals to CSV:

```sh
g.region raster=elev_lid792_1m

r.dem.coregister dem=dsm_offset reference=elev_lid792_1m \
    pgcp=pgcp_roads output=dsm_pgcp method=pgcp_vertical \
    buffer=2.0 bias_output=pgcp_residuals.csv -v
```

Roads are flat, so the horizontal shift contributes almost nothing to the
elevation residual there and the median bias recovers the applied 1.32 m:

```text
N samples: 9725
Median bias: 1.3150 m
NMAD: 0.1014 m
```

Chain the Nuth and Kääb step to remove the horizontal offset as well. This
needs a **stable_mask** of broad sloped terrain, separate from the flat
PGCP features:

```sh
r.dem.coregister dem=dsm_offset reference=elev_lid792_1m \
    pgcp=pgcp_roads stable_mask=stable_terrain \
    output=dsm_coreg method=nk
```

![r.dem.coregister example](r_dem_coregister_residuals.png)  
*Figure: Stable-terrain residual before co-registration, after r.dem.nk, and
after r.dem.icp.*

## SEE ALSO

*[r.dem](r.dem.md)*,
*[r.dem.change](r.dem.change.md)*,
*[r.dem.icp](r.dem.icp.md)*,
*[r.dem.nk](r.dem.nk.md)*,
*[v.buffer](v.buffer.md)*,
*[v.to.rast](v.to.rast.md)*

## AUTHORS

Corey T. White, Center for Geospatial Analytics, NC State University

