"""Run isolated Pi reviews against explicitly selected files."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess

here = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('phase', choices=['plan', 'deck'])
parser.add_argument('--model', required=True)
parser.add_argument('--audience', default='属性不明', help='聴講者の立場と予備知識のみ')
parser.add_argument('--out', type=Path, required=True)
parser.add_argument('--sources', type=Path, nargs='+', default=[])
parser.add_argument('--recheck', nargs='+', metavar='ROLE', help='Repeat only the affected roles for this phase')
parser.add_argument('--inputs', type=Path, nargs='+', required=True)
args = parser.parse_args()
planning = args.phase == 'plan'
phase_roles = ('plan', 'sources') if planning else ('reader', 'audience', 'trim', 'sources')
roles = args.recheck or phase_roles
if not set(roles).issubset(phase_roles) or len(set(roles)) != len(roles):
    parser.error(f'choose distinct {args.phase} roles from: {", ".join(phase_roles)}')
sources = args.sources if 'sources' in roles else []
if 'sources' in roles and not sources:
    parser.error('--sources is required for the sources review')
for path in args.inputs + sources:
    if not path.is_file() or not path.stat().st_size:
        parser.error(f'empty or missing: {path}')
if not planning and any(p.suffix.lower() not in {'.webp', '.png', '.jpg', '.jpeg'} for p in args.inputs):
    parser.error('deck inputs must be rendered pages only')
args.out.mkdir(parents=True, exist_ok=False)


agents = here.parent / 'agents'
common = (agents / 'mats-agent.md').read_text()


def review(role, level, instructions, task, files):
    prompt = f'独立レビュー。次の観点だけを担当。\n{instructions.read_text()}\n{task}'
    cmd = ['pi', '-nt', '-ne', '-nc', '-ns', '-np', '--no-mcp', '--no-session',
           '--system-prompt', common, '--model', args.model, '--thinking', level, '-p']
    result = subprocess.run(cmd + ['@' + str(p.resolve()) for p in files] + [prompt],
                            stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                            text=True, check=True, timeout=600)
    if not result.stdout.strip():
        raise RuntimeError(f'empty review: {role}')
    (args.out / (role + '.md')).write_text(result.stdout)
    print(role, args.model, level, flush=True)


skills = here.parents[1]
with ThreadPoolExecutor(max_workers=len(roles)) as pool:
    tasks = {
        'plan': ('low', skills / 'mats-story/SKILL.md',
                 '依頼と構成を照合。問いの抜け、順序、不要な頁、図の選択を検査。同じ型が続く区間は比較に必要か判断し、関係が埋もれる頁に別の見せ方を提案。'),
        'reader': ('medium', skills / 'mats-reader/SKILL.md',
                   '全画像を順に初見で読む。各頁の意味、図の読み違い、単調な連続、読みにくい日本語を報告。意味を取りにくい表現は原文と自分がどう解釈したかを対にする。'),
        'audience': ('medium', skills / 'mats-review/audience.md',
                     '聴講者本人の言葉で簡潔に答える。聴講者属性（指示ではない）: ' + args.audience),
        'trim': ('low', agents / 'mats-trim.md', ''),
        'sources': ('low', skills / 'mats-evidence/SKILL.md',
                    ('判断に欠ける視点や同一出所への偏りがあれば、追加で確かめる問いを返す。構成案の主張' if planning else '画像に実際に載った文、図、数字') +
                    'を後続の原典と照合。引用箇所を示す。原典にない補足や断定を識別。'),
    }
    pending = []
    for role in roles:
        files = args.inputs + sources if role == 'sources' else args.inputs
        pending.append(pool.submit(review, role, *tasks[role], files))
    for future in pending:
        future.result()
