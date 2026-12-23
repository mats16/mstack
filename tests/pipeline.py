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
    pi.write_text('''#!/bin/sh
for arg do case "$arg" in @*) echo "$arg";; esac; done
printf '%s\\n' "$@" >&2
case "$*" in *配布版の説明を削れるか*) test -f fail-trim && exit 1;; esac
exit 0
''')
    pi.chmod(0o700)
    sources = ['source.md', 'figure.png']
    for name in ['p1.webp', 'p2.webp', 'plan.md', *sources]:
        (root / name).write_text('fixture')

    def run(phase, out, *files, roles=(), with_sources=True):
        cmd = [sys.executable, script, phase, '--model', 'test', '--out', out, '--inputs', *files]
        if roles:
            cmd.extend(['--recheck', *roles])
        if with_sources:
            cmd.extend(['--sources', *sources])
        result = subprocess.run(cmd, cwd=root,
                                env=dict(os.environ, PATH=tmp + os.pathsep + os.environ['PATH']),
                                capture_output=True, text=True)
        if not result.returncode:
            expected = set(roles) or ({'plan', 'sources'} if phase == 'plan' else {'reader', 'audience', 'trim', 'sources'})
            assert {path.stem for path in (root / out).iterdir()} == expected
            assert result.stderr.count('mats-mode の分担担当') == len(expected)
            assert result.stderr.count('配布版の説明を削れるか') == int('trim' in expected)
        return result.returncode

    assert not run('plan', 'before', 'plan.md')
    assert not run('deck', 'after', 'p1.webp', 'p2.webp', '--audience', '現場責任者')
    assert not (root / 'before/audience.md').exists()
    assert (root / 'after/audience.md').read_bytes() == (root / 'after/reader.md').read_bytes()
    for directory, role, names in [('before', 'plan', ['plan.md']), ('after', 'reader', ['p1.webp', 'p2.webp'])]:
        expected = ['@' + str(root.resolve() / name) for name in names]
        assert (root / directory / (role + '.md')).read_text().splitlines() == expected
        assert (root / directory / 'sources.md').read_text().splitlines() == expected + [
            '@' + str(root.resolve() / name) for name in sources]
    assert (root / 'after/trim.md').read_bytes() == (root / 'after/reader.md').read_bytes()
    assert run('deck', 'invalid', 'plan.md')
    assert not (root / 'invalid').exists()
    sources.append('missing.md')
    assert not run('plan', 'plan-only', 'plan.md', roles=['plan'])
    assert not run('deck', 'images-only', 'p1.webp', roles=['reader', 'trim'])
    assert run('deck', 'missing-source', 'p1.webp', roles=['reader', 'sources'])
    assert not (root / 'missing-source').exists()
    sources.pop()
    (root / 'fail-trim').touch()
    assert not run('deck', 'audience-only', 'p1.webp', '--audience', '現場責任者', roles=['audience'], with_sources=False)
    assert not run('deck', 'reader-only', 'p1.webp', 'p2.webp', roles=['reader'], with_sources=False)
    assert not run('deck', 'pair', 'p1.webp', 'p2.webp', roles=['reader', 'sources'])
    for role in ['reader', 'sources']:
        assert (root / 'pair' / (role + '.md')).read_bytes() == (root / 'after' / (role + '.md')).read_bytes()
    assert not run('plan', 'source-only', 'plan.md', roles=['sources'])
    assert run('plan', 'missing', 'plan.md', with_sources=False)
    assert run('deck', 'no-source', 'p1.webp', roles=['sources'], with_sources=False)
    assert run('plan', 'wrong', 'plan.md', roles=['reader'])
    assert run('deck', 'duplicate', 'p1.webp', roles=['reader', 'reader'])
    assert run('deck', 'trim-only', 'p1.webp', roles=['trim'], with_sources=False)
    assert run('deck', 'partial', 'p1.webp')
    assert not (root / 'partial/trim.md').exists()
    assert run('plan', 'before', 'plan.md')
    pi.write_text('#!/bin/sh\ncase "$*" in *現場責任者*) exit 1;; esac\necho ok\n')
    assert run('deck', 'audience-failed', 'p1.webp', '--audience', '現場責任者')
    assert {path.name for path in (root / 'audience-failed').iterdir()} == {'reader.md', 'trim.md', 'sources.md'}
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
