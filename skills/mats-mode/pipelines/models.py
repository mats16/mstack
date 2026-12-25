"""Shared Pi role settings for slide generation and review."""
import json
import os
from pathlib import Path
import subprocess


def model_id(value):
    if not value.strip():
        raise ValueError('empty model ID')
    return value


def pi_command(model, level, system):
    return ['pi', '-nt', '-ne', '-nc', '-ns', '-np', '--no-mcp', '--no-session',
            '--system-prompt', system, '--append-system-prompt', 'Use only the assigned role and supplied inputs.',
            '--model', model, '--thinking', level, '-p']


def has_primary_scan(data):
    if not data.startswith(b'\xff\xd8') or not data.endswith(b'\xff\xd9'):
        return False
    offset = 2
    frame = False
    while offset + 4 <= len(data) and data[offset] == 0xff:
        marker = data[offset + 1]
        if marker == 0xff:
            offset += 1
            continue
        size = int.from_bytes(data[offset + 2:offset + 4], 'big')
        if size < 2:
            return False
        offset += 2 + size
        if marker in (0xc0, 0xc1, 0xc2, 0xc3, 0xc5, 0xc6, 0xc7, 0xc9, 0xca, 0xcb, 0xcd, 0xce, 0xcf):
            frame = True
        if marker == 0xda:
            return frame and offset < len(data) - 2
    return False


def is_rendered_image(path):
    data = path.read_bytes()
    suffix = path.suffix.lower()
    if suffix == '.webp':
        return (len(data) > 24 and data.startswith(b'RIFF') and data[8:12] == b'WEBP'
                and int.from_bytes(data[4:8], 'little') == len(data) - 8
                and data[12:16] in (b'VP8 ', b'VP8L', b'VP8X'))
    if suffix == '.png':
        return (data.startswith(b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR') and b'IDAT' in data
                and data.endswith(b'\x00\x00\x00\x00IEND\xaeB`\x82'))
    return suffix in ('.jpg', '.jpeg') and has_primary_scan(data)


def settings_for(parser):
    path = Path(os.getenv('XDG_CONFIG_HOME') or Path.home() / '.config') / 'mstack/models.json'
    try:
        settings = json.loads(path.read_text())
    except FileNotFoundError:
        settings = {}
    except (OSError, ValueError) as error:
        parser.error(str(error))
    levels = {'small': ('low', 'low'), 'medium': ('low', 'medium'), 'large': ('medium', 'high')}
    roles = {'parent', 'reader', 'audience', 'trim', 'plan', 'sources', 'judge'}
    if not isinstance(settings, dict) or settings.keys() - roles - {'budget', 'arena'}:
        parser.error(f'invalid settings: {path}')
    budget = settings.get('budget', 'medium')
    if not isinstance(budget, str) or budget not in levels:
        parser.error(f'invalid budget: {path}')
    runners = settings.get('arena', [])
    if not isinstance(runners, list) or ('arena' in settings and len(runners) < 2):
        parser.error(f'expected at least two arena models: {path}')
    for model in runners + [settings[role] for role in roles & settings.keys()]:
        if not isinstance(model, str) or not model.strip() or '/' not in model:
            parser.error(f'invalid model ID: {path}')
    return settings, levels[budget]


def check_models(parser, selected):
    try:
        listing = subprocess.check_output(['pi', '-ne', '--no-mcp', '-nc', '-ns', '--list-models'], text=True)
    except (OSError, subprocess.CalledProcessError) as error:
        parser.error(str(error))
    available = {f'{row[0]}/{row[1]}': row[-2:] for row in map(str.split, listing.splitlines()) if len(row) == 6}
    for role, model in selected:
        if model not in available:
            matches = [name for name in available if model.casefold() in name.casefold()]
            hint = ', '.join(matches[:5]) or 'see pi --list-models'
            parser.error(f'unknown selector for {role}: {model}; use an exact provider/model ID: {hint}')
        thinking, images = available[model]
        if thinking != 'yes' or (role != 'plan' and images != 'yes'):
            parser.error(f'unavailable or incompatible model for {role}: {model}')
