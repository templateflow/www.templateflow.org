# Intake previews

While a new template is under review, a preview of it is published among the [templates under review](https://www.templateflow.org/intake-previews/), with the same pages as the [template gallery](../templates/index.md): its images in the viewer, its atlases, metadata and license, and a summary of what `tfmgr validate --mode strict` reports, the check the intake applies.

For each open proposal (a pull request on [templateflow/templateflow](https://github.com/templateflow/templateflow/pulls) made by `tfmgr add`), the [intake-previews](https://github.com/templateflow/intake-previews) workflow:

1. clones the proposed dataset, without its images, and validates it;
2. downloads the images the viewer needs, checking each against its checksum;
3. builds the pages with the [TemplateFlow gallery](https://github.com/templateflow/gallery).

Submissions are untrusted: nothing from them runs, and a maintainer approves each upload of their files to the previews' own storage, apart from the Archive.
The workflow runs once a day, so a new or updated proposal goes online at the next daily run whose upload a maintainer approves: expect a day or two.
A template's preview is at `https://www.templateflow.org/intake-previews/templates/<label>/`.
