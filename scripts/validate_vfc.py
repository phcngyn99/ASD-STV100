"""Structural checks only; success does not establish teaching quality."""
import re
import sys
from pathlib import Path
from urllib.parse import unquote


def validate(root):
    root = root.resolve()
    errors = []
    entry = root / 'SKILL.md'
    if not entry.is_file():
        return ['missing SKILL.md']
    text = entry.read_text(encoding='utf-8')
    front = re.match(r'^---\n(.*?)\n---(?:\n|$)', text, re.S)
    if not front:
        errors.append('missing YAML frontmatter')
    else:
        fields = dict(re.findall(r'^(name|description):\s*(.+)$', front[1], re.M))
        if fields.get('name', '').strip('"\'') != 'vfc': errors.append('name must be vfc')
        if not fields.get('description', '').strip('"\' '): errors.append('description required')
    for file in root.rglob('*'):
        if not file.is_file(): continue
        if not file.resolve().is_relative_to(root):
            errors.append(f'{file.name}: symlink escapes package'); continue
        if file.suffix not in ('.md', '.html', '.svg', '.json', '.yaml'): continue
        content = file.read_text(encoding='utf-8')
        if re.search(r'/(?:Users|home)/[\w.-]+|[A-Z]:\\Users\\', content): errors.append(f'{file.name}: personal home path')
        if re.search(r'\b(?:TODO|TBD|FIXME)\b', content): errors.append(f'{file.name}: unfinished marker')
        if file.suffix == '.md':
            for target in re.findall(r'\]\(([^)]+)\)', content):
                if re.match(r'(?:https?://|mailto:|#)', target): continue
                target = unquote(target.split('#')[0])
                resolved = (file.parent / target).resolve()
                if not resolved.is_relative_to(root): errors.append(f'{file.name}: reference escapes package: {target}')
                elif not resolved.is_file(): errors.append(f'{file.name}: missing reference: {target}')
    return errors

if __name__ == '__main__':
    root = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'skills/vfc'
    failures = validate(root)
    print('\n'.join(failures) if failures else 'VFC structural checks passed (not behavioral or visual verification).')
    sys.exit(bool(failures))
