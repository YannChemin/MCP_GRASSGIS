# test.hypro.lib

> **Provenance**: i.hypro: nested folder (local repo (not necessarily online)) - `/home/yann/dev/i.hypro/i.hypro.lib/test`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Unit tests of the i.hypro library.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| unit |  |  |  |  | Units to test |
| prefix |  |  |  | hypro_libtest | Name prefix of the test cubes (unit=cube) |
| size |  |  |  | 37,45,21 | Size of the test cubes (unit=cube) |
| file |  |  |  | 1000003 | HySpex .hyspex file (unit=hyspex) |

## Source map

- `main.c`: `pattern@40`, `same@47`, `test_kernel@52`, `verify_cube@133`, `test_cube@181`, `test_meta@236`, `test_create@268`, `print_array@304`, `test_hyspex@322`, `main@362`

## Documentation found in the project

<!-- source: test.hypro.lib.html -->

## DESCRIPTION

*test.hypro.lib* runs unit tests of the library shared by the *i.hypro* modules. It is a developer tool, like *test.raster3d.lib* in GRASS core.

- **unit=backend** reports the compute backend chosen by **device**.
- **unit=kernel** runs a small OpenCL kernel (or its OpenMP twin) on **n** elements and compares the result with a host computation.
- **unit=cube** writes two hypercubes of **size** rows, columns and bands (one row by row, one band by band, both with null cells), reads them back by band ranges and by row blocks in BSQ and BIP layouts, and counts mismatches.
- **unit=meta** reads the *hyper.json* metadata of **source** through *i.hyper.metadata* and, if **target** is given, derives it onto that cube.
- **unit=create** creates the first metadata of **target**, a cube that has none, with one wavelength and FWHM per band, as an import module does. It runs *hyper_meta_create.py*, the proposed *i.hyper.metadata* operation *create*, installed in `etc/i.hypro/`.

Results are printed to standard output as `key=value` lines. The module exits with an error if a unit fails.

## NOTES

**device=auto** uses an OpenCL GPU if one builds the kernels, otherwise an OpenCL CPU device, otherwise OpenMP. **device=opencl_gpu** and **device=opencl_cpu** fail if no such device is usable. The **-l** flag lists the OpenCL platforms and devices.

## EXAMPLES

<div class="code">

    test.hypro.lib -l
    test.hypro.lib unit=backend,kernel device=openmp
    test.hypro.lib unit=cube prefix=libtest size=37,45,21

</div>

## SEE ALSO

*[i.hyper.metadata](i.hyper.metadata.html), [test.raster3d.lib](test.raster3d.lib.html)*

## AUTHORS

Yann Chemin

<!-- source: test.hypro.lib.md -->

## DESCRIPTION

*test.hypro.lib* runs unit tests of the library shared by the *i.hypro*
modules. It is a developer tool, like *test.raster3d.lib* in GRASS core.

- **unit=backend** reports the compute backend chosen by **device**.
- **unit=kernel** runs a small OpenCL kernel (or its OpenMP twin) on **n**
  elements and compares the result with a host computation.
- **unit=cube** writes two hypercubes of **size** rows, columns and bands
  (one row by row, one band by band, both with null cells), reads them
  back by band ranges and by row blocks in BSQ and BIP layouts, and
  counts mismatches.
- **unit=meta** reads the *hyper.json* metadata of **source** through
  *i.hyper.metadata* and, if **target** is given, derives it onto that
  cube.
- **unit=create** creates the first metadata of **target**, a cube that
  has none, with one wavelength and FWHM per band, as an import module
  does. It runs *hyper_meta_create.py*, the proposed *i.hyper.metadata*
  operation *create*, installed in `etc/i.hypro/`.

Results are printed to standard output as `key=value` lines. The module
exits with an error if a unit fails.

## NOTES

**device=auto** uses an OpenCL GPU if one builds the kernels, otherwise
an OpenCL CPU device, otherwise OpenMP. **device=opencl_gpu** and
**device=opencl_cpu** fail if no such device is usable. The **-l** flag
lists the OpenCL platforms and devices.

## EXAMPLES

```sh
test.hypro.lib -l
test.hypro.lib unit=backend,kernel device=openmp
test.hypro.lib unit=cube prefix=libtest size=37,45,21
```

## SEE ALSO

*[i.hyper.metadata](i.hyper.metadata.md),
[test.raster3d.lib](test.raster3d.lib.md)*

## AUTHORS

Yann Chemin

