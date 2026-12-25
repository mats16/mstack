"""Check the cover and repeated source lines of a Kumu article deck."""
import argparse
import json
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('deck', type=Path)
parser.add_argument('url', nargs='+', help='original URL and optional aliases')
args = parser.parse_args()
pages = json.loads(args.deck.read_text())['pages']
if not pages:
    parser.error('empty deck')
issues = []
for number, name in enumerate(pages, 1):
    page = json.loads((args.deck.parent / name).read_text())
    if number == 1:
        for key in ('speakerNotes', 'authorNotes', 'factIds'):
            page.pop(key, None)
        if not any(url in json.dumps(page, ensure_ascii=False) for url in args.url):
            issues.append('p1 Link to the original on the cover')
    else:
        citation = str(page.get('citation', ''))
        if '前掲記事' in citation or any(url in citation for url in args.url):
            issues.append(f'p{number} Move the original article citation to the work log. Keep caveats and other sources.')
if issues:
    raise SystemExit('\n'.join(issues))
print('article links OK')
