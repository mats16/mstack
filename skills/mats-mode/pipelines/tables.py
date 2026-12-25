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
        parser.error('Unsupported format. Check the rendered images for tables.')
    pages = deck['pages']
    numbers = [i for i, page in enumerate(pages, 1) if has_table(page['nodes'])]
except (IndexError, KeyError, TypeError, ValueError):
    parser.error('Cannot read Kumu viewer data. Check the rendered images for tables.')

print(f'Pages with tables {len(numbers)}/{len(pages)}', *numbers)
