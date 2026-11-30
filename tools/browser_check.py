"""Check the rendered offline reader at desktop and mobile widths.

Every page loads from the file system with all solutions opened. The check fails on
MathJax errors, missing mathematics, console or page errors, failed or remote requests,
broken images, exposed inline scrollbars, blocked equation overflow and page overflow.
"""
import argparse
import json
from pathlib import Path
from urllib.parse import unquote, urlsplit

from playwright.sync_api import sync_playwright
from check_math_layout import MEASURE_LAYOUT

ROOT = Path(__file__).resolve().parents[1]
OPEN_ALL = "() => document.querySelectorAll('details').forEach(d => { d.open = true; })"
WAIT_MATH = "() => window.MathJax && MathJax.startup ? MathJax.startup.promise.then(() => true) : false"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--base-url', help='check a served copy instead of local files')
    parser.add_argument('--chrome', help='optional Chromium or Edge executable')
    args = parser.parse_args()
    paths = [ROOT / 'index.html', ROOT / 'source-map.html'] + sorted((ROOT / 'chapters').glob('*.html'))
    failures, rows = [], []

    def target(path):
        name = path.relative_to(ROOT).as_posix()
        if args.base_url:
            return args.base_url.rstrip('/') + '/' + name
        return path.as_uri()

    def short(url):
        """Report local URLs relative to the tree, so the receipt holds no machine path."""
        split = urlsplit(url)
        if split.scheme == 'file':
            local = Path(unquote(split.path.lstrip('/')) if ':' in split.path else unquote(split.path))
            try:
                return local.resolve().relative_to(ROOT).as_posix()
            except ValueError:
                return 'file outside the tree'
        return url

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=args.chrome,
                                    ignore_default_args=['--hide-scrollbars'])
        for width, height in ((1440, 1000), (390, 844)):
            context = browser.new_context(viewport=dict(width=width, height=height),
                                          color_scheme='dark')
            page = context.new_page()
            events = []
            page.on('pageerror', lambda error: events.append(f'page error: {error}'))
            page.on('console', lambda message: events.append(f'console {message.type}: {message.text}')
                    if message.type == 'error' else None)
            page.on('requestfailed', lambda request: events.append(
                f'request failed: {short(request.url)} {request.failure}'))
            page.on('request', lambda request: events.append(f'remote request: {request.url}')
                    if not args.base_url and urlsplit(request.url).scheme in ('http', 'https') else None)
            for path in paths:
                name = path.relative_to(ROOT).as_posix()
                events.clear()
                response = page.goto(target(path), wait_until='load')
                if response and not response.ok:
                    failures.append(f'{name} at {width}px: HTTP {response.status}')
                page.evaluate(OPEN_ALL)
                has_math = page.evaluate(WAIT_MATH)
                result = page.evaluate(MEASURE_LAYOUT)
                result['solutions_open'] = page.locator('details[open]').count()
                result['solutions_closed'] = page.locator('details:not([open])').count()
                result['images_ok'] = page.locator('img').evaluate_all(
                    '(images) => images.every(i => i.complete && i.naturalWidth > 0)')
                result.update(page=name, width=width, events=list(events))
                rows.append(result)
                problems = [k for k in ('mathErrors', 'unhiddenInlineScrollers', 'blockedOverflow',
                                        'pageOverflow', 'solutions_closed') if result[k]]
                if name.startswith('chapters/') and (not has_math or not result['rendered']):
                    problems.append('mathematics not rendered')
                if not result['images_ok']:
                    problems.append('image failed')
                problems += events
                if problems:
                    failures.append(f'{name} at {width}px: {problems}')
            context.close()
        # Informational only: at a forced 24px body font on a 390px screen, one display
        # equation in module-57-58 widens the page. The reader's own sizes pass above.
        page = browser.new_page(viewport=dict(width=390, height=844))
        page.goto(target(ROOT / 'chapters/module-57-58.html'), wait_until='load')
        page.add_style_tag(content='body{font-size:24px!important}')
        page.evaluate(OPEN_ALL)
        page.evaluate(WAIT_MATH)
        large_text = page.evaluate(MEASURE_LAYOUT)
        large_text.update(page='chapters/module-57-58.html', width=390, body_font_px=24,
                          gate='informational, not a pass condition')
        browser.close()
    report = dict(status='passed' if not failures else 'failed',
                  context='live' if args.base_url else 'offline file reader',
                  pages=len(paths), page_viewport_checks=len(rows),
                  formulas_rendered=sum(r['rendered'] for r in rows if r['width'] == 1440),
                  failures=failures, large_text_check=large_text, rows=rows)
    output = ROOT / 'validation' / ('browser-live.json' if args.base_url else 'browser.json')
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8', newline='\n')
    print(json.dumps({k: report[k] for k in ('status', 'pages', 'page_viewport_checks',
                                           'formulas_rendered', 'failures')}))
    return bool(failures)


if __name__ == '__main__':
    raise SystemExit(main())
