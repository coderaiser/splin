from dataclasses import dataclass, field

__all__ = ['Rule', 'load']


@dataclass(frozen=True)
class Rule:
    name: str
    report: object
    replace: object
    match: object
    traverse: object
    include: object
    exclude: object
    filter: object
    fix: object
    options: dict = field(default_factory=dict)
    declare: object = None
    library: str = ''


def _no_guards():
    return {}


def _is_on(state):
    return state not in ('off', False)


def _parse(value):
    if isinstance(value, list):
        state, *rest = value
        return _is_on(state), rest[0] if rest else {}
    return _is_on(value), {}


def _settings(rules, plugin_name, rule_name):
    enabled, options = True, {}
    for key in (plugin_name, f'{plugin_name}/{rule_name}'):
        if key in rules:
            enabled, found = _parse(rules[key])
            options = {**options, **found}
    return enabled, options


def _library_of(plugin, rule_name):
    if rule_name in getattr(plugin, 'anywhere', ()):
        return ''
    return getattr(plugin, 'library', '')


def _rule(plugin, rule_name, module, options):
    return Rule(
        name=f'{plugin.name}/{rule_name}',
        report=getattr(module, 'report', None),
        replace=getattr(module, 'replace', None),
        match=getattr(module, 'match', _no_guards),
        traverse=getattr(module, 'traverse', None),
        include=getattr(module, 'include', None),
        exclude=getattr(module, 'exclude', None),
        filter=getattr(module, 'filter', None),
        fix=getattr(module, 'fix', None),
        options=options,
        declare=getattr(module, 'declare', None),
        library=_library_of(plugin, rule_name),
    )


def load(plugins, rules=None):
    config = rules or {}
    loaded = []
    for plugin in plugins:
        for rule_name, module in plugin.rules.items():
            enabled, options = _settings(config, plugin.name, rule_name)
            if enabled:
                loaded.append(_rule(plugin, rule_name, module, options))
    return loaded
