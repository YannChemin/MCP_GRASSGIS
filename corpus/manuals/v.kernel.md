<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.kernel*** - Generates a raster density map from vector points map.  
Density is computed using a moving kernel. Optionally generates a vector density map on a vector network.

## KEYWORDS

[vector](vector.html), [kernel density](topic_kernel_density.html), [point density](keywords.html#point%20density), [heatmap](keywords.html#heatmap), [hotspot](keywords.html#hotspot)

## SYNOPSIS

<div id="name">

**v.kernel**  

</div>

**v.kernel --help**  

<div id="synopsis">

**v.kernel** \[-**oqnm**\] **input**=*name* \[**net**=*name*\] \[**output**=*name*\] \[**net_output**=*name*\] **radius**=*float* \[**dsize**=*float*\] \[**segmax**=*float*\] \[**distmax**=*float*\] \[**multiplier**=*float*\] \[**node**=*string*\] \[**kernel**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-o**  
Try to calculate an optimal radius with given 'radius' taken as maximum (experimental)

**-q**  
Only calculate optimal radius and exit (no map is written)

**-n**  
In network mode, normalize values by sum of density multiplied by length of each segment. Integral over the output map then gives 1.0 \* multiplier

**-m**  
In network mode, multiply the result by number of input points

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

**input**=*name* **\[required\]**  
Name of input vector map with training points

**net**=*name*  
Name of input network vector map

**output**=*name*  
Name for output raster map

**net_output**=*name*  
Name for output vector density map

Outputs vector map if network map is given

**radius**=*float* **\[required\]**  
Kernel radius in map units

**dsize**=*float*  
Discretization error in map units

Default: *0.*

**segmax**=*float*  
Maximum length of segment on network

Default: *100.*

**distmax**=*float*  
Maximum distance from point to network

Default: *100.*

**multiplier**=*float*  
Multiply the density result by this number

Default: *1.*

**node**=*string*  
Node method

Options: *none, split*

Default: *none*

**none**: No method applied at nodes with more than 2 arcs

**split**: Equal split (Okabe 2009) applied at nodes

**kernel**=*string*  
Kernel function

Options: *uniform, triangular, epanechnikov, quartic, triweight, gaussian, cosine*

Default: *gaussian*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#known-issues" class="toc">KNOWN ISSUES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.kernel* generates a raster density map from vector points data using a moving kernel. Available [kernel density functions](https://en.wikipedia.org/wiki/Kernel_(statistics)#Kernel_functions_in_common_use) are *uniform, triangular, epanechnikov, quartic, triweight, gaussian, cosine*. The default function is *gaussian*.

The module can also generate a vector density map on a vector network. Conventional kernel functions produce biased estimates by overestimating the densities around network nodes, whereas the equal split method of Okabe et al. (2009) produces unbiased density estimates. The equal split method uses the kernel function selected with the **kernel** option and can be enabled with **node=split**.

## <span id="notes">NOTES</span>

The **multiplier** option is needed to overcome the limitation that the resulting density in case of a vector map output is stored as category (integer). The density result stored as category may be multiplied by this number.

For the *gaussian* kernel, standard deviation for the [gaussian function](https://en.wikipedia.org/wiki/Kernel_(statistics)#Kernel_functions_in_common_use) is set to 1/4 of the radius.

With the **-o** flag (experimental) the command tries to calculate an optimal radius. The value of *radius* is taken as maximum value. The radius is calculated based on the gaussian function, using ALL points, not just those in the current region.

The **-q** flag implies **-o**: it calculates the optimal radius in the same way and exits without writing any map. No output map name is needed.

## <span id="examples">EXAMPLES</span>

Compute density of points (using vector map of schools from North Carolina sample dataset):

<div class="code">

    g.region region=wake_30m
    v.kernel input=schools_wake output=schools_density radius=5000 multiplier=1000000
    r.colors map=schools_density color=bcyr

</div>

<img src="v_kernel.png" data-border="0" alt="Density of schools" />  
School density

## <span id="known-issues">KNOWN ISSUES</span>

The module only considers the presence of points, but not (yet) any attribute values.

## <span id="references">REFERENCES</span>

- Okabe, A., Satoh, T., Sugihara, K. (2009). *A kernel density estimation method for networks, its computational method and a GIS-based tool*. **International Journal of Geographical Information Science**, Vol 23(1), pp. 7-32.  
  DOI: [10.1080/13658810802475491](https://doi.org/10.1080/13658810802475491)

## <span id="see-also">SEE ALSO</span>

*[v.surf.rst](v.surf.rst.html)*

Overview: [Interpolation and Resampling](https://grasswiki.osgeo.org/wiki/Interpolation) in GRASS

## <span id="authors">AUTHORS</span>

Stefano Menegon, [ITC-irst](http://mpa.itc.it/), Trento, Italy  
Radim Blazek (additional kernel density functions and network part)

## SOURCE CODE

Available at: [v.kernel source code](https://github.com/OSGeo/grass/tree/main/vector/v.kernel) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.kernel))

Latest change: Tuesday Oct 20 09:16:58 2026 in commit: afb4ae8f9e11831051c4d0f1c06e3e07057057dc

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
