
If you use _TemplateFlow_ in your research, please cite our paper:

!!! important "Please cite _TemplateFlow_ if you use it in your research!"

    Ciric R, Thompson WH, Lorenz R, Goncalves M, MacNicol EE, Markiewicz CJ, Halchenko YO, Ghosh SS, Gorgolewski KJ, Poldrack RA, Esteban O.
    TemplateFlow: FAIR-sharing of multi-scale, multi-species brain models.
    _Nature Methods_ 19, 1568-1571 (2022). doi:[10.1038/s41592-022-01681-2](https://doi.org/10.1038/s41592-022-01681-2) ([OA preprint](https://doi.org/10.1101/2021.02.10.430678))

## Cite the original references of the templates and atlases you use

The authors of each template and atlas must be credited:

- **Templates**: the `ReferencesAndLinks` of the template's `template_description.json`, and its `RRID` when it has one (report it in your methods).
  `HowToAcknowledge`, when present, says what else the authors ask for.
- **Atlases**: the `references_and_links` of the atlas's row in the template's atlases table, also in its `atlas-<label>_description.json` (see [Atlases](../reference/atlases.md)).

Each template's page in the [gallery](../templates/index.md) lists its publications, with their BibTeX, and each atlas page lists the atlas's references.
The Python client gives a template's references, optionally as BibTeX:

```python
>>> from templateflow import api as tflow
>>> tflow.get_citations('MNI152NLin2009cSym', bibtex=True)
```
