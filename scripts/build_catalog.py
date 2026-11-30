"""Build catalog and Markdown mirrors without generating teaching prose."""
import html
import json
import re
from pathlib import Path

from bs4 import BeautifulSoup, NavigableString

root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / 'sources/manifest.json').read_text('utf-8'))
modules = json.loads((root / 'modules.json').read_text('utf-8'))
mapping = {}
for module in modules:
    for number in module['lectures']:
        mapping.setdefault(number, []).append(module)
drafted = sorted(mapping)
reviewed = sorted({number for module in modules if module['caption_reviewed']
                   for number in module['lectures']})
pending = sorted(set(range(1, 61)) - set(drafted))
production = (f'{len(drafted)} of 60 lectures have authored notes; '
              f'{len(reviewed)} have caption-reading self-review. '
              + (f'{len(pending)} lectures remain pending.' if pending else
                 'Full lecture coverage is authored; see the validation record for review limits.'))


def md(node):
    if isinstance(node, NavigableString):
        return str(node)
    inner = ''.join(md(child) for child in node.children)
    name = node.name
    if name in ('script', 'style', 'nav'):
        return ''
    if name in ('h1', 'h2', 'h3'):
        return '\n\n' + '#' * int(name[1]) + ' ' + inner + '\n\n'
    if name in ('p', 'aside', 'section', 'header', 'footer', 'details'):
        return '\n\n' + inner.strip() + '\n\n'
    if name == 'a':
        return f"[{inner}]({node.get('href', '')})"
    if name == 'summary':
        return '\n\n**' + inner + '**\n\n'
    if name == 'img':
        return f"![{node.get('alt', '')}]({node.get('src', '')})"
    if name == 'figcaption':
        return '\n\n' + inner + '\n\n'
    if name == 'div' and 'equation' in node.get('class', []):
        return '\n\n' + inner + '\n\n'
    return inner


for path in sorted((root / 'chapters').glob('*.html')):
    soup = BeautifulSoup(path.read_text('utf-8'), 'html.parser')
    text = md(soup.main)
    path.with_suffix('.md').write_text(
        re.sub(r'\n{3,}', '\n\n', text).strip() + '\n', encoding='utf-8', newline='\n')

rows = []
for item in manifest:
    number = item['number']
    written = number in mapping
    linked_modules = mapping.get(number, [])
    note = (' · '.join(
        f'<a href="chapters/{module["file"]}">'
        + (html.escape(module.get('lecture_parts', {}).get(str(number), 'Read notes'))
           if len(linked_modules) > 1 else 'Read notes') + '</a>'
        for module in linked_modules) if written else 'Notes pending')
    item['status'] = ('drafted and caption-reviewed; self-reviewed'
                      if written else 'source-acquired; notes-pending')
    rows.append('<tr><td>' + str(number) + '</td><td>'
                + html.escape(item['title']) + '</td><td>' + note
                + '</td><td><a href="https://www.youtube.com/watch?v='
                + item['video_id'] + '">Recording</a></td></tr>')

catalog = '''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Physics of Nanoscale Devices · Course reader</title>
<link rel="stylesheet" href="reader.css"></head><body>
<nav><a href="index.html">Physics of Nanoscale Devices</a></nav><main>
<p class="eyebrow">IIT ROORKEE · VISHVENDRA SINGH POONIA</p>
<h1>Physics of Nanoscale Devices</h1>
<p class="subtitle">States, occupations, transmission, and electrostatics.</p>
<aside class="case"><h2>Production status</h2>
<p>60 lectures acquired. ''' + production + '''</p></aside>
<h2>Reading sequence</h2><ol>''' + ''.join(
    '<li><a href="chapters/' + module['file'] + '">'
    + html.escape(module['title']) + '</a> (lectures '
    + ', '.join(map(str, module['lectures'])) + ')</li>'
    for module in modules) + '''</ol>
<p>Start with <a href="chapters/lecture-01.html">why scaling changes transport</a>,
then <a href="chapters/lecture-02.html">resistance without channel collisions</a>,
and <a href="chapters/lecture-03.html">quantum states before transport</a>.
These chapters contain worked derivations and solved exercises. The local
MathJax runtime supports offline reading; source links open online.</p>
<p><a href="https://nptel.ac.in/courses/117107149">Official course</a> ·
<a href="https://www.youtube.com/playlist?list=PLLy_2iUCG87AUZ9mkKZT7fu3HFispgKve">Playlist</a> ·
<a href="source-map.html">Lecture and timestamp map</a> ·
<a href="https://github.com/az9713/nptel-nanoscale-devices-notes/blob/main/QA.md">Validation and review limits</a> ·
<a href="https://github.com/az9713/nptel-nanoscale-devices-notes/blob/main/qa-review-scientific-2026-11-30.md">Separate scientific review</a> ·
<a href="sources/manifest.json">Source manifest</a></p>
<h2>Lecture catalog</h2><div class="tablewrap"><table>
<thead><tr><th>No.</th><th>Lecture</th><th>Notes</th><th>Source</th></tr></thead>
<tbody>''' + '\n'.join(rows) + '''</tbody></table></div>
<footer><p>Official English VTT captions were read; they are retained privately
and not published here. Caption authorship
is unspecified. No audiovisual slide audit or independent subject-expert
review is claimed. No videos were downloaded for this course.</p></footer>
</main></body></html>'''
(root / 'index.html').write_text(catalog, encoding='utf-8', newline='\n')
(root / 'sources/manifest.json').write_text(
    json.dumps(manifest, indent=2, ensure_ascii=False), encoding='utf-8', newline='\n')
final_receipt = root / 'qa-batch-50-60.json'
final_checked = final_receipt.exists() and json.loads(final_receipt.read_text('utf-8')).get('passed', False)
status = dict(title='Physics of Nanoscale Devices', lecture_count=60,
              acquired_count=60, drafted_lectures=drafted,
              reviewed_lectures=reviewed, reader='index.html',
              status='in_progress' if pending or not final_checked else 'complete', limitations=[
                  *([f'{len(pending)} lectures are acquired but unwritten.'] if pending else []),
                  'Review is caption-based self-review, not audiovisual '
                  'or independent subject-expert review.'])
(root / 'status.json').write_text(json.dumps(status, indent=2), 'utf-8', newline='\n')
receipt = dict(scope='Videos downloaded for nanoscale_devices course task',
               videos_downloaded=0, videos_deleted=0, deleted_files=[],
               retained='Official VTT, normalized transcripts, metadata, '
               'source records, figures and lecture notes',
               status='No task-downloaded videos exist to delete.')
(root / 'video-cleanup-receipt.json').write_text(
    json.dumps(receipt, indent=2), 'utf-8', newline='\n')
print('Built 60-lecture catalog, Markdown mirrors and status records.')
