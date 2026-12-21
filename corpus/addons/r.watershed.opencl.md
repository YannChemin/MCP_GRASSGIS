# r.watershed.opencl

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/r.watershed.opencl`
> **Language**: c, make, python. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Name of input elevation raster map

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| basin |  |  |  |  | Name for output unique basins map |
| device |  |  |  | auto | Compute backend to use |

## Source map

- `depression_fill.c`: `nudge_ulps@83`
- `flow_direction.c`: `mask_nulls@45`
- `main.c`: `write_history@30`, `main@159`
- `ocl_backend.c`: `create_context@54`, `ocl_backend_init@97`, `ocl_backend_free@143`
- `tests/conftest.py`: `_nc_dataset_available@20`, `nc_project_session@27`, `nc_mapset_session@49`
- `tests/r_watershed_opencl_test.py`: `_region_tools@31`, `test_direction_matches_reference@37`, `test_accumulation_outlet_matches_reference@67`, `test_basin_count_close_to_reference@102`, `test_stream_overlaps_independent_river_network@132`, `test_cpu_and_omp_backends_agree@166`

## Documentation found in the project

<!-- source: r.watershed.opencl.html -->

## DESCRIPTION

*r.watershed.opencl* is a GPU-accelerated (OpenCL) watershed analysis module, intended as a drop-in replacement for *r.watershed* on basin-scale DEMs where the upstream module's single-threaded A\*-based flow-accumulation algorithm becomes impractically slow.

This module is under development. It currently implements the CLI contract only; no computation is performed yet.

## NOTES

Unlike *r.watershed*, drainage direction, flow accumulation, and stream/basin extraction are computed via OpenCL kernels selectable through the **device** option (`auto`, `gpu`, `cpu`, `omp`). See the project's `README_for_LLM.md` and `PLAN.md` for the algorithm decomposition and staged implementation plan.

## SEE ALSO

*[r.watershed](r.watershed.html)*

## AUTHORS

Yann Chemin

<!-- source: r.watershed.opencl.md -->

# r.watershed.opencl

## DESCRIPTION

*r.watershed.opencl* is a GPU-accelerated (OpenCL) watershed analysis
module, intended as a drop-in replacement for *r.watershed* on basin-scale
DEMs where the upstream module's single-threaded A*-based flow-accumulation
algorithm becomes impractically slow.

This module is under development. It currently implements the CLI contract
only; no computation is performed yet.

## NOTES

Unlike *r.watershed*, drainage direction, flow accumulation, and stream/
basin extraction are computed via OpenCL kernels selectable through the
**device** option (`auto`, `gpu`, `cpu`, `omp`). See the project's
`README_for_LLM.md` and `PLAN.md` for the algorithm decomposition and
staged implementation plan.

## SEE ALSO

*[r.watershed](r.watershed.html)*

## AUTHORS

Yann Chemin

