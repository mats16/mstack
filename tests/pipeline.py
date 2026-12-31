"""Offline check of the Pi input boundary and failure handling."""
from base64 import b64decode
import json
from hashlib import sha256
import os
from pathlib import Path
import subprocess
import shutil
import sys
from tempfile import TemporaryDirectory
from unittest import TestCase

from check import DELEGATED_ROLES, OUTLINE_SKILLS, check_tool_timing, final_viewer, trial_events, trial_outputs, worker_launches

repo = Path(__file__).resolve().parents[1]
pipelines = repo / 'skills/mats-mode/pipelines'
adapter = repo / 'adapters/pi'
for example in (adapter / 'README.md').read_text().splitlines():
    if 'review.py' in example and '--sources ' in example:
        assert '--distribution ' in example, example

webp = b64decode('UklGRiIAAABXRUJQVlA4IBYAAAAwAQCdASoBAAEADsD+JaQAA3AAAAAA')
with TemporaryDirectory() as tmp:
    root = Path(tmp)
    pi = root / 'pi'
    header = '#!/bin/sh\ncase "$*" in *--list-models*) echo "mock main 1M 32K yes yes"; exit;; esac\n'
    pi.write_text(header + '''case "$*" in *--system-prompt*--append-system-prompt*) ;; *) exit 5;; esac
case "$*" in *Distribution:*) echo "$*" > distribution-prompt;; esac
for arg do case "$arg" in @*) echo "$arg";; esac; done
printf '%s\\n' "$@" >&2
case "$*" in *"Check what can be cut"*) test -f fail-trim && exit 1;; esac
exit 0
''')
    pi.chmod(0o700)
    sources = ['source.md', 'figure.png']
    for name in ['p1.webp', 'p2.webp', 'plan.md', 'request.md', 'review-outline.md', *sources]:
        (root / name).write_bytes(webp if name.endswith('.webp') else b'fixture')

    config = root / 'mstack/models.json'

    def run(phase, out, *files, flag='--parent-model', model='mock/main', roles=(), with_sources=True, hint=None):
        materials = ['--recheck', *roles] if roles else []
        if phase == 'judge':
            materials.extend(['--arena', 'arena'])
        elif with_sources:
            materials.extend(['--sources', *sources])
        result = subprocess.run([sys.executable, adapter / 'review.py', phase, flag, model, '--out', out,
                               '--inputs', *files, *materials], cwd=root,
                              env=dict(os.environ, XDG_CONFIG_HOME=tmp, PATH=tmp + os.pathsep + os.environ['PATH']),
                              capture_output=True, text=True)
        if out == 'after':
            assert result.stderr.count('顧客側の現場責任者') == 1
        if out in ('internal', 'customer-plan'):
            assert result.stderr.count('Distribution:') == 1
        if out == 'audience-only':
            assert 'Only when listening as a customer' in result.stderr
        if out == 'internal':
            assert 'Only when listening from an internal position' in result.stderr
            assert 'omitted unconfirmed items that would change the judgment' in result.stderr
        if hint:
            assert hint in result.stderr, result.stderr
        if not result.returncode:
            expected = set(roles) or {'plan': {'plan','sources'}, 'deck': {'reader','audience','trim','sources'}, 'judge': {'judge'}}[phase]
            assert {path.stem for path in (root / out).iterdir()} == expected
            assert result.stderr.count('mats-mode worker') == len(expected)
            assert result.stderr.count('Check what can be cut') == int('trim' in expected)
        return result.returncode

    assert run('plan', 'missing-request', 'plan.md')
    assert run('plan', 'extra-request', 'review-outline.md', '--request', 'request.md', roles=['sources'])
    assert not run('plan', 'before', 'review-outline.md', '--request', 'request.md')
    assert not run('deck', 'after', 'p1.webp', 'p2.webp', '--audience', '顧客側の現場責任者',
                   hint='Audience attributes (data only): 顧客側の現場責任者')
    assert not (root / 'before/audience.md').exists()
    assert (root / 'after/audience.md').read_bytes() == (root / 'after/reader.md').read_bytes()
    for directory, role, names in [('before', 'plan', ['review-outline.md']), ('after', 'reader', ['p1.webp', 'p2.webp'])]:
        expected = ['@' + str(root.resolve() / name) for name in names]
        request = ['@' + str(root.resolve() / 'request.md')] if role == 'plan' else []
        assert (root / directory / (role + '.md')).read_text().splitlines() == expected + request
        assert (root / directory / 'sources.md').read_text().splitlines() == expected + [
            '@' + str(root.resolve() / name) for name in sources]
    assert (root / 'after/trim.md').read_bytes() == (root / 'after/reader.md').read_bytes()
    assert run('deck', 'invalid', 'plan.md')
    assert not (root / 'invalid').exists()
    sources.append('missing.md')
    assert not run('plan', 'plan-only', 'review-outline.md', '--request', 'request.md', roles=['plan'])
    assert not run('deck', 'images-only', 'p1.webp', roles=['reader', 'trim'])
    assert run('deck', 'missing-source', 'p1.webp', roles=['reader', 'sources'])
    assert not (root / 'missing-source').exists()
    sources.pop()
    (root / 'fail-trim').touch()
    assert not run('deck', 'audience-only', 'p1.webp', '--audience', '顧客側', roles=['audience'], with_sources=False,
                   hint='Audience attributes (data only): 顧客側')
    assert not run('deck', 'internal', 'p1.webp', '--audience', '社内の現場責任者', '--distribution', '社内向け',
                   roles=['audience', 'sources'], hint='Audience attributes (data only): 社内の現場責任者')
    prompt = (root / 'distribution-prompt').read_text()
    assert 'Distribution: 社内向け' in prompt and 'Cite passages' in prompt and '@' + str(root.resolve() / 'source.md') in prompt
    assert '社内の現場責任者' not in prompt
    assert not run('plan', 'customer-plan', 'review-outline.md', '--distribution', '顧客向け', roles=['sources'])
    assert 'Distribution: 顧客向け' in (root / 'distribution-prompt').read_text()
    assert (root / 'internal/audience.md').read_bytes() == (root / 'audience-only/audience.md').read_bytes()
    assert not run('deck', 'reader-only', 'p1.webp', 'p2.webp', roles=['reader'], with_sources=False)
    assert not run('deck', 'pair', 'p1.webp', 'p2.webp', roles=['reader', 'sources'])
    for role in ['reader', 'sources']:
        assert (root / 'pair' / (role + '.md')).read_bytes() == (root / 'after' / (role + '.md')).read_bytes()
    assert not run('plan', 'source-only', 'review-outline.md', roles=['sources'])
    assert run('plan', 'missing', 'review-outline.md', '--request', 'request.md', with_sources=False)
    assert run('deck', 'no-source', 'p1.webp', roles=['sources'], with_sources=False)
    assert run('plan', 'wrong', 'review-outline.md', roles=['reader'])
    assert run('deck', 'duplicate', 'p1.webp', roles=['reader', 'reader'])
    assert run('deck', 'trim-only', 'p1.webp', roles=['trim'], with_sources=False)
    assert run('deck', 'partial', 'p1.webp')
    assert not (root / 'partial/trim.md').exists()
    assert run('plan', 'before', 'review-outline.md', '--request', 'request.md')
    frozen = root / 'arena'
    frozen.mkdir()
    for name in ['task.md', 'rubric.md']:
        (frozen / name).write_text(name)
        (frozen / (name + '.sha256')).write_text(sha256(name.encode()).hexdigest())
    hashes = [sha256(name.encode()).hexdigest() for name in ['task.md', 'source.md', 'rubric.md']]
    (frozen / 'result.json').write_text(json.dumps({'contract': {'pages': 2, 'inputs': hashes}}))
    images = ['A-001.webp', 'A-002.webp', 'B-001.webp', 'B-002.webp']
    for name in images:
        (root / name).write_bytes(webp)
    assert run('judge', 'one-group', *images[:2])
    assert run('judge', 'missing-page', *images[:3])
    assert run('judge', 'duplicate', *images[:3], images[2])
    (root / images[0]).rename(root / 'named-author.webp')
    (root / images[0]).symlink_to(root / 'named-author.webp')
    (root / 'named-author.webp').write_text('not an image')
    assert run('judge', 'invalid-image', *images)
    assert run('deck', 'invalid-page', images[0], roles=['audience'])
    for suffix, payload in [('png', b'\x89PNG\r\n\x1a\n'), ('jpg', b'\xff\xd8\xff'), ('webp', webp[:-1])]:
        partial = root / f'A-001.{suffix}'
        partial.write_bytes(payload)
        assert run('judge', 'truncated', partial.name, *images[1:])
        assert not (root / 'truncated').exists()
    (root / 'named-author.webp').write_bytes(webp)
    jpeg = b64decode('/9j/4AAQSkZJRgABAgAAAQABAAD//gAPTGF2YzYzLjEuMTAyAP/bAEMACAQEBAQEBQUFBQUFBgYGBgYGBgYGBgYGBgcHBwgICAcHBwYGBwcICAgICQkJCAgICAkJCgoKDAwLCw4ODhERFP/EAEsAAQEAAAAAAAAAAAAAAAAAAAAHAQEAAAAAAAAAAAAAAAAAAAAAEAEAAAAAAAAAAAAAAAAAAAAAEQEAAAAAAAAAAAAAAAAAAAAA/8AAEQgACAAIAwEiAAIRAAMRAP/aAAwDAQACEQMRAD8Av4AP/9k=')
    thumbnail = b'Exif\x00\x00' + jpeg
    prefix = b'\xff\xd8\xff\xe1' + (len(thumbnail) + 2).to_bytes(2, 'big') + thumbnail
    (root / 'A-001.jpg').write_bytes(prefix)
    assert run('judge', 'thumbnail-only', 'A-001.jpg', *images[1:])
    (root / 'A-001.jpg').write_bytes(prefix + jpeg[2:])
    assert not run('judge', 'with-thumbnail', 'A-001.jpg', *images[1:])
    assert not run('judge', 'blind', *reversed(images))
    attached = (root / 'blind/judge.md').read_text().splitlines()
    assert [Path(path).name for path in attached] == [*images, 'task.md', 'rubric.md']
    for name in ['task.md', 'rubric.md']:
        (frozen / name).write_text('changed')
        assert run('judge', 'modified', *images) and not (root / 'modified').exists()
        (frozen / (name + '.sha256')).write_text(sha256(b'changed').hexdigest())
        assert run('judge', 'drift', *images) and not (root / 'drift').exists()
        (frozen / (name + '.sha256')).write_text(sha256(name.encode()).hexdigest())
        (frozen / name).write_text(name)
    pi.write_text(header + 'case "$*" in *現場責任者*) exit 1;; esac\necho ok\n')
    assert run('deck', 'audience-failed', 'p1.webp', '--audience', '現場責任者')
    assert {path.name for path in (root / 'audience-failed').iterdir()} == {'reader.md', 'trim.md', 'sources.md'}
    config.parent.mkdir()
    pi.write_text('''#!/bin/sh
case "$*" in *--list-models*)
    echo 'mock main 1M 32K yes yes'
    echo 'mock text 1M 32K yes no'
    echo 'mock vision 1M 32K yes yes'
    exit 0;;
esac
printf '%s\\n' "$@" >&2
while [ "$1" != --model ]; do shift; done
echo "$2 $4"
''')
    config.write_text('{"parent":"opus","judge":"other-host","reader":"alias"}')
    assert not run('deck', 'foreign-override', 'p1.webp', flag='--model')
    assert not run('deck', 'foreign-unused', 'p1.webp', roles=['trim'])
    assert run('deck', 'foreign-selected', 'p1.webp', roles=['reader'], hint='exact provider/model')
    config.write_text('{}')
    assert not run('deck', 'defaults', 'p1.webp')
    for selector in ['vision', 'vis']:
        assert run('deck', 'short', 'p1.webp', flag='--model', model=selector, hint='mock/vision')
        assert not (root / 'short').exists()
    assert run('judge', 'text-judge', *images, flag='--model', model='mock/text')
    assert run('deck', 'text-audience', 'p1.webp', roles=['audience'], model='mock/text')
    assert not (root / 'text-judge').exists() and not (root / 'text-audience').exists()
    assert (root / 'defaults/reader.md').read_text().strip() == 'mock/main medium'
    config.write_text('{"budget":"large","plan":"mock/text","reader":"mock/vision"}')
    assert not run('plan', 'outline', 'review-outline.md', '--request', 'request.md')
    assert (root / 'outline/plan.md').read_text().strip() == 'mock/text medium'
    assert not run('deck', 'custom', 'p1.webp')
    assert (root / 'custom/reader.md').read_text().strip() == 'mock/vision high'
    assert (root / 'custom/audience.md').read_text().strip() == 'mock/main high'
    assert (root / 'custom/sources.md').read_text().strip() == 'mock/main medium'
    assert not run('deck', 'override', 'p1.webp', flag='--model')
    assert (root / 'override/reader.md').read_text().strip() == 'mock/main high'
    config.write_text('{"budget":"small","sources":"mock/vision"}')
    assert not run('deck', 'small', 'p1.webp')
    assert (root / 'small/reader.md').read_text().strip() == 'mock/main low'
    assert (root / 'small/sources.md').read_text().strip() == 'mock/vision low'
    config.write_text('{"budget":"large","audience":"mock/vision"}')
    assert not run('deck', 'extra', 'p1.webp', '--audience', 'CTO', roles=['audience'], with_sources=False)
    assert [path.name for path in (root / 'extra').iterdir()] == ['audience.md']
    assert (root / 'extra/audience.md').read_text().strip() == 'mock/vision high'
    assert (root / 'custom/trim.md').read_text().strip() == 'mock/main medium'
    config.write_text('{"arena":["mock/main","mock/main"],"judge":"mock/vision"}')
    for flag in ['--model', '--parent-model']:
        assert run('judge', 'empty', *images, flag=flag, model='') and not (root / 'empty').exists()
    assert run('judge', 'single', 'p1.webp')
    assert run('judge', 'wrong-input', 'p1.webp', 'plan.md')
    assert not run('judge', 'judge', *images)
    assert (root / 'judge/judge.md').read_text().strip() == 'mock/vision medium'
    assert not run('judge', 'once', *images, flag='--model')
    assert (root / 'once/judge.md').read_text().strip() == 'mock/main medium'
    for invalid in ['{', '{"budget":"huge"}', '{"reader":"mock/text"}', '{"sources":"missing"}',
                    '{"arena":["mock/main"]}', '{"judge":[]}', '{"typo":"mock/main"}']:
        config.write_text(invalid)
        assert run('deck', 'blocked', 'p1.webp') and not (root / 'blocked').exists()
    config.write_text('{}')
    pi.write_text(header + 'exit 1\n')
    assert run('plan', 'failed', 'review-outline.md', '--request', 'request.md')
    assert not list((root / 'failed').iterdir())
