import subprocess
from pathlib import Path


def staged_files():
    command = ['git', 'diff', '--cached', '--name-only', '--diff-filter=ACMR']
    output = subprocess.run(command, capture_output=True, text=True, check=True).stdout
    return [Path(line) for line in output.splitlines() if line.endswith('.py')]


def stage(files):
    subprocess.run(['git', 'add', *map(str, files)], capture_output=True, check=True)
