from dataclasses import dataclass, field

from splin.cli.runner.writer import write
from splin.config import rules_of, select_plugins


@dataclass
class Context:
    fix: bool
    fix_count: int
    plugins: list
    config: object
    formatter: object
    out: object
    cache: object
    changed: list = field(default_factory=list)
    errors_count: int = 0
    files_count: int = 0
    times: dict | None = None
    log: object = None
    rules: dict = field(default_factory=dict)

    def select(self, path):
        if self.config is None:
            return self.plugins, None
        config, filename, plugins = self.config(path)
        return select_plugins(config, plugins, filename), rules_of(config, filename)


def run_files(files, context):
    for index, path in enumerate(files):
        write(path, index, len(files), context)
    return context.errors_count
