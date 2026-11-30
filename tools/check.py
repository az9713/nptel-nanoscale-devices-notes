"""Check the public tree: review hashes, labs, rebuild, links, media and private paths.

Runs from the committed files only. Labs and the catalog build run in a temporary
copy, so this script writes nothing in the tree except validation/checks.json.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
MEDIA = {'.mp4', '.webm', '.mkv', '.mov', '.avi', '.m4a', '.mp3', '.wav', '.ogg', '.flac', '.aac', '.opus'}
BINARY = {'.png', '.gz'}
# Assembled from parts so that this file does not match its own scan.
PRIVATE = re.compile('|'.join([
    r'[A-Za-z]:(?:\\\\|\\|/)+' + 'Us' + 'ers' + r'(?:\\\\|\\|/)',
    '/c/' + 'Us' + 'ers/',
    'App' + 'Data',
] + [re.escape(t) for t in os.environ.get('PRIVATE_TERMS', '').split(',') if t.strip()]), re.IGNORECASE)
LABS = sorted(p.name for p in (ROOT / 'scripts').glob('*_lab.py'))
# mos_electrostatics_lab writes the receipt that exercise_checks reads.
CHECK_SCRIPTS = ['mos_electrostatics_lab.py'] + [n for n in LABS if n != 'mos_electrostatics_lab.py'] + [
    'exercise_checks.py', 'check_models.py']


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def public_files():
    """Committed files when Git is present, otherwise every file in the extracted tree."""
    if (ROOT / '.git').exists():
        out = subprocess.run(['git', 'ls-files', '-z', '--cached', '--others', '--exclude-standard'],
                             cwd=ROOT, capture_output=True, check=True).stdout
        names = [n for n in out.decode('utf-8').split('\0') if n]
        return sorted(n for n in names if (ROOT / n).is_file())
    return sorted(p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*')
                  if p.is_file() and '.git' not in p.relative_to(ROOT).parts)


def copy_tree(names, target):
    for name in names:
        destination = target / name
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes((ROOT / name).read_bytes())


def main():
    failures = []
    names = public_files()
    modules = json.loads((ROOT / 'modules.json').read_text('utf-8'))
    manifest = json.loads((ROOT / 'sources/manifest.json').read_text('utf-8'))
    durations = {item['video_id']: item['duration'] for item in manifest}

    # Inventory: 60 numbered lectures, each mapped; only L58 is split across two chapters.
    if sorted(item['number'] for item in manifest) != list(range(1, 61)):
        failures.append('source manifest does not list lectures 1-60 exactly once')
    mapped = Counter(n for module in modules for n in module['lectures'])
    if set(mapped) != set(range(1, 61)):
        failures.append(f'unmapped lectures: {sorted(set(range(1, 61)) - set(mapped))}')
    if {n for n, count in mapped.items() if count > 1} - {58}:
        failures.append('a lecture other than L58 appears in two chapters')

    # Separate scientific review: every bound file and the report still match.
    receipt = json.loads((ROOT / 'review-hashes.json').read_text('utf-8'))
    if digest(ROOT / receipt['report']) != receipt['report_sha256']:
        failures.append(f'review report changed: {receipt["report"]}')
    for record in receipt['files']:
        path = ROOT / record['path']
        if not path.exists():
            failures.append(f'reviewed file missing: {record["path"]}')
        elif digest(path) != record['sha256']:
            failures.append(f'review binding is stale: {record["path"]}')
    expected = {f'chapters/{m["file"]}' for m in modules} | {
        f'chapters/{Path(m["file"]).with_suffix(".md").name}' for m in modules}
    expected |= {f'scripts/{n}' for n in CHECK_SCRIPTS}
    missing = expected - {r['path'] for r in receipt['files']}
    if missing:
        failures.append(f'review receipt does not cover: {sorted(missing)}')

    # Chapters: six solved exercises each.
    chapters = []
    for module in modules:
        path = ROOT / 'chapters' / module['file']
        soup = BeautifulSoup(path.read_text('utf-8'), 'html.parser')
        solved = len(soup.find_all('details'))
        if solved != 6:
            failures.append(f'{module["file"]}: {solved} solved exercises, expected 6')
        chapters.append(dict(path=f'chapters/{module["file"]}', lectures=module['lectures'],
                             solved_exercises=solved,
                             words=len(re.findall(r'\b[\w-]+\b', soup.main.get_text(' ')))))

    # Labs and assertion scripts, in a temporary copy so receipts and figures stay untouched.
    labs = []
    with tempfile.TemporaryDirectory(prefix='nano-labs-') as folder:
        clean = Path(folder)
        copy_tree(names, clean)
        for name in CHECK_SCRIPTS:
            run = subprocess.run([sys.executable, '-B', str(clean / 'scripts' / name)], cwd=clean,
                                 capture_output=True, text=True, encoding='utf-8', errors='replace',
                                 timeout=900)
            labs.append(dict(path=f'scripts/{name}', returncode=run.returncode))
            if run.returncode:
                failures.append(f'scripts/{name} exited {run.returncode}: {run.stderr[-600:]}')

    # Build reproducibility: catalog, source map and figure script, run in a clean copy.
    rebuilt = []
    with tempfile.TemporaryDirectory(prefix='nano-build-') as folder:
        clean = Path(folder)
        copy_tree(names, clean)
        for script in ('build_catalog.py', 'build_figure.py'):
            run = subprocess.run([sys.executable, '-B', str(clean / 'scripts' / script)], cwd=clean,
                                 capture_output=True, text=True, encoding='utf-8', errors='replace',
                                 timeout=300)
            if run.returncode:
                failures.append(f'clean {script} exited {run.returncode}: {run.stderr[-600:]}')
        run = subprocess.run([sys.executable, '-B', str(clean / 'tools/build_source_map.py')], cwd=clean,
                             capture_output=True, text=True, encoding='utf-8', errors='replace',
                             timeout=300)
        if run.returncode:
            failures.append(f'clean build_source_map.py exited {run.returncode}: {run.stderr[-600:]}')
        outputs = ['index.html', 'source-map.html', 'sources/manifest.json', 'assets/transport-model.svg']
        outputs += [f'chapters/{Path(m["file"]).with_suffix(".md").name}' for m in modules]
        for name in outputs:
            new = clean / name
            # build_figure.py writes in text mode, so compare with normalized newlines.
            same = new.exists() and (new.read_bytes().replace(b'\r\n', b'\n')
                                     == (ROOT / name).read_bytes().replace(b'\r\n', b'\n'))
            if not same:
                failures.append(f'rebuild differs from committed file: {name}')
            rebuilt.append(name)
    run = subprocess.run([sys.executable, '-B', str(ROOT / 'scripts/export_markdown_mirrors.py')],
                         cwd=ROOT, capture_output=True, text=True, encoding='utf-8', errors='replace')
    mirror_lines = run.stdout.split()
    if run.returncode or mirror_lines.count('MATCH') != len(modules) or 'DIFF' in mirror_lines:
        failures.append(f'export_markdown_mirrors.py: {run.stdout} {run.stderr[-400:]}')

    # Local links and recording timestamps in every HTML page and Markdown file.
    timestamp_links, external = 0, set()
    html_pages = [n for n in names if n.endswith('.html')]
    soups = {n: BeautifulSoup((ROOT / n).read_text('utf-8'), 'html.parser') for n in html_pages}
    for name in html_pages:
        soup, page = soups[name], ROOT / name
        if not soup.title or not soup.h1 or not soup.find('meta', attrs={'name': 'viewport'}):
            failures.append(f'{name}: title, h1 or viewport missing')
        ids = [e['id'] for e in soup.select('[id]')]
        if any(count > 1 for count in Counter(ids).values()):
            failures.append(f'{name}: duplicate id')
        if soup.select('[onerror], iframe, object, embed'):
            failures.append(f'{name}: unsafe embedded HTML')
        for element in soup.select('[href], [src]'):
            value = element.get('href') or element.get('src')
            split = urlsplit(value)
            if split.scheme in ('http', 'https'):
                external.add(value)
                if split.netloc.endswith('youtube.com'):
                    query = parse_qs(split.query)
                    video = query.get('v', [''])[0]
                    if video and video not in durations:
                        failures.append(f'{name}: unknown recording {value}')
                    if 't' in query:
                        timestamp_links += 1
                        seconds = int(query['t'][0].removesuffix('s'))
                        if not 0 <= seconds <= durations.get(video, -1):
                            failures.append(f'{name}: timestamp outside recording {value}')
                continue
            if split.scheme:
                failures.append(f'{name}: unexpected URL scheme {value}')
                continue
            target = (page.parent / unquote(split.path)).resolve() if split.path else page
            if not target.is_relative_to(ROOT) or not target.is_file():
                failures.append(f'{name}: missing or outside target {value}')
                continue
            rel = target.relative_to(ROOT).as_posix()
            if rel not in names:
                failures.append(f'{name}: target is not a public file {value}')
            if split.fragment and rel in soups and not soups[rel].find(id=unquote(split.fragment)):
                failures.append(f'{name}: missing anchor {value}')
    for name in [n for n in names if n.endswith('.md')]:
        page = ROOT / name
        text = page.read_text('utf-8')
        for link in re.findall(r'\]\(([^)\s]+)\)', text):
            split = urlsplit(link)
            # TeX such as [a](\mu-E) is mathematics, not a link.
            if split.scheme or not split.path or '$' in link or '\\' in link:
                continue
            target = (page.parent / unquote(split.path)).resolve()
            if not target.is_relative_to(ROOT) or target.relative_to(ROOT).as_posix() not in names:
                failures.append(f'{name}: missing or private link target {link}')

    # No recordings or audio; no private paths or addresses in any public file.
    for name in names:
        if Path(name).suffix.lower() in MEDIA:
            failures.append(f'media file in public tree: {name}')
        if Path(name).suffix.lower() in BINARY:
            continue
        text = (ROOT / name).read_bytes().decode('utf-8', errors='replace')
        if PRIVATE.search(text):
            failures.append(f'private path or personal string in {name}')

    report = dict(status='passed' if not failures else 'failed', failures=failures,
                  public_files=len(names), numbered_lectures=len(manifest),
                  chapters=len(chapters), solved_exercises=sum(c['solved_exercises'] for c in chapters),
                  laboratories=labs, review_bound_files=len(receipt['files']),
                  rebuilt_files=rebuilt, timestamp_links=timestamp_links,
                  external_links=len(external), chapter_records=chapters)
    (ROOT / 'validation').mkdir(exist_ok=True)
    (ROOT / 'validation/checks.json').write_text(json.dumps(report, indent=2) + '\n',
                                                 encoding='utf-8', newline='\n')
    print(json.dumps({k: report[k] for k in ('status', 'public_files', 'chapters', 'solved_exercises',
                                             'review_bound_files', 'timestamp_links', 'failures')}))
    return bool(failures)


if __name__ == '__main__':
    raise SystemExit(main())
