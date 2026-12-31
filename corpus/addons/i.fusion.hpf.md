# i.fusion.hpf

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/imagery/i.fusion.hpf`
> **Language**: make, python. Entry point: `i.fusion.hpf.py`.
> **Status**: local source; not necessarily published online.

Fusing high resolution panchromatic and low resolution multi-spectral data based on the High-Pass Filter Addition technique (Gangkofner, 2008).

## Interface (from parser directives / C definitions)

Flags:

- `-l` Default: Quantile scaling
- `-2` 2-Pass Processing (recommended) for large resolution ratio (>=5.5)
- `-c` Match color table of Pan-Sharpened output to Multi-Spectral input
- `-a` Default: set resolution from pan band

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| pan |  | yes |  |  | High resolution Panchromatic image |
| msx |  | yes | yes |  | Low resolution Multi-Spectral image(s) |
| suffix | string | yes |  | hpf | Names of Pan-Sharpened image(s) will end with this suffix |
| ratio | double | no |  |  | Custom ratio overriding standard calculation |
| center | string | no | no | low | Center cell value of the High-Pass-Filter |
| center2 | string | no | no | low | Center cell value for the second High-Pass-Filter (use -2 flag) |
| modulation | string | no | no | mid | Modulation level weighting the HPF image determining crispness |
| modulation2 | string | no | no | mid | Modulation level weighting the second HPF image determining crispness (use -2 flag) |
| trim | double | no |  |  | Trim output border pixels by a factor of the pixel size of the low resolution image. A factor of 1.0 may suffice. |

## Source map

- `high_pass_filter.py`: `get_kernel_size@18`, `get_center_cell@28`, `get_modulator_factor@39`, `get_modulator_factor2@66`, `get_row@88`, `get_mid_row@94`, `get_kernel@103`, `matrix_to_string@128`, `get_high_pass_filter@134`
- `i.fusion.hpf.py`: `run@202`, `cleanup@208`, `avg@215`, `stddev@222`, `hpf_weight@229`, `hpf_ascii@246`, `main@262`
- `test_high_pass_filter.py`: `test_get_row@15`, `test_get_mid_row@22`, `test_get_kernel@31`

## Documentation found in the project

<!-- source: i.fusion.hpf.html -->

## DESCRIPTION

*i.fusion.hpf* is an implementation of the High Pass Filter Additive (HPFA) Fusion Technique. It combines high-resolution panchromatic data with lower resolution multispectral data, resulting in an output with both excellent detail and a realistic representation of original multispectral scene colors. The process involves a convolution using a High Pass Filter (HPF) on the high resolution data, then combining this with the lower resolution multispectral data. Optionally, a linear histogram matching technique is performed in a way that matches the resulting Pan-Sharpened image to the statistical mean and standard deviation of the original multi-spectral image.

### Background

1.  Computing ratio of low (Multi-Spectral) to high (Panchromatic) resolutions
2.  High Pass Filtering the Panchromatic Image
3.  Resampling MSX image to the higher resolution
4.  Adding weighted High-Pass-Filetred image to the upsampled MSX image
5.  Optionally, matching histogram of Pansharpened image to the one of the original MSX image

<!-- -->

    Figure:
     ____________________________________________________________________________
    +                                                                            +
    | Pan Img ->  High Pass Filter  ->  HP Img                                   |
    |                                      |                                     |
    |                                      v                                     |
    | MSx Img ->  Weighting Factors ->  Weighted HP Img                          |
    |       |                              |                                     |
    |       |                              v                                     |
    |       +------------------------>  Addition to MSx Img  =>  Fused MSx Image |
    +____________________________________________________________________________+

Source: Gangkofner, 2008

## NOTES

- Grasping and testing the various parameters that define the High-Pass filter's kernel size and center value is a matter of short time.
- Works with any number and type of raster imagery (8-bit, 16-bit)
- The "black border" effect, possibly caused due to a non-perfect match of the high vs. the low resolution of the input images, can be trimmed out by using the `trim` option --a floating point "trimming factor" with which to multiply the pixel size of the low resolution image-- and shrink the extent of the output image.

## EXAMPLE

The module is fairly easy to use. Arbitrary examples:

### Pansharpening of one band

<div class="code">

    i.fusion.hpf pan=Panchromatic msx=Red

</div>

### Pansharpening of multiple bands

<div class="code">

    i.fusion.hpf pan=Panchromatic msx=Red,Green,Blue,NIR

</div>

### North Carolina: pansharpening of multiple bands

Example using the North Carolina sample dataset, `landsat` mapset:

<div class="code">

    # pansharpening of R, G, B, NIR
    g.region raster=lsat7_2002_80 -p
    i.fusion.hpf pan=lsat7_2000_80 msx=lsat7_2000_10,lsat7_2000_20,lsat7_2000_30,lsat7_2000_40 suffix=_hpf

    # visual comparison
    d.mon wx0
    d.rgb b=lsat7_2000_10 g=lsat7_2000_20 r=lsat7_2000_30

    # color balance pansharpened scene
    i.colors.enhance b=lsat7_2000_10_hpf g=lsat7_2000_20_hpf r=lsat7_2000_30_hpf
    d.rgb b=lsat7_2000_10_hpf g=lsat7_2000_20_hpf r=lsat7_2000_30_hpf

</div>

<div align="center" style="margin: 10px">

[<img src="i_fusion_hpf_lsat7_orig_rgb.png" data-border="0" width="600" height="379" alt="i.fusion.hpf example 1" />](i_fusion_hpf_lsat7_orig_rgb.png)  
*Figure: Original Landsat 7 RGB color composite at 28.5m resolution (North Carolina, Raleigh subset)*

</div>

<div align="center" style="margin: 10px">

[<img src="i_fusion_hpf_lsat7_hpf_rgb.png" data-border="0" width="600" height="379" alt="i.fusion.hpf example 2" />](i_fusion_hpf_lsat7_hpf_rgb.png)  
*Figure: Pansharpened Landsat 7 RGB color composite at 14.25m resolution(North Carolina, Raleigh subset)*

</div>

### Further examples

Various illustrated examples detailed in the document [i.fusion.hpf, implementation of the High Pass Filter Additive (HPFA) Image Fusion Technique](https://gitlab.com/NikosAlexandris/i.fusion.hpf/blob/master/Documentation.pdf) (PDF)

## TODO

- Go through [Submitting Python](https://trac.osgeo.org/grass/wiki/Submitting/Python)
- Access input raster by row I/O
- Support for parallel processing
- Proper command history tracking.
- Add timestamps (r.timestamp, temporal framework)
- Deduplicate code where applicable
- Make verbose level messages shorter, yet more informative (ie report center cell)
- Test if it compiles in other systems
- Check options to integrate in [i.pansharpen](https://grass.osgeo.org/grass-stable/manuals/i.pansharpen.html). Think of FFM methods vs. Others?
- Improve Documentation.lyx

## REFERENCES

- Gangkofner, U. G., Pradhan, P. S., and Holcomb, D. W. (2008). Optimizing the high-pass filter addition technique for image fusion. PHOTOGRAMMETRIC ENGINEERING & REMOTE SENSING, 74(9):1107--1118.
- "ERDAS IMAGINE." Accessed March 19, 2015. [ERDAS IMAGINE Help](http://doc.hexagongeospatial.com/ERDAS%20IMAGINE/ERDAS_IMAGINE_Help/#ii_hpfmerge_mergedialog.htm).
- Aniruddha Ghosh & P.K. Joshi (2013) Assessment of pan-sharpened very high-resolution WorldView-2 images, International Journal of Remote Sensing, 34:23, 8336-8359

## SEE ALSO

*[i.pansharpen](https://grass.osgeo.org/grass-stable/manuals/i.pansharpen.html)*

## AUTHORS

Nikos Alexandris  
Panagiotis Mavrogiorgos

<!-- source: i.fusion.hpf.md -->

## DESCRIPTION

*i.fusion.hpf* is an implementation of the High Pass Filter Additive
(HPFA) Fusion Technique. It combines high-resolution panchromatic data
with lower resolution multispectral data, resulting in an output with
both excellent detail and a realistic representation of original
multispectral scene colors. The process involves a convolution using a
High Pass Filter (HPF) on the high resolution data, then combining this
with the lower resolution multispectral data. Optionally, a linear
histogram matching technique is performed in a way that matches the
resulting Pan-Sharpened image to the statistical mean and standard
deviation of the original multi-spectral image.

### Background

1. Computing ratio of low (Multi-Spectral) to high (Panchromatic)
    resolutions
2. High Pass Filtering the Panchromatic Image
3. Resampling MSX image to the higher resolution
4. Adding weighted High-Pass-Filetred image to the upsampled MSX image
5. Optionally, matching histogram of Pansharpened image to the one of
    the original MSX image

```text
Figure:
 ____________________________________________________________________________
