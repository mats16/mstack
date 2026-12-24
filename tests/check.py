"""Check trial decks and their Pi JSON event logs. Review images separately."""
import json
from pathlib import Path
import re
import subprocess
import sys
import unicodedata


def final_viewer(folder):
    viewers = [path for path in folder.rglob('index.html')
               if 'agents' not in path.relative_to(folder).parts
               and not path.parent.name.startswith('preview')]
    for name in ('viewer-final', 'viewer'):
        matches = [path for path in viewers if path.parent.name == name]
        if matches:
            viewers = matches
            break
    assert len(viewers) == 1, f'Expected one final viewer, found {viewers}'
    return viewers[0]


def check(folder):
    events = [json.loads(line) for line in folder.with_suffix(".log").open()]
    messages = [e["message"] for e in events if e["type"] == "message_end" and e["message"]["role"] == "assistant"]
    assert messages and all(m["model"] == "system.ai.claude-opus-5-5" and m["provider"] == "isaac" for m in messages)
    assert messages[-1]["stopReason"] == "stop" and any(e["type"] == "agent_end" for e in events)
    assert all(m["thinkingLevel"] == "medium" for m in messages)
    successful = {e["toolCallId"] for e in events if e["type"] == "tool_execution_end" and not e["isError"]}
    starts = [event for event in events if event['type'] == 'tool_execution_start']
    first = starts[0]
    assert (first['toolName'] == 'read' and first['toolCallId'] in successful
            and first['args']['path'].endswith('mats-brief/SKILL.md')), 'read mats-brief first'
    for event in starts:
        if event['toolName'] == 'bash':
            assert not re.search(r'(?:^|[;|&\n])\s*sleep\s+', event['args']['command']), 'fixed sleep'
    images = {Path(e["args"]["path"]).stem for e in events if e["type"] == "tool_execution_start"
              and e["toolCallId"] in successful and e["toolName"] == "read" and e["args"].get("path", "").endswith((".png", ".webp"))}
    assert len(images) >= 4, images
    calls = [str(e["args"]) for e in events if e["type"] == "tool_execution_start"
             and e["toolCallId"] in successful and e["toolName"] in ("read", "bash", "write", "edit")]
    for step in ["produce.md", "mats-brief", "deliver.md", "/reflect/SKILL.md", "mats-evidence", "decision.md", "mats-story", "mats-design", "mats-review", "kumu render", "kumu html"]:
        assert any(step in call for call in calls), step
    # A shell call may write the plan before a later lint failure.
    trace = "\n".join(event['args'].get('command', event['args'].get('path', '')) for event in starts)
    trace = re.sub(r'''arena\.py["']?\s+["']?''', 'arena.py ', trace.replace('\\\n', ' '))
    trace = re.sub(r'(?:kumu render|arena\.py)\s+(?:--help|-h)\b', '', trace)
    assert trace.index('plan.md') < trace.index('kumu render')
    if 'arena.py --' in trace:
        assert trace.index('plan.md') < trace.index('arena.py --')
    assert (folder / "plan.md").stat().st_size
    deck, = (path for path in folder.rglob("deck.json") if 'agents' not in path.relative_to(folder).parts)
    pages = json.loads(deck.read_text())["pages"]
    assert len(pages) == 4
    visible = []
    for page in pages:
        data = json.loads((deck.parent / page).read_text())
        for key in ("speakerNotes", "authorNotes", "factIds"):
            data.pop(key, None)
        visible.append(json.dumps(data, ensure_ascii=False))
    text = "".join(unicodedata.normalize("NFKC", "".join(visible)).split())
    for word in ["西倉庫", "物流部長", "12月", "中央値", "200", "誤登録", "全社", "中止"]:
        assert word in text, word
    assert "費用" in text and any(term in text for term in ("未測定", "測っていない", "測定していない")), "費用の測定状況"
    assert final_viewer(folder).stat().st_size
    subprocess.run(["kumu", "lint", deck.name], cwd=deck.parent, check=True)
    print(folder.name, len(calls), "tool calls", sum(m["usage"]["output"] for m in messages), "output tokens")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("usage: python3 tests/check.py /path/to/A [/path/to/B ...]")
    for path in sys.argv[1:]:
        check(Path(path))
