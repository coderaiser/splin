from dataclasses import dataclass, field

from splin.cli.runner.writer import write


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


def run_files(files, context):
    for index, path in enumerate(files):
        write(path, index, len(files), context)
    return context.errors_count
