
!!! info "Who is this tutorial for?"

	First, this is intended for those wishing to add templates to TemplateFlow. Second, this is for people who want to add a template directory that does not already exists. TemplateFlow consists of multiple templates sorted by the space the template is in. This tutorial tells you how to add a new template space.

	If you want to fix, improve or extend an existing template, please refer to [Updating a template](updating.md).

	This tutorial assumes you have read and understood the [contributing guidelines](guidelines.md).

## Overview: Submission pipeline and the _TemplateFlow Manager_ tool

| ![Manager](../assets/templateflow_fig-manager.png) |
|:--:| 
| To contribute a new template to _TemplateFlow_, members of the community first organise template resources to conform to the BIDS-like _TemplateFlow_ structure. Next, the _TemplateFlow Manager_ tool (`tfmgr`) uploads the data to [GIN](https://gin.g-node.org) (the G-Node Infrastructure), publishes the template's DataLad dataset on GitHub, and opens a new pull request proposing the addition of the new template. A subsequent peer-review process ensures that all data are conformant with the _TemplateFlow_ standard. Finally, _TemplateFlow_ curators conclude the peer-review process with the merge of the pull request, thereby adding the template into the _TemplateFlow Archive_. The figure shows a pull request of 2019, which added the template as a submodule: today, `tfmgr add` proposes a file `tpl-<ID>.toml`, which names your GitHub account, to the `tpl-intake` branch of the Archive. |

## Step 1: Organize your template tree

Put every file of the template in a folder named `tpl-<ID>/`, where `<ID>` is the template's identifier, as the [Reference](../reference/naming.md) pages describe:

- file names follow [Naming](../reference/naming.md);
- `template_description.json`, `README.md` (the methods summary) and `LICENSE` follow [Metadata](../reference/metadata.md) and [Licenses](../reference/licenses.md);
- atlases have a row in `tpl-<ID>_atlases.tsv` and a lookup table for each segmentation ([Atlases](../reference/atlases.md)).

!!! info "Examples"

    Please check the formatting of existing templates in the [template gallery](../templates/index.md)

## Step 2: Install the *TemplateFlow Manager*

The manager needs Python 3.13 or newer, [DataLad](https://www.datalad.org) (with git-annex) and the [GitHub CLI](https://cli.github.com) (`gh`).
It is installed from its repository:

```Shell
pip install "tfmanager[add] @ git+https://github.com/templateflow/python-manager@26.0.0rc16"
```

Once the manager is installed, you should be able to print out its version:

```Shell
$ tfmgr --version
TF Archive manager <version>
```

Then check your template against the rules it will have to pass, and fix what the validator reports (each report links to the description of its rule in [Validation rules](validation.md)):

```Shell
$ tfmgr validate --mode strict --level content tpl-<ID>
$ tfmgr sanitize --check tpl-<ID>   # problems of the images that tfmgr can fix
```

## Step 3: Prepare your credentials for authentication

**On GIN**: The data of your template are stored on [GIN](https://gin.g-node.org), a free research data platform, from which TemplateFlow's reviewers and tools retrieve them.

1. [Create a GIN account](https://gin.g-node.org/user/sign_up), if you do not have one.
2. Add your SSH public key in [*Settings > SSH Keys*](https://gin.g-node.org/user/settings/ssh): `tfmgr` uploads the data over SSH.
3. Create an access token in [*Settings > Applications*](https://gin.g-node.org/user/settings/applications): `tfmgr` uses it to create the repository holding your template.

**On GitHub**: Then, you also want to generate a PAT to authenticate against GitHub.
If you are unsure of how to properly create one, please follow the [official guidelines](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens), in particular, it is likely easier to avoid permissions problems if you take the [classic tokens route](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens#creating-a-personal-access-token-classic).
The permissions summary before finally creating the PAT should look as follows:

| ![GH PAT permissions](../assets/gh-pat-permissions.png) |
|:--:| 
| For the *TemplateFlow Manager* to work, the PAT must have associated a number of permissions. |

!!! danger "Make sure you store both tokens safely and that you will be able to retrieve them later"

**At this point, you can set up your credentials**

```Shell
$ export GIN_TOKEN='<copy and paste your GIN access token here>'
$ export GITHUB_USER='<your GitHub handle>'  # For instance, 'oesteban'
$ export GITHUB_TOKEN='<copy and paste your GitHub PAT here>'
```

## Step 4: Add your template with `tfmgr add`

```Shell
# Assuming the template is at the current directory, under tpl-<ID>/
$ tfmgr add <ID>
```

`tfmgr add`:

1. stops if `README.md` is missing, and asks for the metadata that `template_description.json` misses, including its license as an SPDX identifier (it writes the `LICENSE` of `CC0-1.0` and `CC-BY-4.0` when the folder has none);
2. copies the template into a DataLad dataset, without changing your files (`--fix` and `--fix-unsafe` apply the fixes of `tfmgr sanitize` to the copies), and writes the generated files (atlas descriptions, cohorts table);
3. checks it with `tfmgr validate --mode strict --level content`: errors stop it here, before anything is uploaded;
4. uploads the data to GIN, publishes the dataset on your GitHub account, and opens a pull request that proposes it to the Archive.

Each step is recorded, so a run that fails resumes where it stopped (`--restart` starts again).

## Finished: The peer-review process is now initiated

Once `tfmgr add` has concluded successfully, you'll be provided with a URL that points to a newly created PR against the templateflow superdataset.
That means your PR will now be listed at the [`templateflow/templateflow` repo](https://github.com/templateflow/templateflow/pulls).
Within a day or two, a preview of your template (its images, atlases, metadata and license, in the same pages as the [template gallery](../templates/index.md)) appears among the [templates under review](https://www.templateflow.org/intake-previews/), with what the validator reports (see [Intake previews](previews.md)).
Now, the [*TemplateFlow* maintainers](https://github.com/orgs/templateflow/teams/maintainers) will carry out *editorial management* of your proposed template and have it peer-reviewed before it is finally *merged* into *TemplateFlow*.

## Moving a submission from OSF to GIN

Until 2026, `tfmgr` stored the data of new templates on OSF, which no longer accepts uploads: TemplateFlow now reads submissions from GIN only.
If your submission's data are on OSF, please move them to GIN with [DataLad](https://www.datalad.org) (with a GIN account, SSH key and access token as in [Step 3](#step-3-prepare-your-credentials-for-authentication)):

```Shell
$ pip install datalad-osf  # only needed to retrieve the data from OSF
$ datalad clone https://github.com/<your GitHub handle>/tpl-<ID>
$ cd tpl-<ID>
$ datalad get .  # retrieve the data
$ datalad create-sibling-gin tpl-<ID> -s gin --access-protocol https-ssh
$ datalad push --to gin  # upload the data to GIN
$ datalad siblings configure -s gin --as-common-datasrc gin-src
$ datalad push --to gin
$ datalad push --to origin  # record GIN in the dataset on GitHub
```

The preview of your template is updated at the next daily build after the data are found on GIN.

<!-- The screencast is outdated
## Wrapping up

This screencast summarizes the three-step process above:

<script id="asciicast-331256" src="https://asciinema.org/a/331256.js" async data-autoplay="true" data-speed="4" data-theme="tango"></script>
-->
