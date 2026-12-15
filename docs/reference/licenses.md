# Licenses

Every template, and every part of a template that comes under other terms, names its license with an [SPDX license expression](https://spdx.github.io/spdx-spec/v2.3/SPDX-license-expressions/): an identifier from the [SPDX License List](https://spdx.org/licenses/) (`CC-BY-4.0`), or `LicenseRef-<Name>` for terms the list does not have, combined with `AND`, `OR` and `WITH` when needed.
`tfmgr validate` checks them (rules [TF5xx](../contributing/validation.md#licenses-tf5xx)).

## The template's license

- `License` in `template_description.json` gives the template's expression (rules [TF501](../contributing/validation.md#tf501) to [TF503](../contributing/validation.md#tf503)).
- `LICENSE` holds its text, after a first line that repeats the expression (rules [TF504](../contributing/validation.md#tf504) and [TF505](../contributing/validation.md#tf505)):

    ```text
    SPDX-License-Identifier: CC0-1.0
    ```

Use the identifier of the SPDX List when the terms are exactly those of a listed license.
When they are not, as with the notice the MNI templates carry, name them `LicenseRef-<Name>` (`LicenseRef-HPND-MNI`) and copy the terms verbatim into `LICENSE`.

## Parts under other terms

Atlases and other files may come under other terms than the template:

- **Atlases**: the `license` column of the [atlases table](atlases.md#the-atlases-table).
- **Other files**: `License` in their JSON sidecar, which applies to every file the sidecar applies to.

Each license that parts use, besides those of the template's `License`, needs its text (rule [TF506](../contributing/validation.md#tf506)):

- texts of `LicenseRef-` licenses, and of listed licenses whose text names its copyright holder (such as `MIT` or `BSD-3-Clause`), go in the template, as `docs/licenses/<id>.txt`;
- texts of the other licenses of the SPDX List (such as `CC-BY-4.0` or `CC0-1.0`) are held once, by the Archive, in the superdataset's `docs/licenses/<id>.txt` (rule [TF805](../contributing/validation.md#tf805)), and pages link to them as `tf::docs/licenses/<id>.txt`.

For example, `tpl-NMT31Sym` is `CC0-1.0`, and so are its atlases CHARM and SARM; its atlas D99 comes under the terms of its authors, `LicenseRef-D99`, whose text is `tpl-NMT31Sym/docs/licenses/LicenseRef-D99.txt`.

## Licenses TemplateFlow does not take

Software licenses (GPL, LGPL, AGPL) do not fit image data, and TemplateFlow does not redistribute data under them (rule [TF508](../contributing/validation.md#tf508)).

## On this website

Each template's page shows its license and the licenses of its parts, with their texts.
The texts the Archive holds have their own pages under `/licenses/<id>/`, for example [CC0-1.0](../licenses/CC0-1.0/index.md).
