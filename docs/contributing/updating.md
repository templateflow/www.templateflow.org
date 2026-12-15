# Updating a template

Each template of the Archive is a DataLad dataset with its own repository, `templateflow/tpl-<label>` on GitHub.
Changes to a template are pull requests on that repository; when one is merged, the template is published to the Archive.

## Proposing a change

**Text files** (`README.md`, `template_description.json`, tables, JSON sidecars, `docs/`): open a pull request on `templateflow/tpl-<label>`, with a line in `CHANGES` that says what changed and why.

**Images** (new, corrected or removed): open an issue on `templateflow/tpl-<label>` that links to the files and says where they come from (the authors' release, a paper, a script).
A maintainer adds them in a pull request: the Archive only publishes image data that TemplateFlow holds.

In both cases, say why the change is right: a link to the authors' release or a publication, a script that reproduces the files, or a comparison with the files they replace.

## What maintainers do

1. **Clone the template** and create a branch:

    ```shell
    $ datalad clone https://github.com/templateflow/tpl-<label>.git
    $ cd tpl-<label>
    $ git switch -c fix/<topic>
    ```

2. **Make the change.**
   New or changed images go into the annex (`datalad save`), and their content is uploaded to TemplateFlow's copy of the template on GIN before the pull request is merged, so that the publication can find it.
   Scripts that produce files go in `scripts/`.

3. **Record renamed and removed files** in `.renames.tsv`, at the root of the template, which keeps every row ever written:

    ```text
    old_path	new_path
    tpl-X_res-1_desc-old_mask.nii.gz	tpl-X_res-1_desc-new_mask.nii.gz
    tpl-X_res-1_desc-unused_mask.nii.gz	n/a
    ```

    A renamed file keeps being served under its old name, with its new content; a removed file (`n/a`) keeps being served with its last content.
    `purge` instead of a new path removes the old file from S3 too, which breaks released clients that know its name: keep it for files that must not be served.
    Files changed in place keep their name, and change for every client.
    Every file that leaves the template needs a row: otherwise, its publication stops.

4. **Write the generated files and check the template**:

    ```shell
    $ tfmgr generate all .
    $ tfmgr validate --mode strict --level content .
    ```

    Run them from a checkout whose folder is named `tpl-<label>`: the validator recognizes templates by that name.

5. **Add a line to `CHANGES`**, push the branch, and open the pull request.

When the pull request is merged, the template's workflow publishes it: it syncs the template with GIN, uploads its files to S3 (and keeps serving the old names of `.renames.tsv`), points the Archive at the new commit, and copies the template's rows into the Archive's `renames.tsv`.
The Archive then rebuilds the skeletons of the Python client and validates every template.
