_TemplateFlow_ templates change over time: a lookup table gets corrected, or an image is
exported again from its upstream source.
The [Python client](client.md) always downloads the current version of a file.
Earlier versions remain available in two places:

- the _TemplateFlow_ S3 bucket, which has kept every version of every file uploaded since
  March 2019;
- the template's [DataLad][datalad] dataset, whose history records every version of every file.

The examples below retrieve the `tpl-MNI152NLin2009cSym_res-1_T1w.nii.gz` that _TemplateFlow_
served until December 7, 2026, when the image was replaced with the MNI's original intensities.
The template's `CHANGES` file says when and why its files changed.

## From S3

List the versions of a file, newest first, with the [AWS CLI][awscli] (no account is needed):

``` bash
$ aws s3api list-object-versions --no-sign-request --bucket templateflow \
    --prefix tpl-MNI152NLin2009cSym/tpl-MNI152NLin2009cSym_res-1_T1w.nii.gz \
    --query 'Versions[].[LastModified,VersionId,ETag]' --output text
2026-12-07T20:03:22.000Z  kn7T2nlPPlZovYvcFHvP68SSt7b4A8an  "3e77a3f0e48abba00b40b36499752b7d"
2022-01-05T12:22:14.000Z  UoYMq8MqROIRFhMTSZyuMQK7c6QNJP0h  "c5cc2a133f89810e5e9aac4213b667c0"
2020-04-07T17:18:45.000Z  Fln17aBpZQjOQkpeCwjV3ns3HyDoC3zf  "c5cc2a133f89810e5e9aac4213b667c0"
```

Without the AWS CLI, the same list is served as XML at
`https://templateflow.s3.amazonaws.com/?versions&prefix=` followed by the path of the file.

The ETag is the MD5 checksum of the file (for files uploaded in one piece, which is nearly all
of them), so versions with the same ETag hold the same content: the 2020 and 2022 versions
above are the same image, uploaded twice.

Download a version by its ID:

``` bash
$ curl -o tpl-MNI152NLin2009cSym_res-1_T1w.nii.gz \
    "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cSym/tpl-MNI152NLin2009cSym_res-1_T1w.nii.gz?versionId=UoYMq8MqROIRFhMTSZyuMQK7c6QNJP0h"
```

## With DataLad

Clone the template, find the commit that has the version you need, check that commit out,
and get the file:

``` bash
$ datalad clone https://github.com/templateflow/tpl-MNI152NLin2009cSym.git
$ cd tpl-MNI152NLin2009cSym
$ git log --oneline -- tpl-MNI152NLin2009cSym_res-1_T1w.nii.gz
9965887 fix: store the T1w, T2w and PD as the MNI's values
39469db Add template files and CerebrA atlast to tpl-MNI152NLin2009cSym
$ git checkout 39469db
$ datalad get tpl-MNI152NLin2009cSym_res-1_T1w.nii.gz
$ cp -L tpl-MNI152NLin2009cSym_res-1_T1w.nii.gz ~/T1w-before-2026-12-07.nii.gz
$ git switch -
```

Copy the file before `git switch -` returns the dataset to the current version.
DataLad downloads it from _TemplateFlow_'s copy of the template on G-Node GIN
(<https://gin.g-node.org/templateflow/tpl-MNI152NLin2009cSym>), which needs no account.

!!! tip "Which S3 version matches a commit?"
    An annexed file's key ends with its MD5 checksum, the same as the S3 ETag:

        :::bash
        $ git show 39469db:tpl-MNI152NLin2009cSym_res-1_T1w.nii.gz
        .git/annex/objects/61/gW/MD5E-s4589929--c5cc2a133f89810e5e9aac4213b667c0.nii.gz/MD5E-s4589929--c5cc2a133f89810e5e9aac4213b667c0.nii.gz

## Renamed and removed files

_TemplateFlow_ 2.0 renamed many files, and removed a few.
Versions from before a rename are stored under the old name, on S3 and in the dataset's
history.
The Archive's [`renames.tsv`][renames] gives the old name of every renamed file (see
[Archive root](../reference/archive.md#renamestsv)).
A row whose new path is `n/a` marks a name the Archive no longer lists (a file removed, or
renamed and changed): S3 keeps serving its last version under that name.
A row whose new path is `purge` marks a file removed from S3 too.

[datalad]: https://datalad.org "DataLad"
[awscli]: https://aws.amazon.com/cli/ "AWS Command Line Interface"
[renames]: https://github.com/templateflow/templateflow/blob/master/renames.tsv "renames.tsv"
