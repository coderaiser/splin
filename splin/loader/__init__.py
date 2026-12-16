from dataclasses import dataclass

__all__ = ["Rule", "load"]


@dataclass(frozen=True)
class Rule:
    name: str
    report: object
    replace: object
    match: object


def _no_guards():
    return {}


def load(plugins):
    return [
        Rule(
            name=f"{plugin.name}/{rule_name}",
            report=module.report,
            replace=module.replace,
            match=getattr(module, "match", _no_guards),
        )
        for plugin in plugins
        for rule_name, module in plugin.rules.items()
    ]
