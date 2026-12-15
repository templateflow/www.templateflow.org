[![Update Archive](https://github.com/templateflow/templateflow/actions/workflows/build-skeleton.yml/badge.svg)](https://github.com/templateflow/templateflow/actions/workflows/build-skeleton.yml)

Group inference and reporting of neuroimaging studies require that individual's features are spatially aligned into a common frame where their location can be called standard ([Brett et al., 2002][1]).
To that end, a multiplicity of brain templates with anatomical annotations (i.e. atlases) have been published ([Dickie et al., 2017][2]).
However, a centralized resource that allows programmatic access to templates is lacking.
_TemplateFlow_ is a modular, version-controlled resource that allows researchers to use templates "off-the-shelf" and share new ones.

!!! info "TemplateFlow 2.0"
    The Archive is moving to _TemplateFlow 2.0_: file names that follow BIDS 1.11, a license and a methods summary for every template, and tables that describe its atlases and cohorts.
    Templates move one at a time, and each template's page shows the version it follows.
    Old file names keep working: see [what changes for you](usage/templateflow-2.md).

<!-- tfgallery:mosaic -->

The templates highlighted in blue are constituents of the Montreal Neurological Institute (MNI) portfolio.
The archive also holds templates of other human populations (pediatric and infant cohorts included) and of other species (rat, mouse, macaque, squirrel monkey), as well as surface templates such as `fsaverage` and `fsLR`.
Each template is distributed with atlas labels, segmentations, and metadata files.
This figure is regenerated from the archive every time a template changes.

Head over to the [templates](templates/index.md) to explore each one: its metadata, publications, license, and an interactive viewer of its images, atlases and surfaces.

## Bird's view over *TemplateFlow*

| ![Figure2](assets/templateflow_fig-birdsview.png) |
|:--:| 
| ***TemplateFlow* implements the FAIR guiding principles.** The *TemplateFlow Archive* can be accessed at a “low” level with DataLad, or at a “high” level with a *Python client*. New resources can be added through the *TemplateFlow Manager* Command Line Interface, which initiates a peer-review process before acceptance in the *Archive*. |



[1]: https://doi.org/10.1038/nrn756 "The problem of functional localization in the human brain."
[2]: https://dx.doi.org/10.3389/fninf.2017.00001 "Whole Brain Magnetic Resonance Image Atlases: A Systematic Review of Existing Atlases and Caveats for Use in Population Imaging"
