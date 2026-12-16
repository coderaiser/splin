from dataclasses import dataclass

from splin.cli.runner.writer import write


@dataclass
class Context:
    fix: bool
    fix_count: int
    plugins: list
    config: object
    formatter: object
    out: object
    errors_count: int = 0
    files_count: int = 0


def run_files(files, context):
    for index, path in enumerate(files):
        write(path, index, len(files), context)
    return context.errors_count
