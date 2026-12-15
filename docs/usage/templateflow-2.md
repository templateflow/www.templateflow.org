# TemplateFlow 2.0

TemplateFlow 2.0 is a new version of the rules that templates follow: file names that follow BIDS 1.11, a license and a methods summary for every template, and tables that describe its atlases and cohorts.
Templates move to it one at a time; the page of each template in the [gallery](../templates/index.md) shows which version it follows, and its `CHANGES` file says what changed.

Released clients keep finding files by their old names, and the Python client 26.0 finds them by both.

## What changes

### File names

Names follow the order of entities of BIDS 1.11, and a few names that hid an entity in `desc` now spell it out.
Some examples:

| Before | TemplateFlow 2.0 |
|---|---|
| `tpl-MNI152NLin6Asym_res-01_T1w.nii.gz` | `tpl-MNI152NLin6Asym_res-1_T1w.nii.gz` |
| `tpl-MNI152NLin6Asym_res-02_atlas-Schaefer2018_desc-400Parcels7Networks_dseg.nii.gz` | `tpl-MNI152NLin6Asym_atlas-Schaefer2018_seg-7n_scale-400_res-2_dseg.nii.gz` |
| `tpl-MNI152NLin6Asym_res-02_atlas-HOCPA_desc-th25_dseg.nii.gz` | `tpl-MNI152NLin6Asym_atlas-HOCPA_seg-th25_res-2_dseg.nii.gz` |
| `tpl-MouseIn_res-1_desc-CSF_probseg.nii.gz` | `tpl-MouseIn_res-1_label-CSF_probseg.nii.gz` |
| `tpl-Fischer344_T2w.nii.gz` | `tpl-Fischer344_res-1_T2w.nii.gz` |
| `tpl-NMT31Sym_atlas-CHARM_label-ACC_scale-3_desc-k3.label.gii` | `tpl-NMT31Sym_atlas-CHARM_scale-3_label-ACC_boundary.surf.gii` |

In short:

- **Index values have no leading zeros**: `res-1`, `cohort-2`.
- **Every image has a `res`** that points to its grid in `template_description.json`.
- **Atlas variants are entities**: Schaefer's parcels and networks become `scale` and `seg`, DiFuMo's dimensions and the NMT levels become `scale`, Harvard-Oxford's thresholds become `seg`.
- **Tissue classes are labels**: `label-CSF`, not `desc-CSF`.
- **Suffixes and extensions follow BIDS**: `pet`, not `PET`; boundary meshes are `.surf.gii` meshes.
- **New entities**: `inv` (inversion) and `stat` (the statistic of a statistical map).

[Naming](../reference/naming.md) gives the full rules.

### Metadata

- Every template has a `README.md`, its methods summary, and a `LICENSE` that starts with an SPDX identifier, which `License` in `template_description.json` repeats ([Metadata](../reference/metadata.md), [Licenses](../reference/licenses.md)).
- Atlases are described once, in `tpl-<label>_atlases.tsv`, which generates an `atlas-<label>_description.json` for each ([Atlases](../reference/atlases.md)).
- Cohorts are listed in `tpl-<label>_cohorts.tsv`, and the participants of a template, when known, in `tpl-<label>_participants.tsv`.
- Lookup tables have the BIDS columns (`index`, `name`, `abbreviation`, `color`, `mapping`).
- `template_description.json` says `"BIDSVersion": "1.11.0"` and `"TemplateFlowVersion": "2.0.0"`.

Some images were corrected while their templates moved (for example, intensities that an earlier copy had truncated); each template's `CHANGES` lists them.

### The Archive

The root of the Archive gains `templates.tsv` (one row per template), `renames.tsv` (every renamed or removed file) and a `dataset_description.json` ([Archive root](../reference/archive.md)).

## Old names keep working

Each template lists its renamed and removed files in `.renames.tsv`, and the Archive gathers them in `renames.tsv`:

```text
old_path	new_path
tpl-MouseIn/tpl-MouseIn_res-1_desc-CSF_probseg.nii.gz	tpl-MouseIn/tpl-MouseIn_res-1_label-CSF_probseg.nii.gz
tpl-NKI/template_sample.tsv	n/a
```

A renamed file is still served under its old name, with the content of the new one.
A removed file (`n/a`) is still served with its last content.
On S3, old names are kept.

| | templateflow 25.x and older | templateflow 26.0 |
|---|---|---|
| Python | 3.9 or newer (25.1.2) | 3.13 or newer |
| File names it lists | the old names | the current names (in new home folders) |
| Queries with old names (`desc='CSF'` for a file now named `label-CSF`) | work | work, with a warning that gives the new query |
| Queries with new names | do not find renamed files | work |
| Queries that also match old names of other files (`resolution=2, suffix='T1w'` in MNI152Lin, whose SPM12 T1w was `res-02` and is `res-3` now) | find both files | find the current file only, with a warning that names the other and the query for it |
| Files removed from the Archive (`n/a`) | still served | still served to queries that match no current name, with a warning |
| Files new in 2.0 (atlases and cohorts tables, atlas descriptions, `docs/`) | not listed | listed |

Files that keep their name, such as `README.md`, `template_description.json` or a lookup table, change for every client.

The warning is a `TemplateFlowAliasWarning`, a `FutureWarning`: old names stop working in templateflow **27.0**.

## What to do

**If you use the Python client**, move to templateflow 26.0 (Python 3.13 or newer) and update your queries where it warns.
Home folders created by earlier clients keep the old names until you migrate them once:

```shell
templateflow update --migrate
```

Files you already downloaded move to their new names when their content still matches; older clients that share the folder lose the old names.
See [Python client](client.md).

**If you stay on templateflow 25.x** (Python 3.12 or older), your queries keep working with the old names, but you will not see files that are new in TemplateFlow 2.0.

**If you use DataLad**, the history of each template records the renames: `datalad update --how=merge --follow=parentds -r` brings them in, and `renames.tsv` maps old names to new ones (see [TemplateFlow Archive](archive.md)).

**If your code builds paths by hand** (`tpl-X_res-01_T1w.nii.gz`), query the client instead, or use the new names.

**If you maintain a template**, see [Updating a template](../contributing/updating.md); new templates follow TemplateFlow 2.0 from the start ([Submitting a new template](../contributing/submission.md)).
