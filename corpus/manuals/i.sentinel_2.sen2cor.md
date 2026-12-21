<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.sentinel_2.sen2cor*** - Runs atmospheric correction on a single Sentinel-2 L1C scene using sen2cor.

## KEYWORDS

[imagery](imagery.html), [satellite](topic_satellite.html), [Sentinel](keywords.html#Sentinel), [atmospheric correction](keywords.html#atmospheric%20correction), [radiometric conversion](keywords.html#radiometric%20conversion), [radiance](keywords.html#radiance), [reflectance](keywords.html#reflectance), [atmosphere](keywords.html#atmosphere)

## SYNOPSIS

<div id="name">

**i.sentinel_2.sen2cor**  

</div>

**i.sentinel_2.sen2cor --help**  

<div id="synopsis">

**i.sentinel_2.sen2cor** \[-**r**\] **input_file**=*name* **output_dir**=*string* **sen2cor_path**=*string* \[**aerosol_type**=*string*\] \[**season**=*string*\] \[**ozone_content**=*integer*\] \[**nprocs**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Remove input folder after successful completion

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

**input_file**=*name* **\[required\]**  
Path to Sentinel-2 L1C dataset in .SAFE format

Name of input file

**output_dir**=*string* **\[required\]**  
Output directory

**sen2cor_path**=*string* **\[required\]**  
Path to sen2cor home directory

E.g. /home/user/sen2cor

**aerosol_type**=*string*  
Aerosol model to use

Options: *rural, maritime, auto*

Default: *rural*

**season**=*string*  
Mid_latitude season

Options: *summer, winter, auto*

Default: *auto*

**ozone_content**=*integer*  
Ozone content in Dobson Unit (DU)

Use 0 to get best approximation from L1C metadata

Default: *0*

**nprocs**=*integer*  
Number of parallel processes used for band importing in sen2cor

Number of cores for multiprocessing, -2 is n_cores-1

Default: *-2*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.sentinel_2.sen2cor* runs atmospherical correction on a single Sentinel-2 Level-1C scene using [Sen2Cor](http://step.esa.int/main/snap-supported-plugins/sen2cor/). Therefore, Sen2Cor needs to be installed and configured to use from the command line (it is recommended to use the standalone command line tool).

The entire processing takes place outside of GRASS GIS. This addon is helpful when used as an intermediate step between downloading ([i.sentinel.download](i.sentinel.download.html)) and importing ([i.sentinel.import](i.sentinel.import.html)) of L1C (then L2A) data.

Most of the Sen2Cor parameters are not changed by this addon in order to make the results consistent with ESA's L2A standard products. Options from the configurable Sen2Cor parameters supported by this addon can be adapted by the user according to [Level 2A Input Output Data Definition](http://step.esa.int/thirdparties/sen2cor/2.8.0/docs/S2-PDGS-MPC-L2A-IODD-V2.8.pdf).

## <span id="example">EXAMPLE</span>

<div class="code">

    i.sentinel_2.sen2cor input_file=S2A_MSIL1C_20190606T102031_N0207_R065_T33UUA_20190606T123501.SAFE output_dir=tmp/sen2cor_output sen2cor_path=/home/user/sen2cor

</div>

## <span id="see-also">SEE ALSO</span>

*[i.sentinel.download](i.sentinel.download.html), [i.sentinel.import](i.sentinel.import.html)*

## <span id="requirements">REQUIREMENTS</span>

[Sen2Cor](http://step.esa.int/main/snap-supported-plugins/sen2cor/) needs to be installed and configured for use from the command line. For additional information, see:

- [Sen2Cor Release Note](https://step.esa.int/thirdparties/sen2cor/2.11.0/docs/OMPC.TPZG.SRN.003%20-%20i1r0%20-%20Sen2Cor%202.11.00%20Software%20Release%20Note.pdf)
- [Sen2Cor Configuration and User Manual](https://step.esa.int/thirdparties/sen2cor/2.11.0/docs/OMPC.TPZG.SUM.001%20-%20i1r0%20-%20Sen2Cor%202.11.00%20Configuration%20and%20User%20Manual.pdf)
- [Level 2A Input Output Data Definition](https://step.esa.int/thirdparties/sen2cor/2.11.0/docs/OMPC.TPZG.IOD.001%20-%20i1r0%20-%20Sen2Cor%202.11.00%20IODD.pdf)

## <span id="author">AUTHOR</span>

Guido Riembauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/), Germany

## SOURCE CODE

Available at: [i.sentinel_2.sen2cor source code](https://github.com/OSGeo/grass-addons/tree/mundialis/i.sentinel_2/i.sentinel_2.sen2cor) ([history](https://github.com/OSGeo/grass-addons/commits/mundialis/i.sentinel_2/i.sentinel_2.sen2cor))

Latest change: Tuesday Sep 15 15:26:32 2026 in commit: 041ac26bbc0d5c9d8a15a726da81c512f05545ae

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
