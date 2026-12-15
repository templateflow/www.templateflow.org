The Python client brings the _TemplateFlow Archive_ into Python code, notebooks and the command line.
It downloads each file the first time a query asks for it, and keeps it in a local folder for later.
This page is an overview; the [client's documentation][docs] describes every function and setting.

## Installation

The client 26.0 needs Python 3.13 or newer:

```bash
$ python -m pip install templateflow
```

A new home folder starts with the file names the Archive had when the client was released.
`templateflow update` brings in the names of templates that changed since:

```bash
$ templateflow update
```

On Python 3.9 to 3.12, pip installs templateflow 25.x, which keeps working with the names that files had before TemplateFlow 2.0 (see [TemplateFlow 2.0](templateflow-2.md)).

## Getting files

```python
>>> from templateflow import api as tflow
>>> tflow.get('MNI152NLin6Asym', desc=None, resolution=1, suffix='T1w', extension='.nii.gz')
PosixPath('/home/me/.cache/templateflow/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-1_T1w.nii.gz')
```

`get()` returns the path of the file that matches the query, or a list when several do.
`desc=None` asks for files without a `desc` entity.
The arguments are the *query arguments* of [Naming](../reference/naming.md#entities); `ls()` lists the matching files without downloading them.
Other functions read metadata:

- `get_metadata(template)`: the template's `template_description.json`;
- `get_atlas_metadata(template, atlas)`: the description of one of its atlases (new in 26.0);
- `get_citations(template, bibtex=False)`: its `ReferencesAndLinks`, optionally as BibTeX;
- `templates()`: the identifiers of every template.

The `templateflow` command does the same from a terminal:

```bash
$ templateflow ls MNI152NLin6Asym --suffix T1w
$ templateflow get MNI152NLin6Asym --resolution 1 --desc brain --suffix T1w --extension .nii.gz
```

| ![Client](../assets/templateflow_fig-client.png) |
|:--:|
| **Example usage of the Python client**. After importing the API, the user submits a query for the T1-weighted FSL version of the MNI template at 1 mm resolution. The client first filters through the archive, identifies any files that match the query, and finds their counterparts in cloud storage. It then downloads the requested files and returns their paths in the local _TemplateFlow_ installation directory. Future queries for the same resource can be completed without any re-downloading. The figure shows the name the file had before _TemplateFlow_ 2.0, `tpl-MNI152NLin6Asym_res-01_T1w.nii.gz`. |

## The home folder

The client keeps its copy of the Archive in a *home folder*: by default, `~/.cache/templateflow` on Linux (`$XDG_CACHE_HOME/templateflow` when that is set) and `~/Library/Caches/templateflow` on macOS.
Set `TEMPLATEFLOW_HOME` to use another folder, where you can read and write:

```bash
$ export TEMPLATEFLOW_HOME=/var/local/templateflow
```

The home folder holds every file name of the Archive from the start; files are empty until a query downloads them.
`templateflow config` shows the settings and the layout of the home folder, and `templateflow update` brings it up to date with the Archive.

By default, the client downloads from the Archive's S3 bucket.
With `TEMPLATEFLOW_USE_DATALAD=on`, it manages the home folder with [DataLad][datalad] instead.

!!! caution "Computers without Internet access"
    On computers isolated from the Internet (as compute nodes of many clusters are), fetch every template you need beforehand, from a computer that has access and shares the home folder.
    [_fMRIPrep_'s FAQ][fmriprep_offline] shows how.

!!! tip "_TemplateFlow_ and containers"
    In Singularity and Apptainer containers, the default home folder is often not writable:
    set `TEMPLATEFLOW_HOME` to a folder you can write, and make it available inside the container.

## What changes in 26.0

The client 26.0 reads the names of TemplateFlow 2.0:

- **New home folders** list the current names.
  **Folders created by earlier clients** keep the old names until you migrate them, once: `templateflow update --migrate`.
- **Old names keep working**: a query that matches no current name finds files by the names TemplateFlow no longer uses, with a `TemplateFlowAliasWarning` (a `FutureWarning`) that gives the query to use instead.
  A query that matches current names returns only those files; when old names of other files match it too, the warning lists them with the query that finds each one now.
  Old names stop working in templateflow 27.0.
- **New entities**: `inversion` (`inv-`) and `stat` (`stat-`); `label` accepts `+`, and `scale` accepts letters.
- **New `get_atlas_metadata()`**.

[TemplateFlow 2.0](templateflow-2.md) explains what changed in the Archive, and the [changelog][changes] lists every change of the client.

## Frequently asked questions

### How do I use a custom (study or population specific) template?

Organize it as [Naming](../reference/naming.md) and [Metadata](../reference/metadata.md) describe, in a folder `tpl-<label>/`, and copy that folder into the home folder.
Include every resolution and file that the tools you run will ask for.
Updates of the client keep files that hold data, and remove only the empty files of names the Archive no longer lists.

### How do I get an earlier version of a file?

The client always downloads the current version of a file.
Earlier versions remain on S3 and in the template's DataLad dataset: see [Earlier versions](versions.md).

### Why am I getting zero-sized NIfTI files?

(From [templateflow/tpl-MNI152NLin2009cAsym#7][faq_zerosize_1].)
The home folder lists every file of the Archive as an empty file until a query downloads it.
Opening such a file directly, with a viewer for instance, finds nothing.
Ask the client for the file instead, which downloads it the first time:

```bash
$ mango $(python -c "from templateflow.api import get; \
    print(get('MNI152NLin6Asym', resolution=1, desc=None, suffix='T1w', extension='.nii.gz'))")
```

In DataLad mode, a file not yet downloaded is a broken link instead of an empty file.

## Documentation for developers

The client is meant to be built into neuroimaging workflows such as [_fMRIPrep_][fmriprep] and [_MRIQC_][mriqc].
Its [documentation][docs] describes its API, its settings and its command line.

[datalad]: https://www.datalad.org "DataLad"
[fmriprep]: https://fmriprep.org "fMRIPrep"
[mriqc]: https://mriqc.readthedocs.io "MRIQC"
[docs]: https://www.templateflow.org/python-client/ "TemplateFlow Python client documentation"
[changes]: https://www.templateflow.org/python-client/master/changes.html "Changes of the Python client"
[fmriprep_offline]: https://fmriprep.org/en/stable/faq.html#how-do-you-use-templateflow-in-the-absence-of-access-to-the-internet "TemplateFlow without Internet access"
[faq_zerosize_1]: https://github.com/templateflow/tpl-MNI152NLin2009cAsym/issues/7 "Zerosize Issue"
