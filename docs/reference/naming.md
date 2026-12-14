# Naming

TemplateFlow names files the way [BIDS](https://bids-specification.readthedocs.io/en/v1.11.0/) names derivatives, with a template where BIDS has a subject.
Each template sits in its own directory, `tpl-<label>/`, and the names of its files start with `tpl-<label>`.
This page gives the rules of <!-- tfrules:version -->; `tfmgr validate` reports names that break them (rules [TF1xx](../contributing/validation.md#names-tf1xx)).

## The parts of a name

A name is a list of entities, `<key>-<value>`, joined by underscores, followed by a suffix and an extension:

```text
tpl-<label>[_<key>-<value>]..._<suffix><extension>
```

For example, `tpl-MNI152NLin6Asym_atlas-Schaefer2018_seg-7n_scale-400_res-2_dseg.nii.gz` is a NIfTI image (`.nii.gz`) holding a discrete segmentation (`dseg`) of the template `MNI152NLin6Asym`:

- `atlas-Schaefer2018`: the atlas of Schaefer et al. (2018);
- `seg-7n`: its parcellation into 7 networks;
- `scale-400`: its version with 400 regions;
- `res-2`: on the grid that `template_description.json` lists under `res`, key `2`.

The Python client selects this file with:

```python
from templateflow import api as tflow

tflow.get(
    'MNI152NLin6Asym', atlas='Schaefer2018', segmentation='7n', scale=400,
    resolution=2, suffix='dseg', extension='.nii.gz',
)
```

## Entities

Entities appear in this order, which is the order of BIDS with `from`, `to`, `mode` and `stat` placed before `desc`.
The *query argument* is the argument of `templateflow.api.get()` that selects each entity.

<!-- tfrules:entities -->

Some rules apply to the values:

- **Indices have no leading zeros**: `res-1`, not `res-01` (rule [TF117](../contributing/validation.md#tf117)).
  The Python client 26.0 compares `res`, `cohort` and `inv` values as numbers, so `resolution=1` finds `res-1` and the `res-01` of templates that have not moved to TemplateFlow 2.0.
- **`res` is a key, not a voxel size.**
  `res-2` points to the grid listed under `"res": {"2": ...}` in `template_description.json`, which gives its voxel size, shape and origin.
  Keys often match the voxel size in millimeters, but not always: read the grid.
- **Images need `res`**, and **transforms need `mode`** and `from` or `to` (rule [TF111](../contributing/validation.md#tf111)).
- **`desc`, `seg` and `label` must tell files apart.**
  A file carries them only when another file of the template differs from it in that entity alone (rule [TF118](../contributing/validation.md#tf118), a warning).
- **`cohort`** appears both in the name and in the directory: files of `cohort-2` live in `tpl-<label>/cohort-2/` (rule [TF202](../contributing/validation.md#tf202)).

## Suffixes and extensions

Suffixes are grouped by the kind of file they name; each group lists the extensions its suffixes take.
Every image has a JSON sidecar of the same name (`.json`) when it needs one, and every segmentation a lookup table (`.tsv`, see [Atlases](atlases.md)).

<!-- tfrules:suffixes -->

TemplateFlow adds these pairs to those of BIDS:

<!-- tfrules:more-extensions -->

Templates that have not moved to TemplateFlow 2.0 may also use these pairs, which legacy mode accepts:

<!-- tfrules:legacy-pairs -->

## Other files

A template also holds files whose names are not entities: `template_description.json`, `README.md`, `LICENSE`, `CHANGES`, the atlas descriptions and the folders `docs/` and `scripts/`.
[Metadata](metadata.md) describes them.

## Templates before TemplateFlow 2.0

Templates whose `TemplateFlowVersion` is older than 2.0.0 are checked in legacy mode, where naming problems are warnings.
When a template moves to 2.0, its renamed files are listed in its `.renames.tsv`, and the Python client still finds them by their old names: see [TemplateFlow 2.0](../usage/templateflow-2.md).
