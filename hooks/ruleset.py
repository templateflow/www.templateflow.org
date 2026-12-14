"""Render TemplateFlow's rule set into the documentation (an MkDocs hook).

The rule set is data shipped with tfmanager (``tfmanager/schema/``), read here through
``tfmanager.ruleset.load_ruleset()``, so these pages describe the rules that
``tfmgr validate`` applies. A page asks for a table with a marker, an HTML comment such as
``<!-- tfrules:entities -->``, which this hook replaces with Markdown. Unknown markers stop
the build.

The hook also publishes the JSON Schema of ``template_description.json`` at its ``$id``
(``/schema/template_description.schema.json``).
"""

from __future__ import annotations

import json
import re
from importlib.metadata import version

import yaml
from mkdocs.exceptions import PluginError
from mkdocs.structure.files import File
from tfmanager import generate
from tfmanager.ruleset import SCHEMA_DIR, load_ruleset

MARKER = re.compile(r'<!--\s*tfrules:(?P<name>[a-z-]+)\s*-->')
SCHEMA_PATH = 'schema/template_description.schema.json'

#: Rule ranges (from the header of tfmanager/schema/rules.yaml)
RANGES = {
    '1': 'Names',
    '2': 'Layout',
    '3': 'Metadata',
    '4': 'Lookup tables',
    '5': 'Licenses',
    '6': 'Atlases',
    '7': 'Image content',
    '8': 'Archive',
}

#: Words for the value formats of entities (tfmanager.ruleset.FORMATS)
FORMATS = {
    'index': 'index: a non-negative integer without leading zeros (`1`, `10`)',
    'label': 'label: letters, digits and `+`',
}


CODE = re.compile(r'(`+)(.+?)\1')


def _text(text: str) -> str:
    """Rule-set prose as Markdown: ``<`` and ``>`` outside code spans are escaped."""
    out, last = [], 0
    for match in CODE.finditer(text):
        out.append(text[last : match.start()].replace('<', '&lt;').replace('>', '&gt;'))
        out.append(match.group(0))
        last = match.end()
    out.append(text[last:].replace('<', '&lt;').replace('>', '&gt;'))
    return ''.join(out)


def _cell(text: str) -> str:
    return _text(str(text)).replace('|', '\\|').replace('\n', ' ')


def _table(header: list[str], rows: list[list[str]]) -> str:
    lines = ['| ' + ' | '.join(header) + ' |', '|' + '---|' * len(header)]
    lines += ['| ' + ' | '.join(_cell(c) for c in row) + ' |' for row in rows]
    return '\n'.join(lines)


#: Words for the patterns of entities that have their own (shown as is when not listed)
PATTERNS = {
    '^[A-Za-z0-9]+$': 'letters and digits (the template identifier)',
    '^[0-9]+k?$': 'digits, optionally followed by `k` (`32k`)',
    '^[A-Za-z0-9]+(\\+[0-9]+)?$': 'a template identifier, optionally with `+<cohort>`',
}


def _value(entity) -> str:
    if entity.enum:
        return ' or '.join(f'`{v}`' for v in entity.enum)
    if entity.format:
        return FORMATS[entity.format]
    return PATTERNS.get(entity.value_pattern, f'`{entity.value_pattern}`')


def _version() -> str:
    rs = load_ruleset()
    return (
        f'TemplateFlow {rs.version}, as checked by tfmanager {version("tfmanager")} '
        f'(BIDS {rs.bids_version})'
    )


def _entities() -> str:
    rs = load_ruleset()
    rows = [
        [
            str(i),
            f'`{key}-`',
            rs.entities[key].name,
            f'`{rs.entities[key].query}`',
            _value(rs.entities[key]),
        ]
        for i, key in enumerate(rs.order, start=1)
    ]
    return _table(['Order', 'Entity', 'Name', 'Query argument', 'Value'], rows)


def _suffix_spec() -> dict:
    """suffixes.yaml as shipped (group descriptions and extensions are not in the RuleSet)."""
    return yaml.safe_load((SCHEMA_DIR / 'suffixes.yaml').read_text())


