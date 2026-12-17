from dataclasses import dataclass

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


def _no_guards():
    return {}


def load(plugins):
    return [
        Rule(
            name=f'{plugin.name}/{rule_name}',
            report=module.report,
            replace=getattr(module, 'replace', None),
            match=getattr(module, 'match', _no_guards),
            traverse=getattr(module, 'traverse', None),
            include=getattr(module, 'include', None),
            exclude=getattr(module, 'exclude', None),
            filter=getattr(module, 'filter', None),
            fix=getattr(module, 'fix', None),
        )
        for plugin in plugins
        for rule_name, module in plugin.rules.items()
    ]
