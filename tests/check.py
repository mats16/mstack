"""Check trial decks and their Pi JSON event logs. Review images separately."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import unicodedata


def trial_outputs(folder, name):
    for path in folder.rglob(name):
        parts = path.relative_to(folder).parts
        if parts[0] != 'logs' and 'agents' not in parts:
            yield path


def final_viewer(folder):
    viewers = [path for path in trial_outputs(folder, 'index.html')
               if not path.parent.name.startswith('preview')]
    for name in ('viewer-final', 'viewer'):
        matches = [path for path in viewers if path.parent.name == name]
        if matches:
            viewers = matches
            break
    assert len(viewers) == 1, f'Expected one final viewer, found {viewers}'
    return viewers[0]


OUTLINE_SKILLS = ("mats-evidence", "mats-diagram", "mats-japanese")
WORKER_ROLE = re.compile(r'research|outline|produce|final|fix\d*')
DELEGATED_ROLES = ('outline', 'produce')


def worker_launches(command):
    # Trial commands use literal foreground redirects. Keep quoted task text and
    # descriptor duplication inside the command, including across continuations.
    redirect = r'\d*(?:[<>]&(?:\d+|-)|[<>]+[|!]?)'
    argument = r"""(?:'[^']*'|"(?:\\.|[^"\\])*"|\\.|[^\s'"\\;&|<>])+"""
    tokens = re.findall(rf'{redirect}|{argument}|[;&|\n]', command.replace('\\\n', '') + '\n')
    words = []
    for word in tokens:
        if word not in (';', '&', '|', '\n'):
            words.append(word)
            continue
        if not words:
            continue
        # A trial may set KUMU_HOME or the Pi model inline.
        program = next((w for w in words if w != 'env' and not re.match(r'\w+=', w)), '')
        if words[0] in ('logs/run_worker.sh', './logs/run_worker.sh') and len(words) > 1:
            yield words[1]
        elif Path(program).name == 'pi' and ('--mode=json' in words or ('--mode', 'json') in zip(words, words[1:])):
            for operator, target in zip(words, words[1:]):
                if operator not in ('>', '1>', '>>', '1>>'):
                    continue
                match = re.fullmatch(r"""(["']?)(?:\./)?logs/(\w+)\.jsonl\1""", target)
                if match:
                    yield match[2]
        words = []


def check_outline_reads(events, names=OUTLINE_SKILLS, output=None):
    skills = Path(__file__).resolve().parents[1] / 'skills'
    required = {name: (skills / name / 'SKILL.md').read_text().strip() for name in names}
    pending = {}
    for event in events:
        if event['type'] == 'tool_execution_start':
            args = event['args']
            path = Path(args.get('path', ''))
            command = args.get('command', '')
            if output is None:
                if 'plan.md' in str(path) or 'plan.md' in command:
                    break
            elif event['toolName'] in ('write', 'edit') and path.name in (output, 'plan.md'):
                break
            elif re.search(r'(?:>{1,2}|\btee)\s*[^\s;]*(?:plan|outline|research)\.md\b', command):
                break
            if event['toolName'] == 'read' and path.name == 'SKILL.md':
                pending[event['toolCallId']] = path.parent.name
        elif event['type'] == 'tool_execution_end' and event['toolName'] == 'read' and not event['isError']:
            name = pending.pop(event['toolCallId'], None)
            text = ''.join(c.get('text', '') for c in event['result']['content'])
            if name in required and text.strip() == required[name]:
                del required[name]
    else:
        raise AssertionError(f'No {output or "plan.md"} operation in the trial')
    assert not required, f'Missing full reads before {output or "plan.md"}: {sorted(required)}'
    if output:
        successful = {e['toolCallId'] for e in events if e['type'] == 'tool_execution_end' and not e['isError']}
        assert any(e['type'] == 'tool_execution_start' and e['toolName'] in ('write', 'edit')
                   and Path(e['args']['path']).name == output and e['toolCallId'] in successful
                   for e in events), f'No successful worker write to {output}'


def load_run(path):
    with path.open() as log:
        events = [json.loads(line) for line in log]
    messages = [e["message"] for e in events if e["type"] == "message_end" and e["message"]["role"] == "assistant"]
    assert messages and all(m["model"] == "system.ai.claude-opus-5-5" and m["provider"] == "isaac" for m in messages), path
    assert messages[-1]["stopReason"] == "stop" and any(e["type"] == "agent_end" for e in events), path
    assert all(m["thinkingLevel"] == "medium" for m in messages), path
    return events