def _suffixes() -> str:
    rs = load_ruleset()
    bids = rs.bids.get('objects', {}).get('suffixes', {})
    out = []
    for group, spec in _suffix_spec()['groups'].items():
        title = group.replace('_', ' ').capitalize()
        exts = ', '.join(f'`{e}`' for e in spec['extensions'])
        out.append(f'**{title}** ({exts}): {spec["description"]}\n')
        items = spec['suffixes']
        if isinstance(items, list):
            items = dict.fromkeys(items)
        rows = []
        for suffix, text in items.items():
            text = text or bids.get(suffix, {}).get('display_name', '')
            extra = [e for e in rs.suffixes[suffix]['extensions'] if e not in spec['extensions']]
            if extra:
                text += ' (also ' + ', '.join(f'`{e}`' for e in extra) + ')'
            rows.append([f'`{suffix}`', text])
        out.append(_table(['Suffix', 'Description'], rows))
    return '\n\n'.join(out)


def _more_extensions() -> str:
    items = _suffix_spec().get('more_extensions', [])
    return '\n'.join(
        f'- `{item["suffix"]}` with `{item["extension"]}`: {item.get("description", "")}'
        for item in items
    )


def _legacy_pairs() -> str:
    pairs = sorted(load_ruleset().legacy_pairs)
    return '\n'.join(f'- `{suffix}` with `{ext}`' for suffix, ext in pairs)


def _layout() -> str:
    files = load_ruleset().files
    rows = [[f'`{name}`', text] for name, text in files['root_files'].items()]
    rows += [[f'`{pattern}`', text] for pattern, text in files.get('root_patterns', {}).items()]
    out = [
        '**Files at the top of `tpl-<label>/`**, besides the BIDS-like `tpl-<label>_*` files\n',
        _table(['File', 'Description'], rows),
    ]
    rows = [
        [f'`{pattern}`', spec['description'], f'`{spec["files"]}`']
        for pattern, spec in files['directories'].items()
    ]
    out += [
        '\n**Directories** (by the regular expression of their path)\n',
        _table(['Directory', 'Contents', 'File names'], rows),
    ]
    kinds = {'volume': 'Images (`.nii.gz`, `.nii`)', 'xfm': 'Transforms (`xfm`)'}
    required = files.get('required', {})
    if required:
        out.append(
            '\n**Required entities:** '
            + '; '.join(
                f'{kinds.get(kind, kind)} need {", ".join(f"`{e}-`" for e in ents)}'
                for kind, ents in required.items()
            )
            + '.'
        )
    return '\n'.join(out)


#: Words for the definitions of the schema (``$defs``)
DEFS = {
    'person': 'name (`Family I`)',
    'species': 'species name',
    'triplet': '3 numbers',
    'grid': 'grid',
    'cohort': 'cohort',
}


def _type(spec) -> str:
    if not isinstance(spec, dict):
        return ''
    if '$ref' in spec:
        name = spec['$ref'].rsplit('/', 1)[-1]
        return DEFS.get(name, name)
    if 'oneOf' in spec:
        return ' or '.join(_type(s) for s in spec['oneOf'])
    if 'enum' in spec:
        return 'one of ' + ', '.join(f'`{v}`' for v in spec['enum'])
    kind = spec.get('type', '')
    if kind == 'array' and 'items' in spec:
        count = spec.get('minItems')
        if count is not None and count == spec.get('maxItems'):
            return f'{count} {_type(spec["items"])}s'
        return f'array of {_type(spec["items"])}'
    if kind == 'object' and isinstance(spec.get('additionalProperties'), dict):
        inner = _type(spec['additionalProperties'])
        return f'object of {"grid fields" if inner == "object" else inner}'
    return kind if isinstance(kind, str) else ' or '.join(kind)


