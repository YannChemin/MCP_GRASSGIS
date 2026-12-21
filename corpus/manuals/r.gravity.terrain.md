<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.gravity.terrain*** - A GRASS tool to calculate gravity terrain corrections

## KEYWORDS

[raster](raster.html), [algebra](topic_algebra.html), [random](keywords.html#random)

## SYNOPSIS

<div id="name">

**r.gravity.terrain**  

</div>

**r.gravity.terrain --help**  

<div id="synopsis">

**r.gravity.terrain** **elevation**=*name* **points**=*name* **output**=*name* **minimum_distance**=*float* **maximum_distance**=*float* **crustal_density**=*float* \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**--overwrite**  
Allow output files to overwrite existing files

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

**elevation**=*name* **\[required\]**  
Name of input elevation raster map

**points**=*name* **\[required\]**  
Name of input vector map

Input vector map of points containing the gravity stations

**output**=*name* **\[required\]**  
Name for output file

**minimum_distance**=*float* **\[required\]**  
Minimum distance from gravity station to calculate terrain correction

**maximum_distance**=*float* **\[required\]**  
Maximum distance from gravity station to calculate terrain correction

**crustal_density**=*float* **\[required\]**  
Crustal density in kg/m^3 used in the terrain correction (e.g.2670 kg/m^3)

Default: *2670*

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#complete-bouguer-correction-formula" class="toc">Complete Bouguer Correction formula</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#formula-used-in-terrain-correction" class="toc">Formula used in terrain correction</a>
- <a href="#use-of-minimum-and-maximum-distance-parameters:" class="toc">Use of minimum and maximum distance parameters:</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

The purpose of *r.gravity.terrain* is to compute gravity terrain corrections used in Complete Bouguer anomaly calculations from digital elevation models (DEM). Parameter **input elevation raster map** is the DEM used in the terrain correction. The region resolution should be set to match the DEM. Calculations are done in meters and so a UTM coordinate system should be used. Parameter **input vector map** is the vector points file containing the measured gravity station locations. Parameter **output file** is the output file containing the calculated terrain corrections in mgal. This tool also allows for multi-thread parallel processing to speed calculations.

## <span id="complete-bouguer-correction-formula">Complete Bouguer Correction formula</span>

This tool calculates the final term in the below equation (g(Terrain correction)).

#### g(Bouguer complete)=g(Observed) - g(Latitude) + g(Free Air) - g(Simple Bouguer) + g(Terrain correction)

A simple Bouguer correction approximates the gravity of rock from sea level to the measurement location as a flat slab. This works reasonably well in areas of low topographic relief. The gravity Terrain correction here takes into account the 3-D variability of crustal gravity due to spatial variations in elevation. In mountainous regions, this can be larger than the geological signature the gravity measurements are used to interpret.

## <span id="notes">NOTES</span>

This GRASS tool uses the Nowell (1999) formula 7 (after Blais and Ferland, 1984 Eq 4) to calculate terrain corrections for each DEM point with respect to each gravity measurement location. The tool must be used in a UTM coordinate system as the calculations depend on Cartesian geometry.

### <span id="formula-used-in-terrain-correction">Formula used in terrain correction</span>

#### g= G\*rho\*Acs\* ((1/d) – (1/d’))

#### 

This (g) is the gravitational effect difference from a uniform slab correction for a single DEM pixel with respect to the gravity station measurement location. It is a calculation for a flat-topped rectangular prism. There are other methods that could be implemented, but this is computationally efficient. Other methods include using prisms with slanted tops to better “fit" topography or fitting polynomial curves to topographic data. The thought is that with higher resolution DEM's there will be less difference between the various methods, and the one implemented here is computationally fast so that higher resolution DEM's can used more readily. All of the calculations are done in meters, kg and seconds, but final terrain correction values are reported in mgal (m/s<sup>2</sup> \*100,000).

#### Formula variables

G = 0.000000000066743: This is the universal gravitational constant ((m<sup>3</sup>/(kg\*s<sup>2</sup>) ) and is therefore fixed.

#### Formula variables

Rho = 2670 kg/m<sup>2</sup>: This is the rock density at a particular DEM pixel. Typically, in Bouguer terrain corrections this is a fixed value across all points. This GRASS tool allows the user to determine the density used in the terrain correction. However, future versions could be made to spatially vary according to a raster map to be more realistic. This is an entered variable.

#### Formula variables

Acs = 8100 m<sup>2</sup>: (for a 90 meter grid spacing) This is the cross-sectional area of a square DEM pixel in meters. This should correspond the GRASS region grid spacing (and the actual DEM).

#### Formula variables

d = ((X2- X1)<sup>2</sup>+(Y2- Y1)<sup>1/2</sup>: Distance from Gravity station to the center of the DEM pixel at constant elevation (calculated using the distance formula)

#### Formula variables

X1= gravity station UTM easting, Y1= gravity station UTM northing, X2 = DEM pixel center point UTM easting, Y2= DEM pixel center point UTM northing

#### Formula variables

d’ = (((d<sup>2</sup>)+(hdif<sup>2</sup>))<sup>1/2</sup>)): Distance from the Gravity station to the top of the DEM prism point in meters (calculated using the Pythagorean theorem)

#### Formula variables

hdif = \| Z2-Z1 \| (absolute value)

#### Formula variables

Z1= Gravity station elevation in meters

#### Formula variables

Z2 = DEM point elevation in meters

## <span id="use-of-minimum-and-maximum-distance-parameters:">Use of minimum and maximum distance parameters:</span>

These parameters set a minimum and maximum distance (d) from the Gravity station measurement (X1, Y1) for DEM terrain correction values to be calculated and summed. The terrain correction formula is an approximation and gives incorrect results if the closest DEM center is too close to the Gravity measurement point. The threshold value is empirically between 1/3 and 1/2 the DEM grid spacing value. For example, when using a 90m DEM a minimum value of 45-90 m is suggested. The maximum value is also subjective. Calculating a terrain correction for all DEM points out to 167 km from the station measurement point is considered complete as that is the horizon that effects an individual point on a spherical Earth. However, historically full calculations out to 167 km at a single grid spacing are not done due to computational intensity. This may or may not be an issue anymore. To accommodate this issue an inner terrain correction at a smaller grid spacing and an outer terrain correction at larger grid spacing have been used. The inner and outer terrain correction are summed together to create a complete gravity terrain correction. It still might be useful to do this if high resolution DEM data (e.g. 3 meter LIDAR) is used for the inner terrain correction. This would involve running the terrain correction routine twice with a different grid (region) spacing and minimum and maximum distances. The outer and then inner terrain corrections are then summed together.

## <span id="example">EXAMPLE</span>

<div class="code">

    g.region raster=90mSRTM_DEM
    r.gravity.terrain input=90mSRTM_DEM maximum_distance=30000 minimum_distance=90 points=stations output=corrections.txt

</div>

<div align="center" style="margin: 10px">

[<img src="r_gravity_terrain.png" data-border="0" width="700" height="600" alt="r_gravity_terrain example" />](r_gravity_terrain.png)  
*Figure 1: This is an example of a gravity terrain correction calculated out to 30km from the measurement site (located in the Sangre de Cristo Mountains / Spanish Peaks of Colorado). This tool does not output the above raster, but instead it is a visualization of an intermediate calculation product. The terrain correction value at each DEM pixel is summed and then output in this tool. The color scale shows gravity terrain correction values of individual pixels in mgal. For the above gravity point, the total terrain correction is 8.56 mgal for an n of 3,0163,432 cells.*

</div>

  

<div align="center" style="margin: 10px">

[<img src="TC_compare.png" data-border="0" width="650" height="400" alt="r_gravity_terrain example" />](TC_compare.png)  
*Figure 2: Above is a comparison of the terrain correction output of this tool with values from the El Paso PACES gravity database downloaded in 2015 using 90m SRTM DEM data out to 167 km. The dataset is 131 gravity points from the Sangre de Cristo Mountains and Raton basin of Colorado. There is a strong linear correlation between the two correction techniques (R<sup>2</sup> of 0.989), but the one used here outputs somewhat smaller values at high terrain correction magnitudes. However, this could also be due to the small number of points with terrain correction values greater than 20 mgal.*

</div>

## <span id="references">REFERENCES</span>

Nowell, D.A.G., 1999. Gravity terrain corrections—an overview. Journal of Applied Geophysics, 42(2), pp.117-134.  
  
Blais, J.A.R. and Ferland, R., 1984. Optimization in gravimetric terrain corrections. Canadian Journal of Earth Sciences, 21(5), pp.505-515.

## <span id="see-also">SEE ALSO</span>

*[g.region](https://grass.osgeo.org/grass-stable/manuals/g.region.html), [r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html)*

## <span id="authors">AUTHORS</span>

David W. Farris- East Carolina University  
e-mail: farrisd19@ecu.edu  
<https://geology.ecu.edu/people/davidfarris/>

## SOURCE CODE

Available at: [r.gravity.terrain source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.gravity.terrain) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.gravity.terrain))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
