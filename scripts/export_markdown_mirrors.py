"""Rewrite chapters/*.md from chapters/*.html with build_catalog.py's own md().

build_catalog.py also rewrites index.html, status.json, sources/manifest.json and
video-cleanup-receipt.json (dropping its completion_inventory). This wrapper runs
only the Markdown step. Default: report MATCH/DIFF. With --write: rewrite DIFF files.
"""
import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup

root = Path(__file__).resolve().parents[1]
source = (root / 'scripts/build_catalog.py').read_text('utf-8')
head = source.split("for path in sorted((root / 'chapters').glob('*.html')):")[0]
head = head.replace("root = Path(__file__).resolve().parents[1]", f"root = Path(r'{root}')")
namespace = {}
exec(head, namespace)  # defines md(); performs no writes
write = '--write' in sys.argv
for path in sorted((root / 'chapters').glob('*.html')):
    soup = BeautifulSoup(path.read_text('utf-8'), 'html.parser')
    text = re.sub(r'\n{3,}', '\n\n', namespace['md'](soup.main)).strip() + '\n'
    same = path.with_suffix('.md').read_text('utf-8') == text
    print(path.name, 'MATCH' if same else 'DIFF')
    if write and not same:
        path.with_suffix('.md').write_text(text, encoding='utf-8', newline='\n')
