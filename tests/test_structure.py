from pathlib import Path
import json
import re
import nbformat

ROOT = Path(__file__).resolve().parents[1]

def test_notebook_inventory():
    entries = json.loads((ROOT/'docs/exercises.json').read_text(encoding='utf-8'))
    assert len({e['id'] for e in entries}) == len(entries)
    for path in (ROOT/'notebooks').rglob('*.ipynb'):
        doc = nbformat.read(path, as_version=4)
        nbformat.validate(doc)
        for cell in doc.cells:
            if cell.cell_type == 'code':
                assert cell.execution_count is not None, str(path)
                assert not any(o.output_type == 'error' for o in cell.outputs)
    for entry in entries:
        assert (ROOT/entry['notebook']).exists()

def test_readme_local_links():
    for target in re.findall(r'\]\(([^)]+)\)', (ROOT/'README.md').read_text(encoding='utf-8')):
        if not target.startswith(('http:', 'https:', '#')):
            assert (ROOT/target.split('#')[0]).exists(), target
