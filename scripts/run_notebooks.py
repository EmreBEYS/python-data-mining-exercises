"""Execute from repository root or any notebook directory."""
import argparse
import os
import asyncio
import sys
from pathlib import Path
import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
if sys.platform == 'win32':
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
os.environ.setdefault('IPYTHONDIR',str(ROOT/'.venv/ipython'))
os.environ.setdefault('JUPYTER_RUNTIME_DIR',str(ROOT/'.venv/runtime'))
parser = argparse.ArgumentParser()
parser.add_argument('--chapter', type=str)
args = parser.parse_args()
paths = sorted((ROOT / 'notebooks').rglob('*.ipynb'))
if args.chapter:
    paths = [p for p in paths if p.parent.name.startswith(args.chapter)]
if not paths:
    raise SystemExit('Notebook bulunamadı')
for path in paths:
    doc = nbformat.read(path, as_version=4)
    nbformat.validate(doc)
    NotebookClient(doc, timeout=180, kernel_name='python3', allow_errors=False,
                   resources={'metadata': {'path': str(path.parent)}}).execute()
    nbformat.write(doc, path)
    print(f'PASS {path.relative_to(ROOT)}', flush=True)
print(f'NOTEBOOK_RUN_COMPLETE: {len(paths)}',flush=True)