print('review inputs and failure handling OK')

with TemporaryDirectory() as tmp:
    root = Path(tmp)
    (root / 'task.md').write_text('test')
    (root / 'rubric.md').write_text('original rubric')
    (root / 'image.webp').write_bytes(webp)
    (root / 'pi').write_text('''#!/bin/sh
case "$*" in *--list-models*)
    if [ -f mutate ]; then
        for path in task.md rubric.md source.md; do echo changed > "$path"; done
    fi
    for id in one two bad broken replace; do echo "mock $id 1M 32K yes yes"; done
    exit;;
esac
case "$*" in *--system-prompt*--append-system-prompt*) ;; *) exit 5;; esac
while [ "$1" != --model ]; do shift; done
case "$*" in *rubric.md*) exit 1;; esac
if [ -f mutate ]; then
    test "$(cat "${6#@}")" = test && test "$(cat "${7#@}")" = original || exit 7
fi
if [ "$2" = mock/bad ]; then echo '{"pages":[]}'; exit; fi
if [ -f blank-reason ]; then echo '{"pages":[{"apiVersion":"slides/v1","kind":"page"}],"reason":" "}'; exit; fi
for arg do prompt=$arg; done
case "$prompt" in *mock-schema*) :;; *) exit 3;; esac
case "$prompt" in Repair*)
    echo '{"apiVersion":"slides/v1","kind":"page","title":"repaired"}'
    exit;;
esac
case "$prompt" in Revise*)
    case "$2" in
        mock/broken) echo '{"observations":["bad"],"changes":{"0":{}}}'; exit;;
        mock/two) echo '```json'; echo '{"observations":["fix"],"changes":{"1":{"apiVersion":"slides/v1","kind":"page","title":"fixed"}}}'; echo '```'; exit;;
        mock/replace) echo '{"observations":["fix"],"changes":{"1":{"apiVersion":"slides/v1","kind":"page","citation":"changed","speakerNotes":"changed"}}}'; exit;;
    esac
    echo '{"observations":["'"$2 $4 $6 $7 $8 $9"'"],"changes":{}}'
    exit;;
esac
strategy=$(echo "$prompt" | sed -n 's/^Strategy \\([a-z]*\\):.*/\\1/p')
if [ "$strategy" = executive ] && [ -f fail-third ]; then exit 1; fi
kind=table
case "$prompt" in *visual*design*together*) kind=flow;; esac
echo '{"pages":[{"apiVersion":"slides/v1","kind":"page","body":[{"type":"row","items":[{"type":"'"$kind"'"}]}]}],"reason":"'"$2 $4 $strategy"'"}'
''')
    (root / 'kumu').write_text('''#!/bin/sh
test -d "$KUMU_HOME" && test -z "$KUMU_AUTHOR_NAME" && test -z "$KUMU_COPYRIGHT" || exit 3
if [ "$1" = schema ]; then echo mock-schema; exit; fi
if [ "$1" = lint ] && grep -Eq 'invalid|backgroundColors' 001.json; then echo '001.json.body: invalid' >&2; exit 2; fi
if [ "$1" = lint ] && [ -f review.json ] && [ -f ../../reject ]; then exit 1; fi
if [ "$1" = render ]; then mkdir preview && cp "$IMAGE" preview/1.webp; fi
''')
    for tool in ['pi', 'kumu']:
        (root / tool).chmod(0o700)

    mode = shutil.copytree(repo / 'skills', root / 'skills') / 'mats-mode'
    runner = shutil.copytree(adapter, root / 'adapters/pi') / 'arena.py'

    def arena(out, *models, extra=()):
        result = subprocess.run([sys.executable, runner, *models,
                               '--out', out, '--rubric', 'rubric.md', '--inputs', 'task.md', *extra, '--theme', 'white', '--pages', '1'],
                              cwd=root, env=dict(os.environ, XDG_CONFIG_HOME=tmp, IMAGE=str(root / 'image.webp'),
                                                 KUMU_HOME=tmp, KUMU_AUTHOR_NAME='example', KUMU_COPYRIGHT='private',
                                                 PATH=tmp + os.pathsep + os.environ['PATH']),
                              capture_output=True)
        if (root / out / 'result.json').is_file():
            assert b'mock/' not in result.stdout + result.stderr
            if result.returncode and 'Failed slots:' in result.stderr.decode():
                assert b'Remove --retry-on-convergence' in result.stderr
        return result.returncode

    (root / 'mutate').touch()
    (root / 'source.md').write_text('original')
    assert not arena('snapshot', '--models', 'mock/one', 'mock/two', extra=['source.md'])
    (root / 'mutate').unlink()
    expected = [b'test', b'original', b'original rubric']
    snapshot = root / 'snapshot'
    assert json.loads((snapshot / 'result.json').read_text())['contract']['inputs'] == [
        sha256(content).hexdigest() for content in expected]
    for name in ['task.md', 'rubric.md']:
        assert (root / name).read_text().strip() == 'changed'
        assert (snapshot / (name + '.sha256')).read_text() == sha256((snapshot / name).read_bytes()).hexdigest()
        (root / name).write_bytes((snapshot / name).read_bytes())
    assert arena('solo', '--models', 'mock/one')
    (root / 'blank-reason').touch()
    assert arena('no-reason', '--models', 'mock/one', 'mock/two', '--no-self-review')
    assert json.loads((root / 'no-reason/result.json').read_text())['failed'] == ['1', '2']
    (root / 'blank-reason').unlink()
    assert not (root / 'no-reason/1/response.json').exists()
    assert arena('failed-replay', '--models', 'mock/one', 'mock/two', '--drafts', 'no-reason')
    assert not (root / 'failed-replay/1/response.json').exists()
    (root / 'no-reason/1/pending.json').rename(root / 'no-reason/1/response.json')
    assert arena('old-failed', '--models', 'mock/one', 'mock/two', '--drafts', 'no-reason')
    assert not (root / 'old-failed').exists()
    assert not arena('default', '--parent-model', 'mock/one')
    (root / 'rubric.md').write_text('new rubric')
    assert (root / 'default/rubric.md').read_text() == 'original rubric'
    assert (root / 'default/rubric.md.sha256').read_text() == sha256(b'original rubric').hexdigest()
    assert 'mock/one medium' in (root / 'default/3/response.json').read_text()
    assert not (root / 'default/retry').exists()
    for number in ['1', '2', '3']:
        folder = root / 'default' / number
        inputs = json.loads((folder / 'review.json').read_text())['observations'][0].split()
        assert inputs[2].endswith('/task.md') and not Path(inputs[2][1:]).exists()
        assert inputs == ['mock/one', 'medium', inputs[2], *[
            '@' + str(folder.resolve() / 'draft' / name) for name in ['response.json', 'lint.json', 'preview/1.webp']]]
        assert (folder / '001.json').read_bytes() == (folder / 'draft/001.json').read_bytes()
    assert not arena('raw', '--models', 'mock/one', 'mock/two', '--no-self-review')
    assert not (root / 'raw/1/review.json').exists()
    assert not arena('replay', '--models', 'mock/one', 'mock/two', '--drafts', 'raw')
    assert 'fixed' in (root / 'replay/2/001.json').read_text()
    assert (root / 'replay/2/draft/001.json').read_bytes() == (root / 'raw/2/001.json').read_bytes()
    replay_args = ['--models', 'mock/one', 'mock/two', '--drafts', 'replay']
    original = root / 'replay/2/draft/response.json'
    assert original.read_bytes() != (root / 'replay/2/response.json').read_bytes()
    assert not arena('reviewed', *replay_args)
    assert (root / 'reviewed/2/draft/response.json').read_bytes() == original.read_bytes()
    saved = original.rename(root / 'saved-draft')
    assert arena('no-fallback', *replay_args)
    assert json.loads((root / 'no-fallback/result.json').read_text())['failed'] == ['2']
    saved.rename(original)
    assert not arena('newly-present', *replay_args, '--retry-failed', 'no-fallback')
    (root / 'redirect').symlink_to(root)
    for source in ['redirect/replay', 'redirect/raw/../replay', 'redirect/../replay']:
        assert arena('ancestor', '--models', 'mock/one', 'mock/two', '--drafts', source)
        assert not (root / 'ancestor').exists()
    for number, target in enumerate([original, original.parent, original.parent.parent,
                                     root / 'replay/result.json', root / 'replay']):
        saved = target.rename(root / 'saved-path')
        target.symlink_to(saved)
        out = f'symlink-{number}'
        assert arena(out, *replay_args) and not (root / out).exists()
        target.unlink()
        saved.rename(target)
    legacy = root / 'legacy/1'
    legacy.mkdir(parents=True)
    (legacy / 'response.json').write_bytes(original.read_bytes())
    (root / 'legacy/2').mkdir()
    legacy_file = root / 'legacy/2/response.json'
    legacy_file.write_bytes(original.read_bytes())
    assert not arena('legacy-ok', '--models', 'mock/one', 'mock/two', '--drafts', 'legacy')
    legacy_file.unlink()
    legacy_file.symlink_to(root / 'absent')
    assert arena('dangling', '--models', 'mock/one', 'mock/two', '--drafts', 'legacy')
    assert not (root / 'dangling').exists()
    legacy_file.unlink()
    legacy_file.mkdir()
    assert arena('nonfile', '--models', 'mock/one', 'mock/two', '--drafts', 'legacy')
    assert not (root / 'nonfile').exists()
    (root / 'legacy/result.json').write_text('{"contract":{"self_review":"false"}}')
    assert arena('bad-layout', '--models', 'mock/one', 'mock/two', '--drafts', 'legacy')
    assert not (root / 'bad-layout').exists()
    assert arena('broken', '--models', 'mock/broken', 'mock/two')
    assert (root / 'broken/1/draft/preview/1.webp').exists()
    assert not (root / 'broken/1/preview').exists()
    assert (root / 'broken/2/preview/1.webp').exists()
    assert not arena('review-recovery', '--models', 'mock/one', 'mock/two', '--drafts', 'broken')
    (root / 'reject').touch()
    assert arena('invalid-edit', '--models', 'mock/one', 'mock/two')
    assert (root / 'invalid-edit/2/draft/preview/1.webp').exists()
    assert not (root / 'invalid-edit/2/response.json').exists()
    assert not (root / 'invalid-edit/2/repair.json').exists()
    (root / 'reject').unlink()
    example = root / 'raw/2/response.json'
    data = json.loads(example.read_text())
    card = {'type': 'card', 'shape': 'round-rectangle', 'text': '条件',
            'accentBar': {'side': 'left', 'color': 'ACCENT'}}
    data['pages'][0]['body'] = [{'type': 'row', 'items': [{'type': 'bars', 'caption': 'two\nlines'}, card]}]
    data['pages'][0]['areas'] = {'image': [{'type': 'stack', 'items': [
        {'type': 'table', 'backgroundColors': [[0, 2, 'ACCENT']]}]}]}
    example.write_text(json.dumps(data))
    assert not arena('local', '--models', 'mock/one', 'mock/two', '--drafts', 'raw')
    local = root / 'local/2/draft'
    assert not (local / 'repair.json').exists()
    local_page = json.loads((local / '001.json').read_text())
    assert local_page['body'][0]['items'][0]['caption'] == 'two lines'
    assert local_page['body'][0]['items'][1] == card
    assert local_page['areas']['image'][0]['items'] == [{'type': 'table'}]
    data['pages'][0]['title'] = 'invalid'
    example.write_text(json.dumps(data))
    assert not arena('repair', '--models', 'mock/one', 'mock/two', '--drafts', 'raw')
    repaired = json.loads((root / 'repair/2/draft/001.json').read_text())
    assert repaired['title'] == 'repaired'
    assert (root / 'repair/2/draft/lint-1.stderr').exists()
    data['pages'][0]['body'] = [{'type': 'row', 'items': None}, {'type': 'table', 'backgroundColors': None}]
    example.write_text(json.dumps(data))
    assert not arena('nullable', '--models', 'mock/one', 'mock/two', '--drafts', 'raw')
    assert (root / 'nullable/2/draft/repair.json').exists()
    data['pages'][0]['citation'] = 'retain this source'
    example.write_text(json.dumps(data))
    assert arena('lost-source', '--models', 'mock/one', 'mock/two', '--drafts', 'raw')
    assert not (root / 'lost-source/2/draft/preview').exists()
    data.pop('reason', None)
    data['pages'][0] = dict(apiVersion='slides/v1', kind='page', title='invalid', authorNotes=['private'])
    example.write_text(json.dumps(data))
    assert arena('schema-notes', '--models', 'mock/one', 'mock/two', '--drafts', 'raw')
    assert (root / 'schema-notes/2/draft/repair.json').exists()
    del data['pages'][0]['title']
    example.write_text(json.dumps(data))
    assert arena('visual-notes', '--models', 'mock/one', 'mock/two', '--drafts', 'raw')
    assert (root / 'visual-notes/2/review.json').exists() and not (root / 'visual-notes/2/preview').exists()
    for name, block in [('background', {'background': {'src': 'local.png'}}),
                        ('area-image', {'areas': {'image': [{'type': 'image', 'src': 'local.png'}]}}),
                        ('nested', {'body': [{'type': 'stack', 'items': [{'type': 'code', 'src': 'local.txt'}]}]})]:
        data['pages'][0] = dict(apiVersion='slides/v1', kind='page', **block)
        example.write_text(json.dumps(data))
        assert arena(name, '--models', 'mock/one', 'mock/two', '--drafts', 'raw')
        assert not (root / name / '2/draft/lint.json').exists()
    data['pages'][0] = dict(apiVersion='slides/v1', kind='page', citation='original', speakerNotes='original')
    example.write_text(json.dumps(data))
    assert arena('substitution', '--models', 'mock/one', 'mock/replace', '--drafts', 'raw')
    assert (root / 'substitution/2/review.json').exists() and not (root / 'substitution/2/preview').exists()
    assert arena('missing', '--models', 'mock/one', 'mock/one', 'mock/one', '--drafts', 'raw')
    (root / 'raw/3').mkdir()
    (root / 'raw/3/response.json').write_bytes(example.read_bytes())
    example.write_text('{}')
    replay = ['--models', 'mock/one', 'mock/one', 'mock/one', '--drafts', 'raw', '--retry-failed', 'missing']
    assert arena('drift', *replay) and not (root / 'drift').exists()
    example.write_text(json.dumps(data))
    assert not arena('restored', *replay) and (root / 'restored/3/response.json').exists()
    assert not arena('fixed-round', '--models', 'mock/one', 'mock/two', '--count', '2')
    assert arena('wrong-order', '--models', 'mock/two', 'mock/one', '--retry-failed', 'fixed-round')
    assert arena('none', '--models', 'mock/one', 'mock/two', '--retry-failed', 'fixed-round')
    assert not (root / 'none').exists()
    (root / 'fail-third').touch()
    assert arena('interrupted', '--models', 'mock/one', 'mock/two', 'mock/one')
    assert json.loads((root / 'interrupted/result.json').read_text())['failed'] == ['3']
    (root / 'fail-third').unlink()
    instructions = mode / 'agents/arena.md'
    original = instructions.read_text()
    instructions.write_text(original.replace('## executive\n', '## executive\nLead with the risk. '))
    assert arena('incompatible', '--models', 'mock/one', 'mock/two', 'mock/one', '--retry-failed', 'interrupted')
    assert not (root / 'incompatible').exists()
    instructions.write_text(original)
    assert not arena('retried', '--models', 'mock/one', 'mock/two', 'mock/one', '--retry-failed', 'interrupted')
    assert not (root / 'retried/1').exists() and not (root / 'retried/2').exists()
    assert 'mock/one medium executive' in (root / 'retried/3/response.json').read_text()
    for purpose, first in [('comparison', 'analytical'), ('article', 'editorial'), ('plan', 'visual')]:
        assert not arena(purpose, '--parent-model', 'mock/one', '--purpose', purpose, '--no-self-review')
        assert first in (root / purpose / '1/response.json').read_text()
    assert not arena('converged', '--parent-model', 'mock/one', '--purpose', 'explain', '--retry-on-convergence')
    for folder, strategy in [('1', 'narrative'), ('2', 'visual'), ('3', 'analytical'), ('retry', 'executive')]:
        assert strategy in (root / 'converged' / folder / 'response.json').read_text()
    for scope in ['full', 'story']:
        assert not arena(scope, '--parent-model', 'mock/one', '--scope', scope, '--retry-on-convergence')
        assert not (root / scope / 'retry').exists()
    config = root / 'mstack/models.json'
    config.parent.mkdir()
    config.write_text('{"budget":"large","arena":["mock/two","mock/one"],"judge":"mock/one","parent":"opus"}')
    assert not arena('saved', '--parent-model', 'mock/one')
    assert 'mock/two high' in (root / 'saved/1/response.json').read_text()
    assert arena('mismatch', '--parent-model', 'mock/one', '--count', '3')
    assert not (root / 'mismatch').exists()
    assert not arena('round', '--models', 'mock/one', 'mock/two')
    assert 'mock/one high' in (root / 'round/1/response.json').read_text()
    assert arena('round', '--models', 'mock/one', 'mock/two')
    assert arena('partial', '--models', 'mock/bad', 'mock/two')
    config.write_text('{"arena":["mock/two","mock/missing"]}')
    assert arena('unavailable', '--parent-model', 'mock/one') and not (root / 'unavailable').exists()
    assert not (root / 'partial/1/preview').exists()
    for folder in ['round/1', 'round/2', 'partial/2']:
        assert (root / folder / '001.json').is_file()
        assert (root / folder / 'preview/1.webp').is_file()
