# splin [![PyPI version][PyPIIMGURL]][PyPIURL] [![Build Status][BuildStatusIMGURL]][BuildStatusURL] [![Coverage Status][CoverageIMGURL]][CoverageURL]

[PyPIURL]: https://pypi.org/project/splin "PyPI"
[PyPIIMGURL]: https://img.shields.io/pypi/v/splin.svg?style=flat
[BuildStatusURL]: https://github.com/coderaiser/splin/actions/workflows/ci.yml "Build Status"
[BuildStatusIMGURL]: https://github.com/coderaiser/splin/actions/workflows/ci.yml/badge.svg
[CoverageURL]: https://coveralls.io/github/coderaiser/splin?branch=master
[CoverageIMGURL]: https://coveralls.io/repos/coderaiser/splin/badge.svg?branch=master&service=github

Code transformer and linter for Python, port of 🐊[Putout](https://github.com/coderaiser/putout). It uses [libcst](https://libcst.readthedocs.io), so it keeps the format and the comments of the code.

## Install

```sh
pip install splin
```

Python 3.11 or newer.

## Usage

```py
from splin import splin
from splin.plugins import tapify

code, places = splin(source, fix=True, plugins=[tapify])
```

- `fix` is off by default. In check mode, `code` is the input source.
- `fix_count` is the count of fix rounds. The default is 1.
- A place is `Place(rule, message, position)`. `position` has `line` and `column`.

Type helpers live in `splin.types`. The root does not export them:

```py
from splin.types import is_call, is_name
```

## CLI

```sh
splin --fix --fix-count 4 src/
```

| Flag | Default | Meaning |
|------|---------|---------|
| `-h`, `--help` | off | print the help |
| `-v`, `--version` | off | print the version |
| `--fix` | off | apply the fixes |
| `--fix-count` | 4 | count of fix rounds |
| `--plugins` | `tapify` | comma-separated plugins |

| Code | Meaning |
|------|---------|
| `0` | no place |
| `1` | places stay |
| `3` | no files |
| `7` | invalid option |
| `8` | cannot load a plugin |
| `13` | unhandled error, for example a syntax error |

The table of all codes is in `splin/exit_codes.py`.

## Plugins

### tapify

| Rule | README | Description |
|------|--------|-------------|
| `tapify/switch-expected-with-result` | [📖](splin/plugins/tapify/switch_expected_with_result/README.md) | `t.equal(expected, a)` becomes `t.equal(a, expected)` |

## Write a rule

A rule is a directory with `__init__.py`, `README.md`, `<rule>.spec.py` and `fixture/`.
A Replacer exports `report()`, `replace()` and optional `match()`:

```py
def report():
    return '"result" should be before "expected"'


def replace():
    return {"t.equal(expected, __a)": "t.equal(__a, expected)"}
```

A name that starts with `__` is a placeholder. Test it with `splin.test`, which uses [tapify](https://github.com/coderaiser/tapify):

```py
from splin.plugins.tapify import switch_expected_with_result as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test("tapify/switch-expected-with-result: transform")
def _(t):
    t.transform("switch")
    t.end()
```

Operators: `report`, `no_report`, `transform`, `no_transform`. A fixture pair is `fixture/<name>.py` and `fixture/<name>-fix.py`. `UPDATE=1` writes the `-fix` files again.

## Rules for the code of splin

- Only `splin.babel` imports `libcst`. The spec `boundaries.spec.py` and the ruff rule `TID251` enforce this.
- The source has no comments. The spec `no_comments.spec.py` enforces this.
- Every export of `babel` and `types` has a user. The spec `used.spec.py` enforces this.
- Coverage is 100% for lines and branches.

## Development

Install the dependencies with `uv sync`.

Run every task with [Poe the Poet](https://poethepoet.natn.io): `uv run poe <task>`.

| Task | Action |
|------|--------|
| `poe test` | run all specs once |
| `poe test:no-worker` | run all specs in the main process |
| `poe coverage` | run specs with coverage, fail below 100% |
| `poe types` | check types for the project and the public API |
| `poe lint` | check style and errors, change no file |
| `poe fix:lint` | fix errors, format the code |
| `poe patch` | check, then release a patch version |
| `poe minor` | check, then release a minor version |
| `poe major` | check, then release a major version |

A release task runs the checks, then bumps the version,
updates `CHANGELOG.md`, builds, commits, tags `vMAJOR.MINOR.PATCH`, and pushes.
The tag starts the `Release` workflow. The workflow publishes to PyPI
([Trusted Publishing](https://docs.pypi.org/trusted-publishers/)) and creates
the GitHub Release from the changelog entry.

Commit messages use `<type>: <scope>: <message>`. Types: `feature`, `fix`,
`performance`, `refactor`, `documentation`, `test`, `chore`.

# License

MIT
