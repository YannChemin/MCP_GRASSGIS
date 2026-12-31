# r.out.maxent_swd

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.out.maxent_swd`
> **Language**: make, python. Entry point: `r.out.maxent_swd.py`.
> **Status**: local source; not necessarily published online.

Exports map data as input to MaxEnt in SWD format

## Interface (from parser directives / C definitions)

Flags:

- `-z` Zoom computational region to species data (may speed up processing)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| alias_input | string | no |  |  | File containg map and alias name(s) for environmental parameter(s) |
| env_maps |  | no |  |  | Environmental parameter map(s) |
| alias_names | string | no |  |  | Alias names for environmental parameter map(s) |
| bgr_output |  | no |  |  | Output SWD file for the environmental data of the background landscape |
| alias_output |  | no |  |  | CSV-like output file with alias names in first column and map names in second column, separated by comma |
| bgr_mask |  | no |  |  | Map to be used as mask for the background landscape |
| species_masks |  | no |  |  | Raster map(s) of specie occurence |
| species_output |  | no |  |  | Output SWD file for the specie(s) related environmental data |
| species_names | string | no |  |  | Alias-name(s) for species to be used in MaxEnt SWD file instead of map names, separated by comma (default: map names). |
| null_value | integer | no |  | -9999 | Integer representing NO DATA cell value (default: -9999) |

## Source map

- `r.out.maxent_swd.py`: `cleanup@152`, `parse_bgr_input@163`, `parse_species_input@213`, `main@251`

## Documentation found in the project

<!-- source: r.out.maxent_swd.html -->

## DESCRIPTION

The script is intended to produce a set of SWD files as input to MaxEnt \>= 3.3.3e using **r.stats**.  
  
The SWD file format is a simple CSV-like file file format as described in Elith et al. 2011. Generally it looks like:  
*specie_name,X,Y,parameter_1,parameter_2,...  
your_specie,1.1,1.1,2,4.7,...  
* The first column always contains the name of the species, followed by two columns for the X- and Y-coordinates. Then each column represents one environmental parameter. In contrast to **r.stats** only integer values are accepted to represent NO DATA.  
  
A background SWD file is always produced while species output can be omitted.  
  
Multiple species can be processed, but each has to be in an individual raster map. Map names of the maps containing the environmental parameters can be replaced by short names, which should be used in MaxEnt \>= 3.3.3.e.  
  
Results from MaxEnt can either be imported using **r.in.xyz** or calculated from MaxEnt lambdas file using the **r.maxent.lambdas**.

## SEE ALSO

*[r.stats](https://grass.osgeo.org/grass-stable/manuals/r.stats.html), [r.what](https://grass.osgeo.org/grass-stable/manuals/r.what.html), [r.in.xyz](https://grass.osgeo.org/grass-stable/manuals/r.in.xyz.html),, [r.maxent.lambdas](https://grass.osgeo.org/grass-stable/manuals/addons/r.maxent.lambdas.html)*

- Steven J. Phillips, Miroslav Dudík, Robert E. Schapire. 2020: Maxent software for modeling species niches and distributions (Version 3.4.1). Available from url: <https://biodiversityinformatics.amnh.org/open_source/maxent> and <https://github.com/mrmaxent/Maxent>
- Steven J. Phillips, Miroslav Dudík, Robert E. Schapire. 2004: A maximum entropy approach to species distribution modeling. In Proceedings of the Twenty-First International Conference on Machine Learning, pages 655-662, 2004.
- Steven J. Phillips, Robert P. Anderson, Robert E. Schapire. 2006: Maximum entropy modeling of species geographic distributions. Ecological Modelling, 190:231-259, 2006.
- Jane Elith, Steven J. Phillips, Trevor Hastie, Miroslav Dudík, Yung En Chee, Colin J. Yates. 2011: A statistical explanation of MaxEnt for ecologists. Diversity and Distributions, 17:43-57, 2011.

## AUTHOR

Stefan Blumentrath, Norwegian Institute for Nature Research (NINA), <https://www.nina.no>

<!-- source: r.out.maxent_swd.md -->

## DESCRIPTION

The script is intended to produce a set of SWD files as input to MaxEnt
\>= 3.3.3e using **r.stats**.  
  
The SWD file format is a simple CSV-like file file format as described
in Elith et al. 2011. Generally it looks like:  
*specie\_name,X,Y,parameter\_1,parameter\_2,...*

```csv
your_species,1.1,1.1,2,4.7,...
```

The first column always contains the name of the species, followed by
two columns for the X- and Y-coordinates. Then each column represents
one environmental parameter. In contrast to **r.stats** only integer
values are accepted to represent NO DATA.  
  
A background SWD file is always produced while species output can be
omitted.  
  
Multiple species can be processed, but each has to be in an individual
raster map. Map names of the maps containing the environmental
parameters can be replaced by short names, which should be used in
MaxEnt \>= 3.3.3.e.  
  
Results from MaxEnt can either be imported using **r.in.xyz** or
calculated from MaxEnt lambdas file using the **r.maxent.lambdas**.

## SEE ALSO

*[r.stats](https://grass.osgeo.org/grass-stable/manuals/r.stats.html),
[r.what](https://grass.osgeo.org/grass-stable/manuals/r.what.html),
[r.in.xyz](https://grass.osgeo.org/grass-stable/manuals/r.in.xyz.html),,
[r.maxent.lambdas](https://grass.osgeo.org/grass-stable/manuals/addons/r.maxent.lambdas.html)*

- Steven J. Phillips, Miroslav Dudík, Robert E. Schapire. 2020: Maxent
    software for modeling species niches and distributions (Version
    3.4.1). Available from url:
    <https://biodiversityinformatics.amnh.org/open_source/maxent> and
    <https://github.com/mrmaxent/Maxent>
- Steven J. Phillips, Miroslav Dudík, Robert E. Schapire. 2004: A
    maximum entropy approach to species distribution modeling. In
    Proceedings of the Twenty-First International Conference on Machine
    Learning, pages 655-662, 2004.
- Steven J. Phillips, Robert P. Anderson, Robert E. Schapire. 2006:
    Maximum entropy modeling of species geographic distributions.
    Ecological Modelling, 190:231-259, 2006.
- Jane Elith, Steven J. Phillips, Trevor Hastie, Miroslav Dudík, Yung
    En Chee, Colin J. Yates. 2011: A statistical explanation of MaxEnt
    for ecologists. Diversity and Distributions, 17:43-57, 2011.

## AUTHOR

Stefan Blumentrath, Norwegian Institute for Nature Research (NINA),
<https://www.nina.no>