print('arena isolation and dropout handling OK')


def kumu_file(path, kind, **fields):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({'apiVersion': 'slides/v1', 'kind': kind, **fields}, ensure_ascii=False))


scan = pipelines / 'scan.py'
with TemporaryDirectory() as tmp:
    root = Path(tmp)
    kumu_file(root / 'deck.json', 'deck', name='t', pages=['cover.json', 'part/deck.json'])
    kumu_file(root / 'part/deck.json', 'deck', name='t', pages=['page.json'])
    kumu_file(root / 'cover.json', 'page', type='cover', title='t', subtitle='https://example.org/alias')
    cmd = [sys.executable, scan, root / 'deck.json', '--article', 'https://example.org/article', 'https://example.org/alias']
    for citation, ok in [('https://example.org/article', False), ('前掲記事', False), ('https://example.org/other', True)]:
        kumu_file(root / 'part/page.json', 'page', title='t', citation=citation)
        result = subprocess.run(cmd, capture_output=True, text=True)
        assert (result.returncode == 0) == ok and (ok or 'p2 Move' in result.stderr), result.stderr
    kumu_file(root / 'cover.json', 'page', type='cover', title='t', speakerNotes='https://example.org/article')
    assert 'p1 Link' in subprocess.run(cmd, capture_output=True, text=True).stderr
    assert subprocess.run([sys.executable, scan, root / 'deck.json'], capture_output=True).returncode == 2
    kumu_file(root / 'part/page.json', 'page', title='t', speakerNotes='確認中', citation='前掲記事')
    result = subprocess.run([*cmd, '--customer'], capture_output=True, text=True)
    assert result.returncode == 1 and 'p2 Move' in result.stderr and 'p2 part/page.json　確認中' in result.stderr
    overlay = root / 'part/page.json'
    base = root / 'part/base.json'
    body = [{'type': 'text', 'id': 'item', 'text': '結果'}]
    kumu_file(root / 'cover.json', 'page', type='cover', title='t', subtitle='https://example.org/article')
    kumu_file(overlay, 'page', type='spotlight', base='base.json', focus=['item'])
    kumu_file(base, 'page', title='確認中', body=body, citation='https://example.org/article',
              speakerNotes='不明', authorNotes=['未確認'])
    result = subprocess.run([*cmd, '--customer'], capture_output=True, text=True)
    assert result.returncode == 1 and 'p2 Move' in result.stderr and 'p2 part/page.json　確認中' in result.stderr, result
    assert '不明' not in result.stderr and '未確認' not in result.stderr
    target = root / 'overlays/spot.json'
    target.parent.mkdir()
    overlay.rename(target)
    overlay.symlink_to(target)
    result = subprocess.run([*cmd, '--customer'], capture_output=True, text=True)
    assert result.returncode == 1 and 'p2 Move' in result.stderr and 'p2 overlays/spot.json　確認中' in result.stderr, result
    kumu_file(target.parent / 'base.json', 'page', title='結果', body=body)
    kumu_file(root / 'deck.json', 'deck', name='t', pages=['cover.json', 'overlays/spot.json', 'part/deck.json'])
    result = subprocess.run([*cmd, '--customer'], capture_output=True, text=True)
    assert result.returncode == 1 and 'p3 Move' in result.stderr and 'p3 overlays/spot.json　確認中' in result.stderr, result
    assert 'p2 ' not in result.stderr
    overlay.unlink()
    target.rename(overlay)
    kumu_file(root / 'deck.json', 'deck', name='t', pages=['part/deck.json'])
    kumu_file(base, 'page', title='結果', body=body, citation='https://example.org/article',
              speakerNotes='不明', authorNotes=['未確認'])
    subprocess.run([*cmd, '--customer'], check=True)
    kumu_file(overlay, 'page', type='spotlight', base='base.json', focus=['item'], text='確認中', speakerNotes='要確認')
    result = subprocess.run([*cmd, '--customer'], capture_output=True, text=True)
    assert result.returncode == 1 and result.stderr.strip() == 'p1 part/page.json　確認中、要確認', result
    kumu_file(root / 'part/deck.json', 'deck', name='t', pages=[])
    assert 'kumu pages failed' in subprocess.run(cmd, capture_output=True, text=True).stderr
