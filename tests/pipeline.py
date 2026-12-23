"""Offline check of the Pi input boundary and failure handling."""
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

script = Path(__file__).resolve().parents[1] / 'skills/mats-mode/pipelines/review.py'
with TemporaryDirectory() as tmp:
    root = Path(tmp)
    pi = root / 'pi'
    pi.write_text('#!/bin/sh\nfor arg do case "$arg" in @*) echo "$arg";; esac; done\n')
    pi.chmod(0o700)
    sources = ['source.md', 'figure.png']
    for name in ['p1.webp', 'p2.webp', 'plan.md', *sources]:
        (root / name).write_text('fixture')

    def run(phase, out, *files):
        return subprocess.run([sys.executable, script, phase, '--model', 'test', '--out', out,
                               '--inputs', *files, '--sources', *sources], cwd=root,
                              env=dict(os.environ, PATH=tmp + os.pathsep + os.environ['PATH']),
                              capture_output=True).returncode

    assert not run('plan', 'before', 'plan.md')
    assert not run('deck', 'after', 'p1.webp', 'p2.webp', '--audience', '現場責任者')
    assert not (root / 'before/audience.md').exists()
    assert (root / 'after/audience.md').read_bytes() == (root / 'after/reader.md').read_bytes()
    for directory, role, names in [('before', 'plan', ['plan.md']), ('after', 'reader', ['p1.webp', 'p2.webp'])]:
        expected = ['@' + str(root.resolve() / name) for name in names]
        assert (root / directory / (role + '.md')).read_text().splitlines() == expected
        assert (root / directory / 'sources.md').read_text().splitlines() == expected + [
            '@' + str(root.resolve() / name) for name in sources]
    assert run('deck', 'invalid', 'plan.md')
    assert run('plan', 'before', 'plan.md')
    pi.write_text('#!/bin/sh\ncase "$*" in *現場責任者*) exit 1;; esac\necho ok\n')
    assert run('deck', 'partial', 'p1.webp', '--audience', '現場責任者')
    assert {path.name for path in (root / 'partial').iterdir()} == {'reader.md', 'sources.md'}
    pi.write_text('#!/bin/sh\nexit 1\n')
    assert run('plan', 'failed', 'plan.md')
    assert not list((root / 'failed').iterdir())
print('review inputs and failure handling OK')

with TemporaryDirectory() as tmp:
    root = Path(tmp)
    (root / 'deck.json').write_text('{"pages":["cover.json","page.json"]}')
    (root / 'cover.json').write_text('{"subtitle":"https://example.org/article"}')
    cmd = [sys.executable, script.with_name('article.py'), root / 'deck.json', 'https://example.org/article']
    for citation, ok in [('https://example.org/article', False), ('前掲記事', False), ('https://example.org/other', True)]:
        (root / 'page.json').write_text('{"citation":"' + citation + '"}')
        assert (subprocess.run(cmd, capture_output=True).returncode == 0) == ok
    (root / 'cover.json').write_text('{"speakerNotes":"https://example.org/article"}')
    assert subprocess.run(cmd, capture_output=True).returncode
print('article citations OK')