+                                                                            +
| Pan Img ->  High Pass Filter  ->  HP Img                                   |
|                                      |                                     |
|                                      v                                     |
| MSx Img ->  Weighting Factors ->  Weighted HP Img                          |
|       |                              |                                     |
|       |                              v                                     |
|       +------------------------>  Addition to MSx Img  =>  Fused MSx Image |
+____________________________________________________________________________+

```

Source: Gangkofner, 2008

## NOTES

- Grasping and testing the various parameters that define the
    High-Pass filter's kernel size and center value is a matter of short
    time.
- Works with any number and type of raster imagery (8-bit, 16-bit)
- The "black border" effect, possibly caused due to a non-perfect
    match of the high vs. the low resolution of the input images, can be
    trimmed out by using the `trim` option --a floating point "trimming
    factor" with which to multiply the pixel size of the low resolution
    image-- and shrink the extent of the output image.

## EXAMPLE

The module is fairly easy to use. Arbitrary examples:

### Pansharpening of one band

```sh
i.fusion.hpf pan=Panchromatic msx=Red
```

### Pansharpening of multiple bands

```sh
i.fusion.hpf pan=Panchromatic msx=Red,Green,Blue,NIR
```

### North Carolina: pansharpening of multiple bands

Example using the North Carolina sample dataset, `landsat` mapset:

```sh
# pansharpening of R, G, B, NIR
g.region raster=lsat7_2002_80 -p
i.fusion.hpf pan=lsat7_2000_80 msx=lsat7_2000_10,lsat7_2000_20,lsat7_2000_30,lsat7_2000_40 suffix=_hpf

