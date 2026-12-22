# i.sentinel_2.sen2cor

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/i.sentinel_2/i.sentinel_2.sen2cor`
> **Language**: make, python. Entry point: `i.sentinel_2.sen2cor.py`.
> **Status**: local source; not necessarily published online.

Runs atmospheric correction on a single Sentinel-2 L1C scene using sen2cor.

## Interface (from parser directives / C definitions)

Flags:

- `-r` Remove input folder after successful completion

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input_file |  | yes |  |  | Path to Sentinel-2 L1C dataset in .SAFE format |
| output_dir | string | yes |  |  | Output directory |
| sen2cor_path | string | yes |  |  | E.g. /home/user/sen2cor |
| aerosol_type | string | no |  | rural | Aerosol model to use |
| season | string | no |  | auto | Mid_latitude season |
| ozone_content | integer | no |  | 0 | Use 0 to get best approximation from L1C metadata |

## Source map

- `i.sentinel_2.sen2cor.py`: `cleanup@111`, `main@139`

## Documentation found in the project

<!-- source: i.sentinel_2.sen2cor.html -->

## DESCRIPTION

*i.sentinel_2.sen2cor* runs atmospherical correction on a single Sentinel-2 Level-1C scene using [Sen2Cor](http://step.esa.int/main/snap-supported-plugins/sen2cor/). Therefore, Sen2Cor needs to be installed and configured to use from the command line (it is recommended to use the standalone command line tool).

The entire processing takes place outside of GRASS GIS. This addon is helpful when used as an intermediate step between downloading ([i.sentinel.download](i.sentinel.download.html)) and importing ([i.sentinel.import](i.sentinel.import.html)) of L1C (then L2A) data.

Most of the Sen2Cor parameters are not changed by this addon in order to make the results consistent with ESA's L2A standard products. Options from the configurable Sen2Cor parameters supported by this addon can be adapted by the user according to [Level 2A Input Output Data Definition](http://step.esa.int/thirdparties/sen2cor/2.8.0/docs/S2-PDGS-MPC-L2A-IODD-V2.8.pdf).

## EXAMPLE

<div class="code">

    i.sentinel_2.sen2cor input_file=S2A_MSIL1C_20190606T102031_N0207_R065_T33UUA_20190606T123501.SAFE output_dir=tmp/sen2cor_output sen2cor_path=/home/user/sen2cor

</div>

## SEE ALSO

*[i.sentinel.download](i.sentinel.download.html), [i.sentinel.import](i.sentinel.import.html)*

## REQUIREMENTS

[Sen2Cor](http://step.esa.int/main/snap-supported-plugins/sen2cor/) needs to be installed and configured for use from the command line. For additional information, see:

- [Sen2Cor Release Note](https://step.esa.int/thirdparties/sen2cor/2.11.0/docs/OMPC.TPZG.SRN.003%20-%20i1r0%20-%20Sen2Cor%202.11.00%20Software%20Release%20Note.pdf)
- [Sen2Cor Configuration and User Manual](https://step.esa.int/thirdparties/sen2cor/2.11.0/docs/OMPC.TPZG.SUM.001%20-%20i1r0%20-%20Sen2Cor%202.11.00%20Configuration%20and%20User%20Manual.pdf)
- [Level 2A Input Output Data Definition](https://step.esa.int/thirdparties/sen2cor/2.11.0/docs/OMPC.TPZG.IOD.001%20-%20i1r0%20-%20Sen2Cor%202.11.00%20IODD.pdf)

## AUTHOR

Guido Riembauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/), Germany

<!-- source: i.sentinel_2.sen2cor.md -->

## DESCRIPTION

*i.sentinel_2.sen2cor* runs atmospherical correction on a single
Sentinel-2 Level-1C scene using
[Sen2Cor](http://step.esa.int/main/snap-supported-plugins/sen2cor/).
Therefore, Sen2Cor needs to be installed and configured to use from the
command line (it is recommended to use the standalone command line
tool).

The entire processing takes place outside of GRASS GIS. This addon is
helpful when used as an intermediate step between downloading
([i.sentinel.download](i.sentinel.download.md)) and importing
([i.sentinel.import](i.sentinel.import.md)) of L1C (then L2A) data.

Most of the Sen2Cor parameters are not changed by this addon in order to
make the results consistent with ESA's L2A standard products. Options
from the configurable Sen2Cor parameters supported by this addon can be
adapted by the user according to [Level 2A Input Output Data
Definition](http://step.esa.int/thirdparties/sen2cor/2.8.0/docs/S2-PDGS-MPC-L2A-IODD-V2.8.pdf).

## EXAMPLE

```sh
i.sentinel_2.sen2cor input_file=S2A_MSIL1C_20190606T102031_N0207_R065_T33UUA_20190606T123501.SAFE output_dir=tmp/sen2cor_output sen2cor_path=/home/user/sen2cor
```

## SEE ALSO

*[i.sentinel.download](i.sentinel.download.md),
[i.sentinel.import](i.sentinel.import.md)*

## REQUIREMENTS

[Sen2Cor](http://step.esa.int/main/snap-supported-plugins/sen2cor/)
needs to be installed and configured for use from the command line. For
additional information, see:

- [Sen2Cor Release
  Note](https://step.esa.int/thirdparties/sen2cor/2.11.0/docs/OMPC.TPZG.SRN.003---i1r0---Sen2Cor-2.11.00-Software-Release-Note.pdf)
- [Sen2Cor Configuration and User
  Manual](https://step.esa.int/thirdparties/sen2cor/2.11.0/docs/OMPC.TPZG.SUM.001---i1r0---Sen2Cor-2.11.00-Configuration-and-User-Manual.pdf)
- [Level 2A Input Output Data
  Definition](https://step.esa.int/thirdparties/sen2cor/2.11.0/docs/OMPC.TPZG.IOD.001---i1r0---Sen2Cor-2.11.00-IODD.pdf)

## AUTHOR

Guido Riembauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/),
Germany