print('article citations OK')

with TemporaryDirectory() as tmp:
    viewer = Path(tmp) / 'index.html'
    cmd = [sys.executable, pipelines / 'tables.py', viewer]
    table = {'kind': 'table'}
    group = {'kind': 'group', 'children': [table, table]}
    rounded = {'kind': 'shape', 'shapeType': 'ROUND_RECTANGLE', 'accentBar': {'left': False, 'width': 4.32}}
    card = {'kind': 'group', 'children': [{'kind': 'group', 'children': [rounded]}, {'kind': 'text', 'text': 'table'}]}
    pages = [{'nodes': [group]}, {'nodes': [card]},
             {'nodes': [table, group]}]
    data = json.dumps({'deck': {'format': 'kumu-scene/1', 'pages': pages}})
    viewer.write_text(f'<script type="application/json" id="kumu-data">{data}</script>')
    assert subprocess.check_output(cmd, text=True).strip() == 'Pages with tables 2/3 1 3'
    viewer.write_text(viewer.read_text().replace('kumu-scene/1', 'kumu-scene/2'))
    assert subprocess.run(cmd, capture_output=True).returncode
print('table pages OK')

with TemporaryDirectory() as tmp:
    root = Path(tmp)
    for name in ('preview', 'agents/viewer-final', 'logs/deck-v1-backup/viewer-final'):
        (root / name).mkdir(parents=True)
        (root / name / 'index.html').touch()
    try:
        final_viewer(root)
    except AssertionError:
        pass
    else:
        raise AssertionError('accepted intermediate exports as the final viewer')
    for name in ('viewer', 'viewer-final'):
        path = root / 'deck' / name / 'index.html'
        path.parent.mkdir(parents=True)
        path.touch()
        assert final_viewer(root) == path
    (root / 'preview-2').mkdir()
    (root / 'preview-2/index.html').touch()
    assert final_viewer(root) == path
    (root / 'logs/deck-v1-backup/deck.json').touch()
    (root / 'deck/deck.json').touch()
    assert list(trial_outputs(root, 'deck.json')) == [root / 'deck/deck.json']