# visual comparison
d.mon wx0
d.rgb b=lsat7_2000_10 g=lsat7_2000_20 r=lsat7_2000_30

# color balance pansharpened scene
i.colors.enhance b=lsat7_2000_10_hpf g=lsat7_2000_20_hpf r=lsat7_2000_30_hpf
d.rgb b=lsat7_2000_10_hpf g=lsat7_2000_20_hpf r=lsat7_2000_30_hpf
```

![image-alt](i_fusion_hpf_lsat7_orig_rgb.png)  
*Figure: Original Landsat 7 RGB color composite at 28.5m resolution
(North Carolina, Raleigh subset)*

![image-alt](i_fusion_hpf_lsat7_hpf_rgb.png)  
*Figure: Pansharpened Landsat 7 RGB color composite at 14.25m
resolution(North Carolina, Raleigh subset)*

### Further examples

Various illustrated examples detailed in the document [i.fusion.hpf,
implementation of the High Pass Filter Additive (HPFA) Image Fusion
Technique](https://gitlab.com/NikosAlexandris/i.fusion.hpf/blob/master/Documentation.pdf)
(PDF)

## TODO

- Go through [Submitting
    Python](https://trac.osgeo.org/grass/wiki/Submitting/Python)
- Access input raster by row I/O
- Support for parallel processing
- Proper command history tracking.
- Add timestamps (r.timestamp, temporal framework)
- Deduplicate code where applicable
- Make verbose level messages shorter, yet more informative (ie report
    center cell)
- Test if it compiles in other systems
- Check options to integrate in
    [i.pansharpen](https://grass.osgeo.org/grass-stable/manuals/i.pansharpen.html).
    Think of FFM methods vs. Others?
- Improve Documentation.lyx

## REFERENCES

- Gangkofner, U. G., Pradhan, P. S., and Holcomb, D. W. (2008).
    Optimizing the high-pass filter addition technique for image fusion.
    PHOTOGRAMMETRIC ENGINEERING & REMOTE SENSING, 74(9):1107--1118.
- "ERDAS IMAGINE." Accessed March 19, 2015. [ERDAS IMAGINE
    Help](http://doc.hexagongeospatial.com/ERDAS-IMAGINE/ERDAS_IMAGINE_Help/#ii_hpfmerge_mergedialog.htm).
- Aniruddha Ghosh & P.K. Joshi (2013) Assessment of pan-sharpened very
    high-resolution WorldView-2 images, International Journal of Remote
    Sensing, 34:23, 8336-8359

## SEE ALSO

*[i.pansharpen](https://grass.osgeo.org/grass-stable/manuals/i.pansharpen.html)*

## AUTHORS

Nikos Alexandris  
Panagiotis Mavrogiorgos

