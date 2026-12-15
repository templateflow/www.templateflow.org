# Metadata

Besides its images, a template directory (`tpl-<label>/`) holds files that describe it: who built it and how, under which license, with which atlases and cohorts.
This page lists them, as <!-- tfrules:version --> defines them.
[Naming](naming.md) gives the rules of file names, and `tfmgr validate` checks both (see [Validation rules](../contributing/validation.md)).

## Layout of a template

<!-- tfrules:layout -->

Other files and directories fail validation (rules [TF201](../contributing/validation.md#tf201) and [TF203](../contributing/validation.md#tf203)).

## `template_description.json`

The metadata of the template, checked against a [JSON Schema](../schema/template_description.schema.json) (rule [TF301](../contributing/validation.md#tf301)).
Its fields:

<!-- tfrules:description -->

For example, the start of `tpl-MNI152NLin2009cSym/template_description.json`:

```json
{
  "Authors": ["Fonov V", "Evans AC", "Botteron K", "Almli CR", "McKinstry RC", "Collins DL"],
  "BIDSVersion": "1.11.0",
  "Curators": ["Fonov V", "Esteban O"],
  "Identifier": "MNI152NLin2009cSym",
  "License": "LicenseRef-HPND-MNI",
  "Name": "ICBM 152 Nonlinear Symmetrical template version 2009c",
  "RRID": "RRID:SCR_008796",
  "ReferencesAndLinks": [
    "https://doi.org/10.1016/j.neuroimage.2010.07.033",
    "https://doi.org/10.1016/S1053-8119(09)70884-5",
    "http://nist.mni.mcgill.ca/?p=904",
    "https://doi.org/10.1007/3-540-48714-X_16"
  ],
  "Species": "Homo sapiens",
  "TemplateFlowVersion": "2.0.0",
  "res": {
    "1": {"origin": [-96.0, -132.0, -78.0], ...}
  }
}
```

The `res` keys match the `res-<index>` of file names, and each grid matches the headers of the images that use it (rules [TF330](../contributing/validation.md#tf330) and [TF701](../contributing/validation.md#tf701)).
A cohort's own `res` lists only what differs from the template-level grid.

## `README.md`

The methods summary of the template: who was averaged, how the images were acquired, how they were registered and averaged, and the references to cite.
TemplateFlow 2.0 requires it (rule [TF340](../contributing/validation.md#tf340)).
The template's page on this website shows it under *About this template*.

Links in it may point to other files of the template (`docs/atlases/CerebrA.md`) or of the Archive, through TemplateFlow URIs (see [Archive root](archive.md#templateflow-uris)).

## `LICENSE`

The text of the template's license.
Its first line is `SPDX-License-Identifier:` followed by the `License` of `template_description.json` (rule [TF505](../contributing/validation.md#tf505)):

```text
SPDX-License-Identifier: LicenseRef-HPND-MNI

Copyright (C) 1993-2004 Louis Collins, McConnell Brain ...
```

[Licenses](licenses.md) explains how parts of a template take other licenses.

## `CHANGES`

The changelog of the template: each entry gives a version or a date, and what changed.
When a template moves to TemplateFlow 2.0, an entry `2.0.0 <date>` lists the renamed files, the metadata that changed and the new files.

## Tables

All tables are tab-separated (`.tsv`), with a header row and `n/a` in empty cells (rule [TF406](../contributing/validation.md#tf406)).
A JSON sidecar of the same name describes their columns.

`tpl-<label>_atlases.tsv`
:   One row per atlas of the template: see [Atlases](atlases.md).

`tpl-<label>_cohorts.tsv`
:   One row per cohort, generated from the `cohort` block of `template_description.json` (`tfmgr generate cohorts`; rule [TF410](../contributing/validation.md#tf410)):

    <!-- tfrules:cohort-columns -->

`tpl-<label>_participants.tsv`
:   The participants averaged into the template, when the authors list them: `participant_id` (`sub-<label>`) and, where known, `age` and `sex`, with a `tpl-<label>_participants.json` describing the columns.

Lookup tables (`_dseg.tsv`, `_probseg.tsv`)
:   The labels of segmentations: see [Atlases](atlases.md#lookup-tables).

## JSON sidecars

A JSON file named like an image, without its extension, describes that image, for example what its `desc` means.
As in BIDS, a sidecar with fewer entities applies to every file whose name has them all.
Its keys must not be names of entities, such as `hemi` or `label`: the Python client would index them as entities of the files (rule [TF321](../contributing/validation.md#tf321)).
Atlas-level fields (name, authors, license) belong in the atlases table, not in sidecars (rule [TF608](../contributing/validation.md#tf608)).

## `docs/`

`docs/atlases/<label>.md`
:   The methods summary of each atlas, pointed to by the `readme` column of the atlases table.

`docs/licenses/<id>.txt`
:   The texts of licenses that parts of the template use, besides the template's own (in `LICENSE`).

`docs/<name>.md`
:   Other pages, such as the authors' own README.

## Generated files

`tfmgr generate` writes the files that follow from others, and `tfmgr validate` reports them when they are missing or out of date:

- `atlas-<label>_description.json`, one per row of the atlases table (`tfmgr generate atlases`);
- `tpl-<label>_cohorts.tsv` and its sidecar, from the `cohort` block (`tfmgr generate cohorts`).

```shell
tfmgr generate all tpl-MyTemplate          # write them
tfmgr generate all tpl-MyTemplate --check  # list what would change, and change nothing
```