def _field_text(name: str, prop: dict) -> str:
    """The schema's description; else the current value of version fields, else BIDS'."""
    if prop.get('description'):
        return prop['description']
    rs = load_ruleset()
    if name == 'BIDSVersion':
        return f'Version of BIDS the template follows: `{rs.bids_version}`.'
    if name == 'TemplateFlowVersion':
        return f'Version of the TemplateFlow rules the template follows: `{rs.version}`.'
    return rs.bids.get('objects', {}).get('metadata', {}).get(name, {}).get('description', '')


def _fields(spec: dict) -> str:
    required = set(spec.get('required', []))
    rows = [
        [f'`{name}`', 'required' if name in required else '', _type(prop), _field_text(name, prop)]
        for name, prop in spec['properties'].items()
    ]
    return _table(['Field', '', 'Type', 'Description'], rows)


def _description() -> str:
    schema = load_ruleset().description_schema
    out = [_fields(schema)]
    defs = schema.get('$defs', {})
    titles = {
        'grid': 'Each grid of `res`',
        'cohort': 'Each cohort of `cohort`',
    }
    for name, title in titles.items():
        out.append(f'\n**{title}**\n')
        out.append(_fields(defs[name]))
    return '\n'.join(out)


def _atlas_columns() -> str:
    rows = [
        [
            f'`{column}`',
            need,
            f'`{generate.ATLAS_FIELDS[column]}`' if column in generate.ATLAS_FIELDS else '',
        ]
        for column, need in generate.ATLAS_COLUMNS.items()
    ]
    return _table(['Column', '', 'Field of the atlas description'], rows)


def _cohort_columns() -> str:
    rows = [
        [f'`{column}`', generate.COHORT_SIDECAR.get(column, {}).get('Description', '')]
        for column in generate.COHORT_COLUMNS
    ]
    return _table(['Column', 'Description'], rows)


def _template_columns() -> str:
    return ', '.join(f'`{c}`' for c in generate.TEMPLATE_COLUMNS)


def _severity(rule) -> str:
    if rule.severity == rule.legacy:
        return f'{rule.severity}'
    return f'{rule.severity}; {rule.legacy} in legacy mode'


def _rules_index() -> str:
    rows = [
        [f'[{code}](#{code.lower()})', f'`{rule.slug}`', _severity(rule)]
        for code, rule in load_ruleset().rules.items()
    ]
    return _table(['Code', 'Rule', 'Severity'], rows)


def _rules() -> str:
    out, current = [], None
    for code, rule in load_ruleset().rules.items():
        group = code[2]
        if group != current:
            current = group
            out.append(f'## {RANGES[group]} (TF{group}xx)\n')
        out.append(f'### {code} `{rule.slug}` {{ #{code.lower()} }}\n')
        out.append(f'**{_severity(rule).capitalize()}.** {_text(rule.summary)}\n')
        if rule.fix:
            out.append(f'*How to fix it:* {_text(rule.fix)}\n')
    return '\n'.join(out)


RENDERERS = {
    'version': _version,
    'entities': _entities,
    'suffixes': _suffixes,
    'more-extensions': _more_extensions,
    'legacy-pairs': _legacy_pairs,
    'layout': _layout,
    'description': _description,
    'atlas-columns': _atlas_columns,
    'cohort-columns': _cohort_columns,
    'template-columns': _template_columns,
    'rules-index': _rules_index,
    'rules': _rules,
}


def on_page_markdown(markdown, page, **kwargs):
    def render(match):
        name = match['name']
        if name not in RENDERERS:
            raise PluginError(f'{page.file.src_uri}: unknown marker tfrules:{name}')
        return RENDERERS[name]()

    return MARKER.sub(render, markdown)


def on_files(files, config, **kwargs):
    schema = load_ruleset().description_schema
    expected = f'{config["site_url"].rstrip("/")}/{SCHEMA_PATH}'
    if schema.get('$id') != expected:
        raise PluginError(f'The schema $id is {schema.get("$id")}, expected {expected}')
    files.append(File.generated(config, SCHEMA_PATH, content=json.dumps(schema, indent=2) + '\n'))
    return files