print('final viewer selection OK')

with TemporaryDirectory() as tmp:
    root = Path(tmp)
    kumu_file(root / 'deck.json', 'deck', name='試験', pages=['表紙.json', 'page.json'])
    kumu_file(root / '表紙.json', 'page', type='cover', title='記載がない')
    kumu_file(root / 'page.json', 'page', title='t', body=[{'type': 'table', 'rows': [['不明', '確認\n中']]}],
              speakerNotes='とみられる')
    cmd = [sys.executable, '-X', 'utf8', scan, root / 'deck.json', '--customer']
    env = dict(os.environ, LC_ALL='C', PYTHONUTF8='0', PYTHONCOERCECLOCALE='0')
    env.pop('PYTHONIOENCODING', None)
    result = subprocess.run(cmd, capture_output=True, encoding='utf-8', env=env)
    assert result.returncode == 1 and 'p1 表紙.json　記載がない' in result.stderr
    assert 'p2 page.json　不明、確認中、とみられる' in result.stderr
    result = subprocess.run([*cmd, '--article', 'https://example.org/article'], capture_output=True, encoding='utf-8', env=env)
    assert result.returncode == 1 and result.stderr.splitlines()[:2] == ['p1 Link to the original on the cover', 'p1 表紙.json　記載がない']
    kumu_file(root / '表紙.json', 'page', type='cover', title='試験結果', subtitle='https://example.org/article')
    kumu_file(root / 'page.json', 'page', title='t', body=[{'type': 'table', 'rows': [['東倉庫の試験では現行2%']]}])
    subprocess.run([*cmd, '--article', 'https://example.org/article'], check=True, env=env)

