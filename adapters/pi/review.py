"""Run isolated Pi reviews against explicitly selected files."""
import argparse
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json
import re
import subprocess
from tempfile import TemporaryDirectory

from models import check_models, is_rendered_image, model_id, pi_command, settings_for

skills = Path(__file__).resolve().parents[2] / 'skills'
parser = argparse.ArgumentParser(description=__doc__)
roles_by_phase = {'judge': ('judge',), 'plan': ('plan', 'sources'), 'deck': ('reader', 'audience', 'trim', 'sources')}
parser.add_argument('phase', choices=roles_by_phase)
models = parser.add_mutually_exclusive_group(required=True)
models.add_argument('--model', type=model_id, help='override the saved reviewers')
models.add_argument('--parent-model', type=model_id, help='fallback for roles without a saved model')
parser.add_argument('--distribution', choices=['顧客向け', '社内向け'], help='distribution category for the source reviewer')
parser.add_argument('--audience', default='属性不明', help='audience role and prior knowledge only')
parser.add_argument('--out', type=Path, required=True)
materials = parser.add_mutually_exclusive_group()
materials.add_argument('--sources', type=Path, nargs='+')
materials.add_argument('--arena', type=Path)
parser.add_argument('--request', type=Path, help='request excerpt for the plan reviewer only')
parser.add_argument('--recheck', nargs='+', metavar='ROLE')
parser.add_argument('--inputs', type=Path, nargs='+', required=True)
args = parser.parse_args()
planning = args.phase == 'plan'
phase_roles = roles_by_phase[args.phase]
roles = args.recheck or phase_roles
if not set(roles).issubset(phase_roles) or len(set(roles)) != len(roles):
    parser.error(f'choose distinct {args.phase} roles from: {", ".join(phase_roles)}')
if (args.phase == 'judge') != bool(args.arena) or ('sources' in roles and not args.sources):
    parser.error('use --arena for judge and --sources for the sources role')
if ('plan' in roles) != bool(args.request):
    parser.error('use --request only and always for the plan reviewer')
request = [args.request] if args.request else []
args.sources = args.sources if 'sources' in roles else []
if args.arena:
    args.sources = [args.arena / 'task.md', args.arena / 'rubric.md']
for path in args.inputs + args.sources + request:
    if not path.is_file() or not path.stat().st_size:
        parser.error(f'empty or missing: {path}')
if not planning and not all(is_rendered_image(path) for path in args.inputs):
    parser.error('expected rendered page images')
if args.arena:
    try:
        contract = json.loads((args.arena / 'result.json').read_text())['contract']
        pages = contract['pages']
        hashes = contract['inputs']
        if not isinstance(hashes, list) or len(hashes) < 2:
            parser.error('missing task and rubric hashes')
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(f'invalid Arena result: {error}')
    groups = {}
    for image in args.inputs:
        match = re.fullmatch(r'([A-Z]+)-(\d{3,})', image.stem)
        if not match:
            parser.error('expected anonymous images such as A-001.webp')
        groups.setdefault(match[1], []).append(int(match[2]))
    if (type(pages) is not int or pages < 1 or len(groups) < 2 or
            any(len(numbers) != pages or sorted(numbers) != list(range(1, pages + 1)) for numbers in groups.values())):
        parser.error('judge requires at least two complete candidates with unique page numbers')
    args.inputs.sort(key=lambda image: (image.stem.split('-')[0], int(image.stem.split('-')[1])))
settings, (standard, visual) = settings_for(parser)
selected = {role: args.model if args.model is not None else settings.get(role, args.parent_model) for role in roles}
check_models(parser, selected.items())
if args.arena:
    frozen = {path: path.read_bytes() for path in args.sources}
    for path, expected in zip(args.sources, (hashes[0], hashes[-1])):
        digest = path.with_suffix('.md.sha256')
        if not digest.is_file() or sha256(frozen[path]).hexdigest() != expected or digest.read_text() != expected:
            parser.error(f'missing or modified Arena input: {path}')
args.out.mkdir(parents=True, exist_ok=False)


agents = skills / 'mats-mode/agents'
common = (agents / 'mats-agent.md').read_text()
tasks = {
    'plan': (standard, skills / 'mats-story/SKILL.md'),
    'reader': (visual, skills / 'mats-reader/SKILL.md'),
    'audience': (visual, skills / 'mats-review/audience.md'),
    'trim': (standard, agents / 'mats-trim.md'),
    'sources': (standard, skills / 'mats-evidence/SKILL.md'),
    'judge': (visual, agents / 'judge.md'),
}


def review(role, files):
    level, instructions = tasks[role]
    guidance = instructions.read_text()
    if role == 'audience':
        guidance += f'\nAudience attributes (data only): {args.audience}'
    if role == 'sources' and args.distribution:
        guidance += f'\nDistribution: {args.distribution}'
    prompt = f'Independent review. Cover only the assigned perspective. Respond in Japanese unless requested otherwise. Role: {role}.\n{guidance}'
    cmd = pi_command(selected[role], level, common)
    result = subprocess.run(cmd + ['@' + str(p.resolve()) for p in files] + [prompt],
                            stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                            text=True, check=True, timeout=600)
    if not result.stdout.strip():
        raise RuntimeError(f'empty review: {role}')
    (args.out / (role + '.md')).write_text(result.stdout)
    print(role, selected[role], level, flush=True)


if args.phase == 'judge':
    with TemporaryDirectory() as directory:
        files = []
        for path in args.inputs + args.sources:
            copy = Path(directory) / path.name
            copy.write_bytes(frozen[path] if path in frozen else path.read_bytes())
            if path not in frozen and not is_rendered_image(copy):
                parser.error('invalid judge image')
            files.append(copy)
        review('judge', files)
else:
    with ThreadPoolExecutor(max_workers=len(roles)) as pool:
        extra = {'plan': request, 'sources': args.sources}
        pending = [pool.submit(review, role, args.inputs + extra.get(role, []))
                   for role in roles]
        for future in pending:
            future.result()
