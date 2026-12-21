<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***test.hypro.lib*** - Unit tests of the i.hypro library.

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [test](keywords.html#test)

## SYNOPSIS

<div id="name">

**test.hypro.lib**  

</div>

**test.hypro.lib --help**  

<div id="synopsis">

**test.hypro.lib** \[-**l**\] **unit**=*string*\[,*string*,...\] \[**prefix**=*string*\] \[**size**=*rows,cols,bands*\] \[**n**=*integer*\] \[**source**=*name*\] \[**target**=*name*\] \[**file**=*name*\] \[**device**=*string*\] \[**platform**=*string*\] \[**nprocs**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-l**  
List OpenCL platforms and devices and exit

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

**unit**=*string\[,*string*,...\]* **\[required\]**  
Units to test

Options: *backend, kernel, cube, meta, create, hyspex*

**backend**: Report the selected compute backend

**kernel**: Run a test kernel and compare with OpenMP

**cube**: Write and read back 3D raster hypercubes

**meta**: Read hyper.json metadata and derive it onto a new cube

**create**: Create the first metadata of target

**hyspex**: Print the parsed header of a .hyspex file (file=)

**prefix**=*string*  
Name prefix of the test cubes (unit=cube)

Default: *hypro_libtest*

**size**=*rows,cols,bands*  
Size of the test cubes (unit=cube)

Default: *37,45,21*

**n**=*integer*  
Number of elements (unit=kernel)

Default: *1000003*

**source**=*name*  
Cube with hyper.json metadata (unit=meta)

**target**=*name*  
Existing cube that receives metadata (unit=meta, unit=create)

**file**=*name*  
HySpex .hyspex file (unit=hyspex)

**device**=*string*  
Compute device

Options: *auto, opencl_gpu, opencl_cpu, openmp*

Default: *auto*

**auto**: OpenCL GPU if available, else OpenCL CPU, else OpenMP

**opencl_gpu**: OpenCL GPU only (fails if none)

**opencl_cpu**: OpenCL CPU only (fails if none)

**openmp**: OpenMP on the host CPU

**platform**=*string*  
OpenCL platform name filter

Only consider OpenCL platforms whose name contains this text (case-insensitive), e.g. rusticl or Portable

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*test.hypro.lib* runs unit tests of the library shared by the *i.hypro* modules. It is a developer tool, like *test.raster3d.lib* in GRASS core.

- **unit=backend** reports the compute backend chosen by **device**.
- **unit=kernel** runs a small OpenCL kernel (or its OpenMP twin) on **n** elements and compares the result with a host computation.
- **unit=cube** writes two hypercubes of **size** rows, columns and bands (one row by row, one band by band, both with null cells), reads them back by band ranges and by row blocks in BSQ and BIP layouts, and counts mismatches.
- **unit=meta** reads the *hyper.json* metadata of **source** through *i.hyper.metadata* and, if **target** is given, derives it onto that cube.
- **unit=create** creates the first metadata of **target**, a cube that has none, with one wavelength and FWHM per band, as an import module does. It runs *hyper_meta_create.py*, the proposed *i.hyper.metadata* operation *create*, installed in `etc/i.hypro/`.

Results are printed to standard output as `key=value` lines. The module exits with an error if a unit fails.

## <span id="notes">NOTES</span>

**device=auto** uses an OpenCL GPU if one builds the kernels, otherwise an OpenCL CPU device, otherwise OpenMP. **device=opencl_gpu** and **device=opencl_cpu** fail if no such device is usable. The **-l** flag lists the OpenCL platforms and devices.

## <span id="examples">EXAMPLES</span>

<div class="code">

    test.hypro.lib -l
    test.hypro.lib unit=backend,kernel device=openmp
    test.hypro.lib unit=cube prefix=libtest size=37,45,21

</div>

## <span id="see-also">SEE ALSO</span>

*[i.hyper.metadata](i.hyper.metadata.html), [test.raster3d.lib](test.raster3d.lib.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [test.hypro.lib source code](https://github.com/OSGeo/grass-addons/tree/i.hypro/i.hypro.lib/test) ([history](https://github.com/OSGeo/grass-addons/commits/i.hypro/i.hypro.lib/test))

Latest change: Monday Sep 28 18:35:06 2026 in commit: 864103ce8903d5b55115f4a978218613870285c9

------------------------------------------------------------------------

[Main index](index.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