with TemporaryDirectory() as tmp:
    trial = Path(tmp) / 'trial'
    logs = trial / 'logs'
    logs.mkdir(parents=True)

    def operation(tool, args, text='', error=False):
        return [dict(type='tool_execution_start', toolName=tool, toolCallId=str(args), args=args),
                dict(type='tool_execution_end', toolName=tool, toolCallId=str(args),
                     isError=error, result={'content': [{'text': text}]})]

    convert = operation('bash', {'command': 'dwebp p.webp -o p.png'})
    image = operation('read', {'path': 'p.png'})
    check_tool_timing(convert + image)
    failed = operation('read', {'path': './p.png'}, 'ENOENT', error=True)
    failed[0]['worker'] = 'fix'
    with TestCase().assertRaisesRegex(AssertionError, 'image missing at read time in fix'):
        check_tool_timing(convert[:1] + failed + convert[1:] + image)
    with TestCase().assertRaisesRegex(AssertionError, 'fixed sleep'):
        check_tool_timing(operation('bash', {'command': 'dwebp p.webp -o p.png; sleep 1; ls p.png'}) + image)

    def read_skill(name):
        path = repo / 'skills' / name / 'SKILL.md'
        return operation('read', {'path': str(path)}, path.read_text())

    def save_trace(path, events, time, cwd=trial):
        message = dict(role='assistant', model='system.ai.claude-opus-5-5', provider='isaac',
                       thinkingLevel='medium', timestamp=time, stopReason='stop', content=[])
        trace = [dict(type='session', cwd=str(cwd)), *events,
                 dict(type='message_end', message=message), dict(type='agent_end')]
        path.write_text(''.join(json.dumps(event) + '\n' for event in trace))

    def launch(role, time, redirect=None):
        command = 'pi --mode json -p task ' + (redirect or f'> logs/{role}.jsonl')
        start, end = operation('bash', {'command': command})
        call = start['toolCallId']
        request = dict(role='assistant', model='system.ai.claude-opus-5-5', provider='isaac',
                       thinkingLevel='medium', timestamp=time, stopReason='toolUse',
                       content=[dict(type='toolCall', id=call)])
        result = dict(role='toolResult', timestamp=time+2, toolCallId=call, isError=False)
        return [dict(type='message_end', message=request), start, end, dict(type='message_end', message=result)]

    assert list(worker_launches(
        'pi --mode json -p "read; compare && write" > logs/outline.jsonl 2> logs/errors.jsonl '
        '&& jq -c . logs/outline.jsonl > logs/replies.jsonl')) == ['outline']
    assert list(worker_launches('env KUMU_HOME=home pi --mode=json 2>&1 >logs/fix.jsonl; echo done')) == ['fix']
    assert list(worker_launches('pi --mode json -p task > logs/outline.jsonl 2>> logs/errors.jsonl')) == ['outline']
    assert list(worker_launches('pi --mode json -p task2>logs/fix2.jsonl 3>>logs/debug.jsonl')) == ['fix2']
    assert list(worker_launches('./logs/run_worker.sh produce; echo done')) == ['produce']

    evidence, diagram, japanese = map(read_skill, OUTLINE_SKILLS)
    brief = operation('write', {'path': 'plan.md'})
    outline = operation('write', {'path': './outline.md'})
    reads = evidence + diagram + japanese
    author = logs / 'outline.jsonl'
    save_trace(trial.with_suffix('.log'), reads + brief, 7)
    trial_events(trial)
    with TestCase().assertRaisesRegex(AssertionError, 'Missing required worker: outline'):
        trial_events(trial, DELEGATED_ROLES)
    save_trace(trial.with_suffix('.log'), brief + launch('outline', 4), 7)
    with TestCase().assertRaisesRegex(AssertionError, 'missing worker log'):
        trial_events(trial)
    save_trace(author, reads + outline, 5, cwd=logs)
    with TestCase().assertRaises(AssertionError):
        trial_events(trial)
    save_trace(author, operation('read', {'path': 'plan.md'}) + reads + outline, 5)
    trial_events(trial)
    parent_render = operation('bash', {'command': 'kumu render deck.json && kumu html deck.json'})
    save_trace(trial.with_suffix('.log'), brief + launch('outline', 4) + parent_render, 7)
    result = subprocess.run([sys.executable, str(Path(__file__).with_name('check.py')), '--delegated', str(trial)],
                            capture_output=True, text=True)
    assert result.returncode and 'Missing required worker: produce' in result.stderr, result.stderr
    save_trace(logs / 'produce.jsonl', parent_render, 8)
    save_trace(trial.with_suffix('.log'), brief + launch('outline', 4) + launch('produce', 7), 10)
    trial_events(trial, DELEGATED_ROLES)
    for role in ('research', 'fix', 'fix2', 'final'):
        with TestCase().assertRaisesRegex(AssertionError, f'Missing required worker: {role}'):
            trial_events(trial, (*DELEGATED_ROLES, role))
    (logs / 'produce.jsonl').unlink()
    save_trace(trial.with_suffix('.log'), brief + launch('outline', 4), 7)
    for bad in [diagram + japanese + outline + evidence, reads[:-1] + outline, reads,
                brief + reads + outline, reads + operation('write', {'path': 'outline.md'}, error=True),
                evidence + diagram + japanese[:1] + [dict(japanese[1], isError=True)] + outline,
                evidence + diagram + japanese[:1] + [dict(japanese[1], result={'content': [{'text': 'partial'}]})] + outline]:
        save_trace(author, bad, 5)
        with TestCase().assertRaises(AssertionError):
            trial_events(trial)
    save_trace(author, reads + outline, 1)
    with TestCase().assertRaisesRegex(AssertionError, 'Unmatched worker'):
        trial_events(trial)
    save_trace(trial.with_suffix('.log'), brief + launch('research', 1) + launch('outline', 4), 7)
    save_trace(logs / 'research.jsonl', reads + operation('write', {'path': 'research.md'}), 2)
    save_trace(author, diagram + japanese + outline, 5)
    trial_events(trial)
    save_trace(author, diagram + outline, 5)
    with TestCase().assertRaisesRegex(AssertionError, 'mats-japanese'):
        trial_events(trial)
    save_trace(author, diagram + japanese + outline, 5)
    save_trace(logs / 'final.jsonl', image, 8)
    with TestCase().assertRaisesRegex(AssertionError, 'Missing final launch'):
        trial_events(trial)
    save_trace(trial.with_suffix('.log'), brief + launch('research', 1) + launch('outline', 4) + launch('final', 7), 10)
    assert any(e.get('worker') == 'final' and e['toolName'] == 'read' for e in trial_events(trial))
    for role in ('fix', 'fix2'):
        orphan = logs / f'{role}.jsonl'
        save_trace(orphan, image, 6)
        with TestCase().assertRaisesRegex(AssertionError, f'Missing {role} launch'):
            trial_events(trial)
        orphan.unlink()
    save_trace(logs / 'fix2.jsonl', image, 11)
    revision = launch('fix2', 10, '1> "./logs/fix2.jsonl" 2> logs/fix2.jsonl.stderr; echo done > logs/meta.jsonl.txt')
    save_trace(trial.with_suffix('.log'), brief + launch('research', 1) + launch('outline', 4)
               + launch('final', 7) + revision, 13)
    assert any(e.get('worker') == 'fix2' for e in trial_events(trial))
    (logs / 'fix2.jsonl').unlink()
    save_trace(logs / 'research.jsonl', evidence + operation('write', {'path': 'research.md'}), 5)
    save_trace(trial.with_suffix('.log'), brief + launch('research', 4) + launch('outline', 4) + launch('final', 7), 10)
    with TestCase().assertRaisesRegex(AssertionError, 'Research must precede outlining'):
        trial_events(trial)
print('delegated outline reads and final export OK')
