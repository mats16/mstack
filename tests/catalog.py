"""Check both skill indexes and optionally a directory of Pi routing logs."""
import json
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
skills = root / "skills"
mode = skills / "mats-mode"
principles = set(skills.glob("principle-*/SKILL.md"))
books = set((mode / "playbooks").glob("*.md"))
process = {"produce.md", "revise.md", "deliver.md"}
assert principles and process <= {book.name for book in books}
for source in skills.rglob("*"):
    if source.is_file() and source.suffix in {".py", ".md"}:
        content = source.read_text()
        assert not re.search(r"recipes?\b|レシピ|per_material", content, re.I), source
        assert not re.search(r"\b(pi|codex|claude code)\b|/skill:|adapters/", content, re.I), source
for folder in (skills, root / "adapters"):
    for source in folder.rglob("*.md"):
        for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", source.read_text()):
            if "://" in target:
                continue
            path = (source.parent / target).resolve()
            assert path.is_file(), (source, target)
            if folder == skills:
                assert skills in path.parents, (source, target)
for index in (root / "README.md", mode / "SKILL.md"):
    links = {(index.parent / path).resolve() for path in re.findall(r"\]\(([^)]+\.md)\)", index.read_text()) if "://" not in path}
    required = principles | books | {mode / 'models.md', mode / 'pipelines/arena.md', skills / 'setup-mstack/SKILL.md'}
    assert not (missing := required - links), (index, missing)
    assert all(link.is_file() for link in links), index
print(len(principles), "principles,", len(books), "playbooks")

if len(sys.argv) == 2:
    for book in sorted(b for b in books if b.name not in process):
        log = Path(sys.argv[1]) / (book.stem + ".log")
        events = [json.loads(line) for line in log.open()]
        calls = [event for event in events if event["type"] == "tool_execution_start"]
        successful = {event["toolCallId"] for event in events
                      if event["type"] == "tool_execution_end" and not event["isError"]}
        reads = " ".join(str(event["args"]) for event in calls
                         if event["toolCallId"] in successful and event["toolName"] in ("read", "bash"))
        assert set(re.findall(r"playbooks/([a-z-]+\.md)", reads)) - process == {book.name}, log
        assert "principle-reader-first" in reads, log
        assert (log.parent / book.stem / "plan.md").stat().st_size
        print(book.name, sorted(set(re.findall(r"principle-[a-z-]+", reads))))
