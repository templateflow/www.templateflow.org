
The TemplateFlow Archive is organized in a [BIDS-like structure](https://bids-specification.readthedocs.io/en/derivatives/).
However, it deviates from the standard at times (e.g., the `tpl` key replaces `sub`).
Here we outline the most common names that are found in TemplateFlow.

Common key names used in TemplateFlow, in the order they appear in file names:

Key | Entity | Description
--- | :-: | ---
`tpl` | Template identifier | A unique name of the template, matching those of BIDS.
`atlas` | Atlas | Name of an atlas.
`scale` | Scale | Level of regional detail of an atlas, often the number of regions.
`res` | Resolution | See `template_description.json` within each template for more information about what the index specifies.
`desc` | Description | Additional information about the file to differentiate it from other files.

TemplateFlow uses all the valid suffices of BIDS, but the most commonly found in the Archive are:

Suffix | Description
--- | ---
`dseg` | discrete segmentation
`probseg` | probabilistic segmentation
`mask` | binary mask
`xfm` | transform file
`T2w` | T2 weighted image
`T1w` | T1 weighted image

Common file-formats used in TemplateFlow:

Extension | Description
--- | ---
`.nii.gz` | Image
`.tsv`    | Tabular information
`.json`   | Meta-information
`.h5`     | Transform file


Thus a template with the following name:
`tpl-Test_atlas-MyAtlas_scale-200_res-1_dseg.nii.gz` would be a
NIfTI image containing the discrete segmentation of `MyAtlas` into
200 regions (`scale-200`). The template identifier is `Test`.
The `res` value is an integer index: the resolution information will be
found in the `template_description.json` file under the entry `res` → `1`.
Index values (`res`, `cohort`, `scale`) are written without zero padding: `res-1`, not `res-01`.
Templates that still use `res-01` are renamed in TemplateFlow 2.0; the Python client selects either name with `resolution=1`.
Entities follow the order of the BIDS specification (`atlas` and `scale` come before `res`, and `desc` comes last).
