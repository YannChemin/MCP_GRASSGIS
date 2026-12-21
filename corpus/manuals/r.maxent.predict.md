<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.maxent.predict*** - Use a Maxent model to create a suitability distribution layer

## KEYWORDS

[modeling](modeling.html), [Maxent](topic_Maxent.html)

## SYNOPSIS

<div id="name">

**r.maxent.predict**  

</div>

**r.maxent.predict --help**  

<div id="synopsis">

**r.maxent.predict** \[-**ecfp**\] **lambdafile**=*name* \[**rasters**=*name*\[,*name*,...\]\] \[**variables**=*string*\] \[**projectionlayers**=*name*\] \[**alias_file**=*name*\] **output**=*name* \[**maxent**=*name*\] \[**java**=*name*\] \[**memory**=*memory in MB*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-e**  
Automatically adapt resolution

When the ns and ew resolution are not the same, nearest neighbor resampling will be used to ensure both are the same.

**-c**  
Do not apply clamping

Do not apply clamping when projecting.

**-f**  
Fade effect clamping

Reduce prediction at each point in projections by the difference between clamped and non-clamped output at that point.

**-p**  
Print Maxent command

Print the Maxent command used to create the prediction layer. For debugging.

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

**lambdafile**=*name* **\[required\]**  
Lambda model file

Lambda model file created by Maxent or the r.maxent.train addon.

**rasters**=*name\[,*name*,...\]*  
Names of the input raster layers

Names of the raster layers representing the environmental variables used in the Maxent model.

**variables**=*string*  
variable names

Names of the environmental parameter(s) as used in the model. These need to be given in the same order as the corresponding raster layers. If left out, the names are assumed to be the same as the name of the raster layers.

**projectionlayers**=*name*  
Location of folder with set of environmental variables.

Directory with set of rasters representing the same environmental variables as used to create the Maxent model. The names of the raster layers, excluding the file extension, need to be the same as the variable names used to create the Maxent model.

**alias_file**=*name*  
csv file with variable and layer names

A csv file with in the first column the names of the explanatory variables used in the model, and in the second column the names of corresponding raster layers. Make sure both are provided in the same order.

**output**=*name* **\[required\]**  
Prediction raster layer

The name of the raster layer with the predicted suitability scores

**maxent**=*name*  
Location Maxent jar file

Give the path to the Maxent executable file (maxent.jar)

**java**=*name*  
Location java executable

If Java is installed, but cannot be found, the user can provide the path to the java executable file. Note, an alternative is to use the r.maxent.setup addon.

**memory**=*memory in MB*  
Maximum memory to be used (in MB)

Maximum memory to be used by Maxent (in MB)

Default: *300*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
  - <a href="#1:-data-preparation" class="toc">1: Data preparation</a>
  - <a href="#2:-train-the-model" class="toc">2: Train the model</a>
  - <a href="#3:-create-a-prediction-layer" class="toc">3: Create a prediction layer</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The *r.maxent.predict* module is a front-end to the Maxent software, providing a convenient way to run the Maxent software, and create output layers in GRASS GIS.

<div align="left" style="margin: 10px">

[<img src="r_maxent_predict_workflow.png" data-border="0" alt="workflow, from data preparation, training a model to model prediction" />](r_maxent_predict_workflow.png)  
*A workflow, from data preparation, training a model to model prediction using three GRASS GIS addons.*

</div>

It is part of a set of three addons that can be used to prepare the input data for the Maxent model (*v.maxent.sdm*), to train a maxent presence only model (*r.maxent.train*), and to use the model to create prediction layers (this module). The *r.maxent.predict* modules uses the model (the *.lambdas* file) created with *r.maxent.train* (or the Maxent software directly) and applies this to a set of environmental raster layers. These should represent the same variables as used to create the model, but can represent a different area, of future conditions.

The *r.maxent.train* creates a file *maxent_explanatory_variable_names.csv*, which you can check for the names of the predictor variables. If these are different from the input raster layers, you can provide the variable names using the *variables* parameter. Alternatively, you can provide a CSV file with the names of the explanatory variables (first column) and the names of the corresponding raster layers (second column).

Maxent includes the option of “clamping” projections. This constrains the values for environmental values in the projected range to the limit of that variable that is found in the training range. By default, Maxent applied clamping. You can disable this by setting the *-c* flag. You also have the option to reduce the prediction at each point in projections by the difference between clamped and non-clamped output at that point. Use the *-f* to enable this option.

## <span id="notes">NOTES</span>

This addon requires the Maxent software (version ≥ 3.4). You can download the software from the [Maxent website](https://biodiversityinformatics.amnh.org/open_source/maxent). The *r.maxent.setup* module provides an helper function to enable GRASS GIS to use the Maxent software.

## <span id="example">EXAMPLE</span>

The examples below use a dataset that you can download [from here](https://ecodiv.earth/share/reader_SDM/grassmaxent_sampledata.zip). It includes a vector point layer with observation locations of the pale-throated sloth (*Bradypus tridactylus*) from [GBIF](https://doi.org/10.15468/dl.br8b4a), the [IUCN RedList range map](https://www.iucnredlist.org/species/3037/210442660) of the species, a boundary layer of the South American countries from [NaturalEarth](https://www.naturalearthdata.com/downloads/50m-cultural-vectors/) and a number of bioclim raster layers from [WorldClim](https://www.worldclim.org/) version 2.1, representing the climate conditions representing the period 1970-2000 and the climate conditions predicted for 2061–2080 based on the GCM BCC-CSM2-MR and SSP 585.

The zip file contains a folder *sampledata*. This is a location with five subfolders *PERMANENT*, *sloth*, *current*, *future* and *model01*. Copy this Location to a GRASS Database (use an existing one or create one first). If you are not familiar with the concept of *Locations* and *Mapsets*, please first read the [explanation](https://grass.osgeo.org/grass83/manuals/grass_database.html) about the GRASS GIS database.

Unzip the file, start up GRASS GIS, open the GRASS GIS database to which you copied the folder *sampledata*, switch to the Location *sampledata* and open the mapset *model01*. This mapset should have access to the other mapsets.

### <span id="1:-data-preparation">1: Data preparation</span>

You can use the *v.maxent.swd* to create the required input layers. The code below creates the SWD file with the locations where the species has been recorded (**species_output**) and a SWD file with randomly created background point locations (**bgr_ouput**). The SWD files contain, for each location, the values of the raster layers selected with the **evp_maps** parameter. With the parameter **export_rasters** you tell the addon to export the raster layers as well.

<div class="code">

    v.maxent.swd -t \
     species=Bradypus_tridactylus \
     evp_maps=bio02,bio03,bio08,bio09,bio13,bio15,bio17 \
     evp_cat=sa_eco_l2@current \
     alias_cat=landuse \
     nbgp=10000 \
     bgr_output=bgrd_swd.csv \
     species_output=spec_swd.csv \
     export_rasters=envlayers

</div>

The output is a folder with the so-called SWD files with the XY coordinates for the species presence location (*spec_swd.csv*) and the background locations (*bgrd_swd.csv*. Both also include the values of the input raster layers for the given point locations. In addition, there is the subfolder *envlayers* with the environmental raster layers in *ascii* format.

### <span id="2:-train-the-model">2: Train the model</span>

Use the output of *v.maxent.swd* as input for *r.maxent.train*. First create a subfolder *output_model1*, so we can write the output to that folder.

The **projectionlayers** parameter is optionally. If you set it, a raster prediction layer will be created that represent the potential suitability distribution under current conditions (the conditions used to train the model).

With the **-y** and **-b** flags the point layers with the sample predictions and the predictions at the background point locations are created. Their values correspond to the values of the raster prediction layer.

<div class="code">

    r.maxent.train -y -b -g \
      samplesfile=spec_swd.csv \
      environmentallayersfile=bgrd_swd.csv \
      togglelayertype=landuse \
      projectionlayers=envlayers \
      samplepredictions=model_1_samplepred \
      backgroundpredictions=model_1_bgrdpred \
      predictionlayer=model_1_suitability_current \
      outputdirectory=output_model1

</div>

When *r.maxent.train* is finished, go to the output folder and open the *Bradypus_tridactylus.html* file for an explanation of the different model outputs and model evaluation statistics. For a more detailed explanation, see the tutorial on the [Maxent website](https://biodiversityinformatics.amnh.org/open_source/maxent/).

In your current mapset, you'll find the raster prediction layer, and the sample and background point layers with the predicted values.

<div align="left" style="margin: 10px">

[<img src="r_maxent_predict_01.png" data-border="0" alt="Output layers in GRASS GIS" />](r_maxent_predict_01.png)  
*The example creates the prediction raster layer 'model_1_suitability_current', the sample point layer 'model_1_samplepred' and the background point layer 'model_bgrdpred' (for the latter, only part of the map is shown here).*

</div>

### <span id="3:-create-a-prediction-layer">3: Create a prediction layer</span>

The third step is to use the model created in the previous step to predict the species suitability distribution under future climates. Note, we are going to make the (unrealistic) assumption that the ecosystems do not change.

<div class="code">

    r.maxent.predict
      lambda=output_model1/Bradypus_tridactylus.lambdas \
      rasters=bio02_ssp585,bio03_ssp585,bio08_ssp585,bio09_ssp585,bio13_ssp585,bio15_ssp585,bio17_ssp585,sa_eco_l2 \
      variables=bio02,bio03,bio08,bio09,bio13,bio15,bio17,landuse \
      output=model_1_ssp585

</div>

The resulting layer is written to the current mapset as *model_1_ssp585* (right map in the figure below). The results suggest the area with suitable conditions will increase under future climates compared the that under the current conditions (left map in the figure below). This result is unexpected, and warrants further investigation.

<div align="left" style="margin: 10px">

[<img src="r_maxent_predict_02.png" data-border="0" alt="Predicted suitability map for Bradypus tridactylus for the period 2061-2080 based on the GCM BCC-CSM2-MR and SSP 585." />](r_maxent_predict_02.png)  
*Predicted suitabilty for the period 2061-2080 based on the GCM BCC-CSM2-MR and SSP 585.*

</div>

## <span id="references">REFERENCES</span>

- Steven J. Phillips, Miroslav Dudík, Robert E. Schapire. 2020: Maxent software for modeling species niches and distributions (Version 3.4.1). Available from url: <https://biodiversityinformatics.amnh.org/open_source/maxent> and <https://github.com/mrmaxent/Maxent>
- Steven J. Phillips, Miroslav Dudík, Robert E. Schapire. 2004: A maximum entropy approach to species distribution modeling. In Proceedings of the Twenty-First International Conference on Machine Learning, pages 655-662, 2004.
- Steven J. Phillips, Robert P. Anderson, Robert E. Schapire. 2006: Maximum entropy modeling of species geographic distributions. Ecological Modelling, 190:231-259, 2006.
- Jane Elith, Steven J. Phillips, Trevor Hastie, Miroslav Dudík, Yung En Chee, Colin J. Yates. 2011: A statistical explanation of MaxEnt for ecologists. Diversity and Distributions, 17:43-57, 2011.

## <span id="see-also">SEE ALSO</span>

- [v.maxent.swd](v.maxent.swd.html), creating species and background swd files and prediction rasters that can be used directly by the *r.maxent.train* addon (or the Maxent software itself) to create species distribution models.
- [r.out.maxent_swd](r.out.maxent_swd.html), creating species and background swd files based on species distribution data in raster format.
- [r.maxent.train](r.maxent.train.html), creates a maxent model based on presence point data a set of environmental predictor layers.
- [r.maxent.setup](r.maxent.setup.html), helper function to allow GRASS to use Maxent.

## <span id="author">AUTHOR</span>

[Paulo van Breugel](https://ecodiv.earth), [HAS green academy](https://has.nl), [Innovative Biomonitoring research group](https://www.has.nl/en/research/professorships/innovative-bio-monitoring-professorship/), [Climate-robust Landscapes research group](https://www.has.nl/en/research/professorships/climate-robust-landscapes-professorship/)

## SOURCE CODE

Available at: [r.maxent.predict source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.maxent.predict) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.maxent.predict))

Latest change: Thursday Aug 06 09:46:24 2026 in commit: 0a20df5843f6efaed97780d24fcf70a69157cde6

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
