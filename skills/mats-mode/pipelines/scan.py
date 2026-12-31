"""Check a Kumu deck for original article links and internal research notes."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('deck')
parser.add_argument('--article', nargs='+', metavar='URL', help='original URL and optional aliases')
parser.add_argument('--customer', action='store_true', help='flag wording meant for internal records')
args = parser.parse_args()
if not (args.article or args.customer):
    parser.error('pass --article, --customer or both')
try:
    pages = json.loads(subprocess.check_output(['kumu', 'pages', args.deck]))
except (OSError, subprocess.CalledProcessError, ValueError) as error:
    parser.error(f'kumu pages failed: {error}')
if not isinstance(pages, list) or not pages:
    parser.error('kumu pages listed no pages')
# kumu lists files relative to the real directory that contains deck.json.
root = Path(os.path.abspath(args.deck)).parent.resolve()
pattern = re.compile(r'記載(?:が|は)?(?:ない|なし|ありません|されていない)|不明|確認中|未確認|要確認|と(?:み|見)られる|と思われる')
issues = []
for entry in pages:
    number, name = entry['page'], entry['file']
    path = root / name
    page = json.loads(path.read_bytes())
    if page.get('type') == 'spotlight':
        # Kumu validates a single base page or element and replaces its notes.
        base = json.loads((path.parent / page['base']).read_bytes())
        for key in ('speakerNotes', 'authorNotes', 'suppress'):
            base.pop(key, None)
        page = {**base, 'overlay': page.get('text', ''), 'speakerNotes': page.get('speakerNotes'),
                'authorNotes': page.get('authorNotes')}
    if args.article and number == 1:
        cover = {key: value for key, value in page.items() if key not in ('speakerNotes', 'authorNotes', 'factIds')}
        if not any(url in json.dumps(cover, ensure_ascii=False) for url in args.article):
            issues.append('p1 Link to the original on the cover')
    elif args.article:
        citation = str(page.get('citation', ''))
        if '前掲記事' in citation or any(url in citation for url in args.article):
            issues.append(f'p{number} Move the original article citation to the work log. Keep caveats and other sources.')
    if args.customer:
        # Include notes and embedded data because the customer receives them too.
        content = re.sub(r'\s+', '', json.dumps(page, ensure_ascii=False).replace(r'\n', ''))
        hits = dict.fromkeys(pattern.findall(content))
        if hits:
            issues.append(f'p{number} {name}　' + '、'.join(hits))
if issues:
    raise SystemExit('\n'.join(issues))
print('deck scan OK')
