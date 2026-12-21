<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.vif*** - To calculate the stepwise variance inflation factor.

## KEYWORDS

[raster](raster.html), [variance inflation factor](topic_variance_inflation_factor.html), [VIF](keywords.html#VIF)

## SYNOPSIS

<div id="name">

**r.vif**  

</div>

**r.vif --help**  

<div id="synopsis">

**r.vif** \[-**svf**\] **maps**=*string*\[,*string*,...\] \[**retain**=*string*\[,*string*,...\]\] \[**maxvif**=*number*\] \[**file**=*name*\] \[**n**=*number*\] \[**seed**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-s**  
Generate random seed (result is non-deterministic)

**-v**  
Only print selected variables to screen

**-f**  
low-memory option (will use full raster layers)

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

**maps**=*string\[,*string*,...\]* **\[required\]**  
variables

**retain**=*string\[,*string*,...\]*  
variables

**maxvif**=*number*  
Maximum vif

**file**=*name*  
Name of output text file

**n**=*number*  
number of sample points (number or percentage)

**seed**=*integer*  
Seed for rand() function

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#example-1" class="toc">Example 1</a>
  - <a href="#example-2" class="toc">Example 2</a>
  - <a href="#example-3" class="toc">Example 3</a>
- <a href="#citation" class="toc">Citation</a>
- <a href="#references" class="toc">References</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The *r.vif* module computes the variance inflation factor ([VIF](https://en.wikipedia.org/wiki/Variance_inflation_factor)) \[1\] and the square root of the VIF. The VIF quantifies how much the variance (the square of the estimate's standard deviation) of an estimated regression coefficient is increased because of [multi-collinearity](https://en.wikipedia.org/wiki/Multicollinearity). The square root of VIF is a measure of how much larger the standard error is, compared with what it would be if that variable were uncorrelated with the other predictor variables in the model.

By default, the VIF is calculated for each variable. If the user sets a VIF threshold value (maxvif) a stepwise variable selection procedure \[2\] is used whereby after computing the VIF for each explanatory variable, the variable with the highest VIF is removed. Next, the VIF values are computed again for the reduced set of variables. This will be repeated till the VIF is smaller than maxvif. This can thus be used to select a sub-set of variables for e.g., multiple regression analysis.

The user can optionally select one or more variables to be retained in the stepwise selection. For example, let's assume the user selects the variable *bio_5* to be retained. If in any step this variable has the highest VIF, the variable with the next highest VIF will be removed instead (see the examples).

The user can set the 'v' flag to only print the finally selected variables to the standard output (console). Note that this only works when the stepwise selection procedure is invoked, i.e., when the maxvif is set. This option makes it easier to use the output of r.vif in another function directly (see example).

## <span id="notes">NOTES</span>

To compute the vif all data layers are read in as a numpy array (non-data cells are ignored). When input layers are large or there are many input layers, memory usage may become problematic. In such cases the user may opt to sample raster values for random locations and use that to compute the vif. The quantity of random locations to be generated either can be defined as a positive integer, or as a percentage of the raster map layer's cells (see [r.random](https://grass.osgeo.org/grass-stable/manuals/r.random.html) for details).

When using a random sub-set of raster cells as input, the user has the option to specifies the random seed used to generate the cells. The alternatively is to set the -s flag. In that case a radnom seed will be used. This yields a non-deterministic result, i.e., vif values may vary between runs. If the sub-set is too small it may even lead to differences in variables selected when running the step-wise procedure. Special care should be taken when many of the equations are undetermined (the value of vif is shown as *Inf*).

As an alternative, the user can set the *f* flag to evoke the 'low-memory option'. This will use the [r.regression.multi](r.regression.multi) function in the background to compute R<sup>2</sup>, the most memory demanding part of the computation. With this option, the addon can handle much larger data sets. The disadvantage is that it runs much slower.

## <span id="examples">EXAMPLES</span>

The following examples are based on the nc_climate_spm_2000_2012 sample data set which you can download from [GRASS GIS sample data download page](https://grass.osgeo.org/download/data/). This data set contains monthly rainfall and temperature data for the years 2000 - 2012. In the examples below, the monthly data of 2000 is used. The analyses are run on a smaller region, set below, to reduce the run time.

<div class="code">

    g.region n=226000 s=168500 w=229500 e=298500

</div>

### <span id="example-1">Example 1</span>

Run VIF, setting the maximum VIF at 10. The function will print the VIF computed at each step to the console. The same will also be written to a text file.

<div class="code">

    MAPS=`g.list type=raster pattern=*2011*precip sep=,`
    r.vif maps=$MAPS file=results1.csv maxvif=10

</div>

Below the results are shown (here only the first and last part of the output is shown to save space):

<div class="code">

    VIF round 1
    --------------------------------------
    variable            vif  sqrtvif
    2011_01_precip     6.86     2.62
    2011_02_precip     2.77     1.66
    2011_03_precip    33.17     5.76
    2011_04_precip    10.81     3.29
    2011_05_precip     4.82     2.20
    2011_06_precip     2.72     1.65
    2011_07_precip     1.44     1.20
    2011_08_precip    10.04     3.17
    2011_09_precip     3.16     1.78
    2011_10_precip     2.50     1.58
    2011_11_precip    16.71     4.09
    2011_12_precip    50.81     7.13

    ...
    ...

    VIF round 4
    --------------------------------------
    variable            vif  sqrtvif
    2011_01_precip     5.53     2.35
    2011_02_precip     2.13     1.46
    2011_04_precip     3.09     1.76
    2011_05_precip     4.10     2.03
    2011_06_precip     2.52     1.59
    2011_07_precip     1.24     1.11
    2011_08_precip     4.26     2.06
    2011_09_precip     3.01     1.74
    2011_10_precip     2.14     1.46


    selected variables are:
    --------------------------------------
    2011_01_precip, 2011_02_precip, 2011_04_precip,
    2011_05_precip, 2011_06_precip, 2011_07_precip,
    2011_08_precip, 2011_09_precip, 2011_10_precip

    Statistics are written to results.csv

</div>

The same results are (optionally) written to a comma delimited file (csv). It contains variables and the corresponding vif and sqrt(vif) for each round in the stepwise variable selection. The column 'removed' gives the variable that was removed in the previous round.

![](r_vif_example1.png)

### <span id="example-2">Example 2</span>

Run the same VIF analysis as above, but this time tell the function to retain the variable 2011_03_precip. Only the last few lines of the results are shown below. As you can see, a different set of variables is selected, which includes the variable '2011_03_precip'.

<div class="code">

    MAPS=`g.list type=raster pattern=*2011*precip sep=,`
    r.vif maps=$MAPS maxvif=10 retain=2011_03_precip file=results2.csv

</div>

The output is:

<div class="code">

    ...
    ...
    VIF round 4
    --------------------------------------
    variable            vif  sqrtvif
    2011_01_precip     6.42     2.53
    2011_02_precip     2.15     1.47
    2011_03_precip     4.06     2.01
    2011_05_precip     4.00     2.00
    2011_06_precip     2.09     1.44
    2011_07_precip     1.28     1.13
    2011_08_precip     5.86     2.42
    2011_09_precip     3.04     1.74
    2011_10_precip     2.29     1.51

    selected variables are:
    --------------------------------------
    2011_01_precip, 2011_02_precip, 2011_03_precip,
    2011_05_precip, 2011_06_precip, 2011_07_precip,
    2011_08_precip, 2011_09_precip, 2011_10_precip

    Statistics are written to results2.csv

</div>

### <span id="example-3">Example 3</span>

Like example 1, but without writing the results to file, and with the 'v' flag set, which means only the list with finally selected variables are printed to screen. This output can be directl parsed in a script.

<div class="code">

    MAPS=`g.list type=raster pattern=*2011*precip sep=,`
    r.vif -v maps=$MAPS maxvif=10

</div>

The output is:

<div class="code">

    2011_01_precip,2011_02_precip,2011_04_precip,
    2011_05_precip,2011_06_precip,2011_07_precip,
    2011_08_precip,2011_09_precip,2011_10_precip

</div>

This output can be captured in a variable 'SELECTION', which is used as input in *i.group* to create a group.

<div class="code">

    MAPS=`g.list type=raster pattern=*2011*precip sep=,`
    SELECTION=`r.vif -v maps=$MAPS maxvif=10`
    i.group group=group_example input=$SELECTION

</div>

This selects raster layers using the r.vif functions, and adds these raster layers to the group 'group_example':

<div class="code">

    Adding raster map <2011_01_precip@climate_1970_2012> to group
    Adding raster map <2011_02_precip@climate_1970_2012> to group
    Adding raster map <2011_04_precip@climate_1970_2012> to group
    Adding raster map <2011_05_precip@climate_1970_2012> to group
    Adding raster map <2011_06_precip@climate_1970_2012> to group
    Adding raster map <2011_07_precip@climate_1970_2012> to group
    Adding raster map <2011_08_precip@climate_1970_2012> to group
    Adding raster map <2011_09_precip@climate_1970_2012> to group
    Adding raster map <2011_10_precip@climate_1970_2012> to group

</div>

## <span id="citation">Citation</span>

Suggested citation:

van Breugel, P., Friis, I., Demissew, S., Lillesø, J.-P. B., & Kindt, R. 2015. Current and Future Fire Regimes and Their Influence on Natural Vegetation in Ethiopia. Ecosystems. doi: 10.1007/s10021-015-9938-x.

## <span id="references">References</span>

\[1\] Graham, M.H. 2003. Confronting multicollinearity in ecological multiple regression. Ecology 84: 2809-2815.

\[2\] Craney, T.A., & Surles, J.G. 2002. Model-Dependent Variance Inflation Factor Cutoff Values. Quality Engineering 14: 391-403.

## <span id="author">AUTHOR</span>

Paulo van Breugel, paulo at ecodiv.earth

## SOURCE CODE

Available at: [r.vif source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.vif) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.vif))

Latest change: Wednesday Sep 30 02:05:52 2026 in commit: c9c0885192ac1674bdb2516c91c6e5e0d5396c0e

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
