from splin.types import is_import, is_name


def _dotted(node):
    if is_name(node):
        return node.value
    return f'{_dotted(node.value)}.{node.attr.value}'


def _edges(node):
    if is_import(node):
        return [(_dotted(alias.name), None) for alias in node.names]
    if node.relative:
        return []
    module = _dotted(node.module)
    if not isinstance(node.names, list):
        return [(module, None)]
    return [(module, alias.name.value) for alias in node.names]


def _target(module, name, settings):
    parts = module.split('.')
    if parts[0] != settings['package']:
        return None
    if len(parts) == 1:
        return (name if name in settings['allowed'] else ''), None
    layer, *files = parts[1:]
    return layer, (files[0] if files else None)


def _label(layer):
    return layer or 'root'


def _problems_of(module, name, settings):
    layer = settings['layer']
    found = []
    top = module.split('.')[0]
    inside = settings['external'].get(top)
    if inside is not None and layer not in inside:
        found.append(f'Import "{top}" only inside: {", ".join(inside)}')
    target = _target(module, name, settings)
    if target is None:
        return found
    target, file = target
    public = settings.get('public', {}).get(target, ())
    if target != layer and target not in settings['allowed'].get(layer, ()):
        found.append(f'Layer "{_label(layer)}" must not import layer "{_label(target)}"')
    if target != layer and file is not None and file not in public:
        found.append(f'Do not import a private file of "{_label(target)}"')
    return found


def _problems(node, options):
    if options.get('layer') is None:
        return []
    return [
        problem for module, name in _edges(node) for problem in _problems_of(module, name, options)
    ]


def report(path, options):
    return '; '.join(_problems(path.node, options))


def traverse(*, push, options):
    def visit(path):
        if _problems(path.node, options):
            push(path)

    return {'Import': visit, 'ImportFrom': visit}
