"""Flag possible internal research notes in customer-facing Kumu decks."""
import argparse
import json
from pathlib import Path
import re

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('deck', type=Path)
args = parser.parse_args()
pages = json.loads(args.deck.read_bytes())['pages']
if not pages:
    parser.error('empty deck')
pattern = re.compile(r'記載(?:が|は)?(?:ない|なし|ありません|されていない)|不明|確認中|未確認|要確認|と(?:み|見)られる|と思われる')
issues = []
for number, name in enumerate(pages, 1):
    page = json.loads((args.deck.parent / name).read_bytes())
    # Include notes and embedded data because the customer receives them too.
    content = re.sub(r'\s+', '', json.dumps(page, ensure_ascii=False).replace(r'\n', ''))
    hits = dict.fromkeys(pattern.findall(content))
    if hits:
        issues.append(f'p{number} {name}　' + '、'.join(hits))
if issues:
    raise SystemExit('\n'.join(issues))
print('customer wording scan OK')
