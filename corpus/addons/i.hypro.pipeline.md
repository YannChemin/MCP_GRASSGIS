# i.hypro.pipeline

> **Provenance**: i.hypro: nested folder (local repo (not necessarily online)) - `/home/yann/dev/i.hypro/i.hypro.pipeline`
> **Language**: make, python. Entry point: `i.hypro.pipeline.py`.
> **Status**: local source; not necessarily published online.

Runs the i.hypro chain of a HySpex flight, from the raw images to L2b.

## Interface (from parser directives / C definitions)

Flags:

- `-s` Skip the leading steps whose outputs exist (resume); every step after the first one run is run
- `-n` Print the commands without running them
- `-l` List the steps (key, enabled, done) and exit

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| config |  | no |  |  | Configuration (JSON, as saved by the i.hypro GUI); default: the Hourtin flight |
| steps | string | no | yes |  | Steps to run, by key or key prefix (e.g. radiance,merge,l2b); default: the enabled steps |
| exclude | string | no | yes |  | Steps not to run, by key or key prefix |

## Source map

- `i.hypro.pipeline.py`: `import_chain@68`, `selected@84`, `main@89`
- `tests/pipeline_test.py`: `pl@25`, `run@58`, `module_of@68`, `test_selected_steps_in_order@74`, `test_dry_run_and_list@89`, `test_failure_stops@101`, `test_resume@114`, `test_refuses_own_mapset@130`

## Documentation found in the project

<!-- source: i.hypro.pipeline.html -->

## DESCRIPTION

*i.hypro.pipeline* runs the i.hypro chain of one HySpex flight (a Mjolnir V-1240 and S-620 pair), from the raw `.hyspex` images to the L2b product, from a configuration file (**config**, as saved by the i.hypro GUI; without it, the Hourtin flight of the tests).

Every step is one i.hypro module run in the flight's sensor (XY) or map project through `grass <project>/<mapset> --exec`, in this order: project creation, DEM import, L0 import and navigation, boresight, sensor model, IGM, angles, VNIR/SWIR registration, GLT, radiance, pre-classification, atmospheric lookup table (built only if the file does not exist), smile table (from the settings files by default) and smile correction, merge (L1a), orthorectification (L1b), lookup table on the L1a bands, visibility, water vapour, reflectance (L2a), BRDF normalisation, and the orthorectified L2b of the reflectance and of its nadir-view version. The configuration and the steps are those of the GUI (`hypro_chain.py` in the i.hypro `etc` directory), so the two run the same commands.

**steps** runs only the steps whose key starts with one of the given words (e.g. `radiance,merge,l2b`); **exclude** leaves some out; **-l** lists the steps, whether they run, and whether their outputs exist. **-n** prints the commands without running them.

With **-s**, the leading steps whose outputs exist are skipped (resume after an interruption); once one step runs, every later step runs, since it depends on it. A cube counts as existing once its metadata is written (after the cube is closed). Without **-s**, every selected step runs (with `--overwrite` if the configuration says so).

The chain stops at the first failing step, with its command.

The steps start their own GRASS sessions in the flight's mapsets, so the calling session must not be one of them: run the module from another project, for example a temporary one, `grass --tmp-project XY --exec i.hypro.pipeline ...`.

## EXAMPLES

<div class="code">

    # The whole chain of a flight.
    grass --tmp-project XY --exec i.hypro.pipeline config=hourtin_d2f4_02.json

    # Resume after an interruption.
    grass --tmp-project XY --exec i.hypro.pipeline config=hourtin_d2f4_02.json -s

    # Only the atmospheric correction, and see the commands first.
    grass --tmp-project XY --exec i.hypro.pipeline config=hourtin_d2f4_02.json \
        steps=lutresample,visibility,watervapour,reflectance,brdf,l2b -n

</div>

## SEE ALSO

*[i.hypro](i.hypro.html), [i.hypro.L1a.merge](i.hypro.L1a.merge.html), [i.hypro.L2a.reflectance](i.hypro.L2a.reflectance.html), [i.hypro.L2b.ortho](i.hypro.L2b.ortho.html)*

## AUTHORS

Yann Chemin

<!-- source: i.hypro.pipeline.md -->

## DESCRIPTION

*i.hypro.pipeline* runs the i.hypro chain of one HySpex flight (a
Mjolnir V-1240 and S-620 pair), from the raw `.hyspex` images to the L2b
product, from a configuration file (**config**, as saved by the i.hypro
GUI; without it, the Hourtin flight of the tests).

Every step is one i.hypro module run in the flight's sensor (XY) or map
project through `grass <project>/<mapset> --exec`, in this order: project
creation, DEM import, L0 import and navigation, boresight, sensor model,
IGM, angles, VNIR/SWIR registration, GLT, radiance, pre-classification,
atmospheric lookup table (built only if the file does not exist), smile
table (from the settings files by default) and smile correction, merge
(L1a), orthorectification (L1b), lookup table on the L1a bands,
visibility, water vapour, reflectance (L2a), BRDF normalisation, and the
orthorectified L2b of the reflectance and of its nadir-view version.
The configuration and the steps are those of the GUI (`hypro_chain.py`
in the i.hypro `etc` directory), so the two run the same commands.

**steps** runs only the steps whose key starts with one of the given
words (e.g. `radiance,merge,l2b`); **exclude** leaves some out; **-l**
lists the steps, whether they run, and whether their outputs exist. **-n**
prints the commands without running them.

With **-s**, the leading steps whose outputs exist are skipped (resume
after an interruption); once one step runs, every later step runs, since
it depends on it. A cube counts as existing once its metadata is written
(after the cube is closed). Without **-s**, every selected step runs
(with `--overwrite` if the configuration says so).

The chain stops at the first failing step, with its command.

The steps start their own GRASS sessions in the flight's mapsets, so the
calling session must not be one of them: run the module from another
project, for example a temporary one, `grass --tmp-project XY --exec
i.hypro.pipeline ...`.

## EXAMPLES

```sh
# The whole chain of a flight.
grass --tmp-project XY --exec i.hypro.pipeline config=hourtin_d2f4_02.json

# Resume after an interruption.
grass --tmp-project XY --exec i.hypro.pipeline config=hourtin_d2f4_02.json -s

# Only the atmospheric correction, and see the commands first.
grass --tmp-project XY --exec i.hypro.pipeline config=hourtin_d2f4_02.json \
    steps=lutresample,visibility,watervapour,reflectance,brdf,l2b -n
```

## SEE ALSO

*[i.hypro](i.hypro.md),
[i.hypro.L1a.merge](i.hypro.L1a.merge.md),
[i.hypro.L2a.reflectance](i.hypro.L2a.reflectance.md),
[i.hypro.L2b.ortho](i.hypro.L2b.ortho.md)*

## AUTHORS

Yann Chemin

