import json
import re
import tomllib
from pathlib import Path

PATH_PATTERN = re.compile(r'[A-Za-z0-9_-]+')

RULES = ('rules',)
SYSTEM = ('parser', 'system')
_HEADER = re.compile(r'^\s*\[{1,2}\s*([^\]]+?)\s*\]{1,2}\s*(#.*)?$')


class RulerError(Exception):
    @classmethod
    def cannot_edit(cls, path):
        return cls(f'{path}: cannot edit this config, change it by hand')


def is_ruler(args):
    return any((args.enable, args.disable, args.enable_all, args.disable_all, args.match))


def _target():
    path = Path('pyproject.toml')
    if Path('.splin.toml').is_file() or not path.is_file():
        return Path('.splin.toml'), ()
    if 'splin' in tomllib.loads(path.read_text()).get('tool', {}):
        return path, ('tool', 'splin')
    return Path('.splin.toml'), ()


def _key(name):
    return name if PATH_PATTERN.fullmatch(name) else json.dumps(name)


def _value(value):
    if isinstance(value, dict):
        pairs = ', '.join(f'{_key(key)} = {_value(item)}' for key, item in value.items())
        return f'{{{pairs}}}'
    if isinstance(value, list):
        return f'[{", ".join(map(_value, value))}]'
    return json.dumps(value)


def _table(header, table):
    lines = [f'{_key(key)} = {_value(value)}\n' for key, value in table.items()]
    return f'[{header}]\n{"".join(lines)}' if lines else ''


def _is_owned(header, prefix):
    parts = [part.strip().strip('"\'') for part in header.split('.')]
    depth = len(prefix)
    return tuple(parts[:depth]) == prefix and parts[depth : depth + 1] in (['rules'], ['match'])


def _strip(text, prefix):
    kept, is_skipped = [], False
    for line in text.splitlines(keepends=True):
        header = _HEADER.match(line)
        if header:
            is_skipped = _is_owned(header[1], prefix)
        if not is_skipped:
            kept.append(line)
    return ''.join(kept)


def _section(data, prefix):
    for part in prefix:
        data = data.get(part, {})
    return data


def _edit(change):
    path, prefix = _target()
    text = path.read_text() if path.is_file() else ''
    try:
        data = tomllib.loads(text)
        section = _section(data, prefix)
        rules, match = change(dict(section.get('rules', {})), dict(section.get('match', {})))
        dotted = '.'.join((*prefix, ''))
        tables = [_table(f'{dotted}rules', rules), _table(f'{dotted}match', match)]
        blocks = [_strip(text, prefix).rstrip('\n'), *(table.rstrip('\n') for table in tables)]
        result = '\n\n'.join(block for block in blocks if block) + '\n'
        written = _section(tomllib.loads(result), prefix)
    except (tomllib.TOMLDecodeError, AttributeError) as error:
        raise RulerError.cannot_edit(path) from error
    expected = (rules, match)
    if (written.get('rules', {}), written.get('match', {})) != expected:
        raise RulerError.cannot_edit(path)
    path.write_text(result)


def _with_state(value, state):
    if isinstance(value, list):
        return [state, *value[1:]]
    return state


def toggle(*, enable=None, disable=None, places=(), enable_all=None):
    def change(rules, match):
        state = 'on' if enable or enable_all else 'off'
        names = [enable or disable] if enable or disable else [*rules, *places]
        for name in names:
            if name not in SYSTEM:
                rules[name] = _with_state(rules.get(name), state)
        return rules, match

    _edit(change)


def match_rules(glob):
    def change(rules, match):
        merged = {**match.get(glob, {}), **rules}
        return {}, {**match, glob: merged} if merged else match

    _edit(change)
