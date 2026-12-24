"""List table pages in a freshly exported Kumu viewer."""
import argparse
import json
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('viewer', type=Path)
viewer = parser.parse_args().viewer


def has_table(nodes):
    return any(node['kind'] == 'table' or
               (node['kind'] == 'group' and has_table(node['children']))
               for node in nodes)


try:
    data = viewer.read_text().split('id="kumu-data">', 1)[1].split('</script>', 1)[0]
    deck = json.loads(data)['deck']
    if deck['format'] != 'kumu-scene/1':
        parser.error('未対応の形式です。描画画像で表を確認してください')
    pages = deck['pages']
    numbers = [i for i, page in enumerate(pages, 1) if has_table(page['nodes'])]
except (IndexError, KeyError, TypeError, ValueError):
    parser.error('Kumu の表示データを読み取れません。描画画像で表を確認してください')

print(f'表を含む頁 {len(numbers)}/{len(pages)}', *numbers)
