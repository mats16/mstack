"""Check that all three hosts distribute the same skills."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
package = json.loads((root / 'package.json').read_text())
expected = set((root / 'skills').glob('*/SKILL.md'))
assert expected
assert 'pi-package' in package['keywords']
assert package['pi']['skills'] == ['./skills']
assert package['files'] == ['skills']
for host, catalog_path in [
    ('claude', '.claude-plugin/marketplace.json'),
    ('codex', '.agents/plugins/marketplace.json'),
]:
    catalog = json.loads((root / catalog_path).read_text())
    assert catalog['name'] == package['name']
    entry, = catalog['plugins']
    assert entry['name'] == package['name']
    source = entry['source']
    if host == 'codex':
        assert source['source'] == 'local'
        source = source['path']
    plugin_root = root / source
    manifest = json.loads((plugin_root / f'.{host}-plugin/plugin.json').read_text())
    assert manifest['name'] == package['name']
    assert manifest['version'] == package['version']
    assert manifest['license'] == package['license']
    assert set((plugin_root / manifest['skills']).glob('*/SKILL.md')) == expected
    assert (plugin_root / 'LICENSE').is_file()
print('Claude, Codex and Pi packaging OK:', len(expected), 'skills')