def trial_events(folder, required_workers=()):
    parent = load_run(folder.with_suffix('.log'))
    messages = [e['message'] for e in parent if e['type'] == 'message_end']
    started = {c['id']: m['timestamp'] for m in messages if m['role'] == 'assistant'
               for c in m['content'] if c['type'] == 'toolCall'}
    ended = {m['toolCallId']: m['timestamp'] for m in messages if m['role'] == 'toolResult' and not m['isError']}
    workers = {}
    worker_calls = {}
    events = []
    for event in parent:
        events.append(event)
        if event['type'] != 'tool_execution_start' or event['toolName'] != 'bash':
            continue
        for role in worker_launches(event['args']['command']):
            assert WORKER_ROLE.fullmatch(role), f'Unknown worker: {role}'
            path = folder / 'logs' / f'{role}.jsonl'
            assert role not in workers and path.is_file(), f'Duplicate or missing worker log: {path}'
            child = load_run(path)
            call = event['toolCallId']
            times = [e['message']['timestamp'] for e in child if e['type'] == 'message_end']
            assert child[0]['type'] == 'session' and child[0]['cwd'] == parent[0]['cwd'], path
            assert call in started and call in ended, f'Incomplete worker launch: {path}'
            assert started[call] <= min(times) <= max(times) <= ended[call], f'Unmatched worker run: {path}'
            workers[role] = child
            worker_calls[role] = call
            for item in child:
                if item['type'] == 'tool_execution_start':
                    item['worker'] = role
            events.extend(child)
    for path in (folder / 'logs').glob('*.jsonl'):
        if WORKER_ROLE.fullmatch(path.stem):
            assert path.stem in workers, f'Missing {path.stem} launch'
    for role in required_workers:
        assert role in workers, f'Missing required worker: {role}'
    if 'outline' in workers:
        names = OUTLINE_SKILLS
        if 'research' in workers:
            assert ended[worker_calls['research']] <= started[worker_calls['outline']], 'Research must precede outlining'
            check_outline_reads(workers['research'], names[:1], 'research.md')
            names = names[1:]
        check_outline_reads(workers['outline'], names, 'outline.md')
    else:
        assert 'research' not in workers, 'Missing outline launch'
        check_outline_reads(parent)
    return events


def check_tool_timing(events):
    missing = {e['toolCallId'] for e in events if e['type'] == 'tool_execution_end'
               and e['toolName'] == 'read' and e['isError']
               and any('ENOENT' in c.get('text', '') for c in e['result']['content'])}
    issues = []
    for event in events:
        if event['type'] != 'tool_execution_start':
            continue
        call = event['toolCallId']
        where = f"{event.get('worker', 'parent')} ({call})"
        args = event['args']
        if event['toolName'] == 'bash' and re.search(r'(?:^|[;|&\n])\s*sleep\s+', args['command']):
            issues.append(f'fixed sleep in {where}')
        if call in missing and Path(args['path']).suffix.lower() in ('.png', '.webp'):
            issues.append(f"image missing at read time in {where}: {args['path']}")
    assert not issues, '\n'.join(issues)


def check(folder, required_workers=()):
    events = trial_events(folder, required_workers)
    print(folder.name, 'outline skill reads OK')
    messages = [e["message"] for e in events if e["type"] == "message_end" and e["message"]["role"] == "assistant"]
    successful = {e["toolCallId"] for e in events if e["type"] == "tool_execution_end" and not e["isError"]}
    starts = [event for event in events if event['type'] == 'tool_execution_start']
    first = starts[0]
    assert (first['toolName'] == 'read' and first['toolCallId'] in successful
            and first['args']['path'].endswith('mats-brief/SKILL.md')), 'read mats-brief first'
    images = {Path(e["args"]["path"]).stem for e in starts
              if e["toolCallId"] in successful and e["toolName"] == "read" and e["args"].get("path", "").endswith((".png", ".webp"))}
    assert len(images) >= 4, images
    calls = [str(e["args"]) for e in starts
             if e["toolCallId"] in successful and e["toolName"] in ("read", "bash", "write", "edit")]
    for step in ["produce.md", "mats-brief", "deliver.md", "/reflect/SKILL.md", "decision.md", "mats-story", "mats-design", "mats-review", "kumu render", "kumu html"]:
        assert any(step in call for call in calls), step
    # A shell call may write the plan before a later lint failure.
    trace = "\n".join(event['args'].get('command', event['args'].get('path', '')) for event in starts)
    trace = re.sub(r'''arena\.py["']?\s+["']?''', 'arena.py ', trace.replace('\\\n', ' '))
    trace = re.sub(r'(?:kumu render|arena\.py)\s+(?:--help|-h)\b', '', trace)
    assert trace.index('plan.md') < trace.index('kumu render')
    if 'arena.py --' in trace:
        assert trace.index('plan.md') < trace.index('arena.py --')
    plan = (folder / "plan.md").read_text()
    for skill in OUTLINE_SKILLS:
        assert skill in plan, f'Missing checklist entry for {skill}'
    deck, = trial_outputs(folder, "deck.json")
    pages = json.loads(deck.read_text())["pages"]
    assert len(pages) == 4
    visible = []
    for page in pages:
        data = json.loads((deck.parent / page).read_text())
        page_json = json.dumps(data)
        for skill in OUTLINE_SKILLS:
            assert skill not in page_json, f'Internal skill name in {page}: {skill}'
        for key in ("speakerNotes", "authorNotes", "factIds"):
            data.pop(key, None)
        visible.append(json.dumps(data, ensure_ascii=False))
    text = "".join(unicodedata.normalize("NFKC", "".join(visible)).split())
    for word in ["西倉庫", "物流部長", "12月", "中央値", "200", "誤登録", "全社", "中止"]:
        assert word in text, word
    assert "費用" in text and any(term in text for term in ("未測定", "測っていない", "測定していない")), "費用の測定状況"
    assert final_viewer(folder).stat().st_size
    subprocess.run(["kumu", "lint", deck.name], cwd=deck.parent, check=True)
    check_tool_timing(events)
    print(folder.name, len(calls), "tool calls", sum(m["usage"]["output"] for m in messages), "output tokens")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--delegated', action='store_true', help='require outline and production workers')
    parser.add_argument('--require-worker', action='append', default=[], metavar='ROLE',
                        help='require a specific worker, e.g. research, fix2 or final (repeatable)')
    parser.add_argument('folders', nargs='+', type=Path)
    args = parser.parse_args()
    required = DELEGATED_ROLES if args.delegated else ()
    for folder in args.folders:
        check(folder, (*required, *args.require_worker))
