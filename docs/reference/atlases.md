# Atlases

An atlas of a template is a set of files named with the same `atlas-<label>`: segmentations (`dseg`, `probseg`), surface labels (`.label.gii`), boundary meshes, and the lookup tables that name their labels.
TemplateFlow 2.0 describes each atlas once, in a row of the template's atlases table, rather than in the sidecar of each file.

## The atlases table

`tpl-<label>_atlases.tsv` has one row per atlas of the template (rules [TF601](../contributing/validation.md#tf601) to [TF609](../contributing/validation.md#tf609)).
Its columns are those of BIDS for atlases, plus TemplateFlow's `readme` and `derived_from_atlas`:

<!-- tfrules:atlas-columns -->

- `atlas_id` is `atlas-<label>`, the entity as file names write it.
- `license` is an SPDX license expression (see [Licenses](licenses.md)).
- `authors`, `curators`, `funding` and `references_and_links` hold JSON arrays, such as `["Manera AL", "Dadar M"]`; people are written "Family I", as in `template_description.json`.
- `readme` is the path of the atlas's page in the template, `docs/atlases/<label>.md`.
- `derived_from_atlas` is the label of another atlas this one derives from, such as `Yeo2011`.
- Empty cells hold `n/a`.

For example, the row of the CerebrA atlas in `tpl-MNI152NLin2009cSym_atlases.tsv` (shown here one column per line):

```text
atlas_id              atlas-CerebrA
name                  Cerebrum Atlas (CerebrA)
license               CC0-1.0
description           Cortical and subcortical labels of Mindboggle-101, registered ...
authors               ["Manera AL", "Dadar M", "Fonov V", "Collins DL"]
curators              ["Esteban O"]
references_and_links  ["https://doi.org/10.1038/s41597-020-0557-9", "https://doi.org/10.12751/g-node.be5e62"]
readme                docs/atlases/CerebrA.md
```

## Atlas descriptions

Each row generates `atlas-<label>_description.json` at the top of the template, the atlas description of BIDS 1.11 (`tfmgr generate atlases`).
The table above gives the field each column fills.
Edit the table, not the description: `tfmgr validate` reports descriptions that do not match it (rule [TF607](../contributing/validation.md#tf607)).

The Python client 26.0 reads them:

```python
>>> from templateflow import api as tflow
>>> tflow.get_atlas_metadata('MNI152NLin2009cSym', 'CerebrA')['Name']
'Cerebrum Atlas (CerebrA)'
```

## Atlas pages

`docs/atlases/<label>.md` summarizes how the atlas was built and what its labels mean, and its row's `readme` points to it.
This website shows it on the template's page, at `/templates/<template>/atlases/<label>/`.

When several templates hold the same atlas, its page may live once in the Archive, in the superdataset's `docs/atlases/<label>.md`.
Templates link to it with a TemplateFlow URI, `tf::docs/atlases/<label>.md` (see [Archive root](archive.md#templateflow-uris)), and this website shows it at `/atlases/<label>/`.
A page there should describe an atlas that two or more templates hold, and one of their pages should link to it (rule [TF808](../contributing/validation.md#tf808), a warning).

## Lookup tables

Every discrete segmentation, and every probabilistic segmentation that holds several classes, has a lookup table: a `.tsv` with the suffix of the image (`_dseg.tsv`, `_probseg.tsv`) that applies to it by inheritance.
A table applies to every image in its directory, or below, whose name has all of the table's entities, so one table usually serves every resolution:

```text
tpl-MNI152NLin2009cSym_atlas-CerebrA_dseg.tsv          the table
tpl-MNI152NLin2009cSym_atlas-CerebrA_res-1_dseg.nii.gz an image it applies to
```

Its columns follow BIDS (rules [TF401](../contributing/validation.md#tf401) to [TF408](../contributing/validation.md#tf408)):

| Column | | Contents |
|---|---|---|
| `index` | required | The value of the label in the image: unique non-negative integers. |
| `name` | required | The name of the label. |
| `abbreviation` | optional | A short name. |
| `color` | optional | A hexadecimal color, `#RRGGBB`. |
| `mapping` | optional | The value of the corresponding BIDS standard label (for example, the tissue classes of a tissue segmentation). |

Other columns are allowed when a JSON sidecar of the table describes them (rule [TF408](../contributing/validation.md#tf408)).

- **4D probabilistic segmentations** (one class per volume) have a `_probseg.tsv` with one row per volume, in volume order (rule [TF407](../contributing/validation.md#tf407)); in the Archive, `index` is the number of the volume, starting at 1.
- **A probabilistic segmentation of a single class** needs no table: its `label` entity names the class (`label-CSF_probseg`).
- **GIFTI label files** (`.label.gii`) carry their label table inside the file.
