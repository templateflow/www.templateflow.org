# Validation rules

`tfmgr validate`, a command of the [TemplateFlow Archive manager](https://github.com/templateflow/python-manager) (tfmanager), checks templates against the rules of TemplateFlow.
This page describes each rule, as <!-- tfrules:version --> applies it.
Every problem the validator reports has a code, such as `TF504`, and its reports link each code to its description below.

## Running the validator

tfmanager needs Python 3.13 or newer, and is installed from its repository:

```shell
pip install "tfmanager[content] @ git+https://github.com/templateflow/python-manager@26.0.0rc16"
```

Then:

```shell
tfmgr validate tpl-MyTemplate                   # a template directory
tfmgr validate --mode strict tpl-MyTemplate     # the rules of TemplateFlow 2.0, whatever its version
tfmgr validate --level content tpl-MyTemplate   # also open the images (needs their data)
tfmgr validate path/to/templateflow             # an Archive checkout: every template, and the root
tfmgr validate --format markdown -o report.md tpl-MyTemplate
```

- **Modes.** `strict` applies the rules of TemplateFlow 2.0.
  `legacy` turns most naming problems into warnings.
  `auto`, the default, checks templates whose `TemplateFlowVersion` is older than 2.0.0 in legacy mode, and the others in strict mode.
- **Levels.** `names` checks file names and the layout; `metadata`, the default, also reads JSON files and tables; `content` also opens the images, which needs their data and `tfmanager[content]` (rules [TF7xx](#image-content-tf7xx)).
- **Formats.** `human` (the default), `json`, `markdown`, and `github` (annotations for GitHub Actions).
- **Exit codes.** 0 when there are no errors, 1 when there are errors, 2 when the validator could not run.

Templates proposed with `tfmgr add` must pass in strict mode at the content level (see [Submitting a new template](submission.md)).

## Severity

- **Errors** must be fixed: a template with errors is not accepted.
- **Warnings** point to likely problems; fix them, or explain them in the pull request.
- **Info** lines are only shown with `--show-info`.

A rule may be milder in legacy mode, for templates that have not moved to TemplateFlow 2.0.

## All rules

<!-- tfrules:rules-index -->

<!-- tfrules:rules -->
