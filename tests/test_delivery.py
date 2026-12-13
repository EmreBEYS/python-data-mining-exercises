from pathlib import Path
import json
import re
from urllib.parse import unquote
import nbformat

ROOT=Path(__file__).resolve().parents[1]


def test_all_documentation_relative_links_resolve():
    files=[ROOT/'README.md',ROOT/'CHANGELOG.md',*sorted((ROOT/'docs').rglob('*.md'))]
    for path in files:
        if not path.exists():
            continue
        for target in re.findall(r'\]\(([^)]+)\)',path.read_text(encoding='utf-8')):
            if not target.startswith(('http:','https:','mailto:','#')):
                target=unquote(target.split('#')[0].split(' "')[0])
                assert (path.parent/target).exists(),f'{path}: {target}'


def test_every_application_is_mapped_to_a_real_notebook_section():
    entries=json.loads((ROOT/'docs/exercises.json').read_text(encoding='utf-8'))
    paths=set()
    for entry in entries:
        path=ROOT/entry['notebook'];paths.add(path)
        doc=nbformat.read(path,4)
        markdown='\n'.join(c.source for c in doc.cells if c.cell_type=='markdown')
        assert entry['id'] in markdown,entry['id']
        assert entry['pages'].strip(),entry['id']
    assert paths==set((ROOT/'notebooks').rglob('*.ipynb'))
    assert {e['sprint'] for e in entries}==set(range(1,14))
