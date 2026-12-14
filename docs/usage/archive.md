The _TemplateFlow Archive_ holds every template, with its images, atlases, metadata and history.
Most people use it through the [Python client](client.md), which downloads each file the first time it is needed.
This page describes the other ways in: plain downloads from S3, and [DataLad][datalad], which keeps the whole Archive under version control.

## What the Archive holds

Each template is a directory, `tpl-<label>/`, whose files are named as [Naming](../reference/naming.md) describes and documented as [Metadata](../reference/metadata.md) describes.
The root of the Archive adds a few files about all templates ([Archive root](../reference/archive.md)).

| ![Data Types](../assets/templateflow-datatypes.png) |
|:--:|
| **Kinds of files in the _TemplateFlow Archive_.** The figure predates TemplateFlow 2.0, which adds surfaces (GIFTI), a `README.md` for every template, the atlases and cohorts tables, and pages under `docs/`. |

## Downloading files from S3

The public S3 bucket `templateflow` serves every file of the Archive by its path, with no account needed:

```bash
$ curl -O https://templateflow.s3.amazonaws.com/tpl-MNI305/tpl-MNI305_res-1_T1w.nii.gz
```

With the [AWS CLI][awscli], list the files of a template:

```bash
$ aws s3 ls --no-sign-request s3://templateflow/tpl-MNI305/
```

The listing includes the old names of renamed files, which the bucket keeps serving (see [TemplateFlow 2.0](templateflow-2.md)); `.renames.tsv` tells them apart.
The bucket also keeps earlier versions of each file (see [Earlier versions](versions.md)).

## Accessing the Archive with DataLad

The Archive is a DataLad dataset, the _superdataset_, maintained on [GitHub][superdataset], whose subdatasets are the templates.
With a working installation of DataLad, clone it:

```bash
$ datalad clone https://github.com/templateflow/templateflow.git
$ cd templateflow
```

The clone has the root files and one empty folder per template.
Install a template, which brings its metadata and text files, and then get the images you need:

```bash
$ datalad get -n tpl-MNI305                                      # the template, without its images
$ datalad get tpl-MNI305/tpl-MNI305_res-1_desc-brain_mask.nii.gz  # one image
$ datalad get tpl-MNI305                                         # every image of the template
```

DataLad downloads the images from _TemplateFlow_'s copy of each template on [G-Node GIN][gin] or from S3, neither of which needs an account.
To follow later changes of the Archive, update the clone and the templates you installed:

```bash
$ datalad update --how=merge --follow=parentds -r
```

To retrieve an earlier version of a file, see [Earlier versions](versions.md).

[datalad]: https://www.datalad.org "DataLad"
[superdataset]: https://github.com/templateflow/templateflow "TemplateFlow superdataset"
[gin]: https://gin.g-node.org/templateflow "TemplateFlow on G-Node GIN"
[awscli]: https://aws.amazon.com/cli/ "AWS Command Line Interface"
