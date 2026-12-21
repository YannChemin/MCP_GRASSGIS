<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## GRASS 8.6.0dev Reference Manual

**Geographic Resources Analysis Support System**, commonly referred to as [GRASS](https://grass.osgeo.org), is a [Geographic Information System](https://en.wikipedia.org/wiki/Geographic_information_system) (GIS) used for geospatial data management and analysis, image processing, graphics/maps production, spatial modeling, and visualization. GRASS is currently used in academic and commercial settings around the world, as well as by many governmental agencies and environmental consulting companies.

This reference manual details the use of modules distributed with Geographic Resources Analysis Support System (GRASS), an open source ([GNU GPLed](https://www.gnu.org/licenses/gpl.html)), image processing and geographic information system (GIS).

Go to [Imagery introduction](imageryintro.html) \| [topics](topics.html)

Go [back to help overview](index.html)

### Imagery commands:

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr class="odd">
<td data-valign="top"><a href="i.albedo.html">i.albedo</a></td>
<td>Computes broad band albedo from surface reflectance.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="i.aster.toar.html">i.aster.toar</a></td>
<td>Calculates Top of Atmosphere Radiance/Reflectance/Brightness Temperature from ASTER DN.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="i.atcorr.html">i.atcorr</a></td>
<td>Performs atmospheric correction using the 6S algorithm.<br />
</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="i.band.library.html">i.band.library</a></td>
<td>Prints available semantic label information used for multispectral data.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="i.biomass.html">i.biomass</a></td>
<td>Computes biomass growth, precursor of crop yield calculation.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="i.cca.html">i.cca</a></td>
<td>Canonical components analysis (CCA) program for image processing.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="i.cluster.html">i.cluster</a></td>
<td>Generates spectral signatures for land cover types in an image using a clustering algorithm.<br />
</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="i.colors.enhance.html">i.colors.enhance</a></td>
<td>Performs auto-balancing of colors for RGB images.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="i.eb.eta.html">i.eb.eta</a></td>
<td>Actual evapotranspiration for diurnal period (Bastiaanssen, 1995).</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="i.eb.evapfr.html">i.eb.evapfr</a></td>
<td>Computes evaporative fraction and root zone soil moisture.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="i.eb.hsebal01.html">i.eb.hsebal01</a></td>
<td>Computes sensible heat flux iteration SEBAL 01.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="i.eb.netrad.html">i.eb.netrad</a></td>
<td>Net radiation approximation (Bastiaanssen, 1995).</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="i.eb.soilheatflux.html">i.eb.soilheatflux</a></td>
<td>Soil heat flux approximation (Bastiaanssen, 1995).</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="i.emissivity.html">i.emissivity</a></td>
<td>Computes emissivity from NDVI, generic method for sparse land.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="i.evapo.mh.html">i.evapo.mh</a></td>
<td>Computes evapotranspiration calculation modified or original Hargreaves formulation, 2001.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="i.evapo.pm.html">i.evapo.pm</a></td>
<td>Computes potential evapotranspiration calculation with hourly Penman-Monteith.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="i.evapo.pt.html">i.evapo.pt</a></td>
<td>Computes evapotranspiration calculation Priestley and Taylor formulation, 1972.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="i.evapo.time.html">i.evapo.time</a></td>
<td>Computes temporal integration of satellite ET actual (ETa) following the daily ET reference (ETo) from meteorological station(s).</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="i.fft.html">i.fft</a></td>
<td>Fast Fourier Transform (FFT) for image processing.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="i.gensig.html">i.gensig</a></td>
<td>Generates statistics for i.maxlik from raster map.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="i.gensigset.html">i.gensigset</a></td>
<td>Generates statistics for i.smap from raster map.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="i.group.html">i.group</a></td>
<td>Creates, edits, and lists groups of imagery data.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="i.his.rgb.html">i.his.rgb</a></td>
<td>Transforms raster maps from HIS (Hue-Intensity-Saturation) color space to RGB (Red-Green-Blue) color space.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="i.ifft.html">i.ifft</a></td>
<td>Inverse Fast Fourier Transform (IFFT) for image processing.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="i.image.mosaic.html">i.image.mosaic</a></td>
<td>Mosaics several images and extends colormap.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="i.in.spotvgt.html">i.in.spotvgt</a></td>
<td>Imports SPOT VGT NDVI data into a raster map.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="i.landsat.acca.html">i.landsat.acca</a></td>
<td>Performs Landsat TM/ETM+ Automatic Cloud Cover Assessment (ACCA).</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="i.landsat.toar.html">i.landsat.toar</a></td>
<td>Calculates top-of-atmosphere radiance or reflectance and temperature for Landsat MSS/TM/ETM+/OLI</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="i.maxlik.html">i.maxlik</a></td>
<td>Classifies the cell spectral reflectances in imagery data.<br />
</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="i.modis.qc.html">i.modis.qc</a></td>
<td>Extracts quality control parameters from MODIS QC layers.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="i.oif.html">i.oif</a></td>
<td>Calculates Optimum-Index-Factor table for spectral bands</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="i.ortho.camera.html">i.ortho.camera</a></td>
<td>Select and modify the imagery group camera reference file.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="i.ortho.elev.html">i.ortho.elev</a></td>
<td>Select or modify the target elevation model.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="i.ortho.init.html">i.ortho.init</a></td>
<td>Interactively creates or modifies entries in a camera initial exposure station file for imagery group referenced by a sub-block.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="i.ortho.photo.html">i.ortho.photo</a></td>
<td>Menu driver for the photo imagery programs.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="i.ortho.rectify.html">i.ortho.rectify</a></td>
<td>Orthorectifies an image by using the image to photo coordinate transformation matrix.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="i.ortho.target.html">i.ortho.target</a></td>
<td>Select or modify the imagery group target.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="i.ortho.transform.html">i.ortho.transform</a></td>
<td>Computes a coordinate transformation based on the control points.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="i.pansharpen.html">i.pansharpen</a></td>
<td>Image fusion algorithms to sharpen multispectral with high-res panchromatic channels</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="i.pca.html">i.pca</a></td>
<td>Principal components analysis (PCA) for image processing.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="i.rectify.html">i.rectify</a></td>
<td>Rectifies an image by computing a coordinate transformation for each pixel in the image based on the control points.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="i.rgb.his.html">i.rgb.his</a></td>
<td>Transforms raster maps from RGB (Red-Green-Blue) color space to HIS (Hue-Intensity-Saturation) color space.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="i.segment.html">i.segment</a></td>
<td>Identifies segments (objects) from imagery data.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="i.signatures.html">i.signatures</a></td>
<td>Manage imagery classification signature files</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="i.smap.html">i.smap</a></td>
<td>Performs contextual image classification using sequential maximum a posteriori (SMAP) estimation.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="i.spectral.html">i.spectral</a></td>
<td>Displays spectral response at user specified locations in group or images.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="i.svm.predict.html">i.svm.predict</a></td>
<td>Predict with a SVM<br />
</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="i.svm.train.html">i.svm.train</a></td>
<td>Train a SVM<br />
</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="i.target.html">i.target</a></td>
<td>Targets an imagery group to a GRASS location and mapset.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="i.tasscap.html">i.tasscap</a></td>
<td>Performs Tasseled Cap (Kauth Thomas) transformation.</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="i.topo.corr.html">i.topo.corr</a></td>
<td>Computes topographic correction of reflectance.</td>
</tr>
<tr class="even">
<td data-valign="top"><a href="i.vi.html">i.vi</a></td>
<td>Calculates different types of vegetation indices.<br />
</td>
</tr>
<tr class="odd">
<td data-valign="top"><a href="i.zc.html">i.zc</a></td>
<td>Zero-crossing "edge detection" raster function for image processing.</td>
</tr>
</tbody>
</table>

------------------------------------------------------------------------

[Main index](index.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
