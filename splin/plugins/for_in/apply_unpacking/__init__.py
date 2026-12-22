from splin import template
from splin.operator import replace_with
from splin.operator import traverse as walk
from splin.types import is_attribute, is_call, is_dict_comp, is_name, is_tuple

LISTS = ('GeneratorExp', 'ListComp', 'SetComp')


def report(path):
    stars = '**' if is_dict_comp(path.node) else '*'
    return f"Use '{stars}' instead of the second 'for'"


def include():
    return [*LISTS, 'DictComp']


def _last_two(path):
    """The paths of the last two 'for' of the comprehension."""
    outer = path.get('for_in')
    inner = outer.node.inner_for_in
    while inner and inner.inner_for_in:
        outer = outer.get('inner_for_in')
        inner = inner.inner_for_in
    return outer, outer.get('inner_for_in') if inner else None


def _names(path):
    found = []
    walk(path, {'Name': lambda use: found.append(use.node.value)})
    return found


def _source(path):
    """The path of what the inner 'for' walks over, and the names it gives."""
    outer, inner = _last_two(path)
    if not inner or inner.node.ifs or inner.node.asynchronous or outer.node.asynchronous:
        return None
    if is_dict_comp(path.node):
        return _items(path.node, inner)
    item, element = inner.node.target, path.node.elt
    is_same = is_name(item) and is_name(element) and item.value == element.value
    return (inner.get('iter'), [item.value]) if is_same else None


def _items(node, inner):
    """'d' of '{k: v ... for k, v in d.items()}'."""
    target, call = inner.node.target, inner.node.iter
    pair = [node.key, node.value]
    if not is_tuple(target) or not all(is_name(name) for name in pair):
        return None
    if not is_call(call) or call.args or not is_attribute(call.func):
        return None
    names = [name.value for name in pair]
    given = [getattr(element.value, 'value', None) for element in target.elements]
    is_items = call.func.attr.value == 'items' and given == names
    return (inner.get('iter.func.value'), names) if is_items else None


def filter(path):
    found = _source(path)
    if not found:
        return False
    source, names = found
    outer, _ = _last_two(path)
    if outer.node.ifs and is_dict_comp(path.node):
        return False
    used = _names(source)
    for index in range(len(outer.node.ifs)):
        used += _names(outer.get(f'ifs.{index}.test'))
    return not any(name in used for name in names)


def fix(path):
    source, _ = _source(path)
    outer, _ = _last_two(path)
    if is_dict_comp(path.node):
        variables = {'__a': source.node, '__b': outer.node.target, '__c': outer.node.iter}
        replace_with(path, template('{**__a for __b in __c}', variables))
        return
    path.node.elt = template('[*__a for _ in _]', {'__a': source.node}).elt
    outer.node.inner_for_in = None
