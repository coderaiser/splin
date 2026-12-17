# Splin [![PyPI version][PyPIIMGURL]][PyPIURL] [![Build Status][BuildStatusIMGURL]][BuildStatusURL] [![Coverage Status][CoverageIMGURL]][CoverageURL]

[PyPIURL]: https://pypi.org/project/splin "PyPI"
[PyPIIMGURL]: https://img.shields.io/pypi/v/splin.svg?style=flat
[BuildStatusURL]: https://github.com/coderaiser/splin/actions/workflows/ci.yml "Build Status"
[BuildStatusIMGURL]: https://github.com/coderaiser/splin/actions/workflows/ci.yml/badge.svg
[CoverageURL]: https://coveralls.io/github/coderaiser/splin?branch=master
[CoverageIMGURL]: https://coveralls.io/repos/coderaiser/splin/badge.svg?branch=master&service=github

Code transformer and linter for Python, port of 🐊[**Putout**](https://github.com/coderaiser/putout). It uses [libcst](https://libcst.readthedocs.io), so it keeps the format and the comments of the code.

## Install

```sh
pip install splin
```

## Usage

```py
from splin import splin
from splin.plugins import tapify

code, places = splin(source, plugins=[tapify])
```

- `fix` is on by default. Pass `fix=False` for check mode, where `code` is the input source.
- `fix_count` is the count of fix rounds. The default is 4.
- A place is `Place(rule, message, position)`. `position` has `line` and `column`.

Type helpers live in `splin.types`. The root does not export them:

```py
from splin.types import is_call, is_name
```

## CLI

```sh
splin --fix .
```

| Flag | Default | Meaning |
|------|---------|---------|
| `-h`, `--help` | off | print the help |
| `-v`, `--version` | off | print the version |
| `-f`, `--format` | `progress_bar` | the formatter, see below |
| `-s`, `--staged` | off | add the staged files of the git repository |
| `-t`, `--transform` | none | apply one Replacer: `"from -> to"` |
| `--rulesdir` | none | use more rules from a directory |
| `--fix` | off | apply the fixes. With `--staged`, stage the changed files |
| `--fix-count` | 4 | count of fix rounds |
| `--plugins` | none | more plugins, comma-separated |
| `--fresh` | off | write a fresh cache |
| `--no-cache` | off | turn off the cache |
| `--no-worker` | off | accepted, splin has no worker |
| `--no-config` | off | do not read the config |
| `--no-ci` | off | turn off the CI detection |
| `--raw` | off | print the errors without the `splin:` prefix |

| Code | Meaning |
|------|---------|
| `0` | no place |
| `1` | places stay |
| `2` | staging failed |
| `3` | a path matches no file |
| `5` | unknown formatter |
| `6` | stopped by the user |
| `7` | invalid option |
| `8` | cannot load a plugin |
| `12` | invalid config |
| `13` | unhandled error, for example a syntax error |
| `14` | cannot read the staged files |

The table of all codes is in `splin/exit_codes.py`.

## Config

Put the config in `.splin.toml`, or in `[tool.splin]` of `pyproject.toml`. The default turns `tapify` on for `*.spec.py`:

```toml
plugins = ["tapify", "splin"]
ignore = ["**/fixture/**"]

[rules]
"tapify" = "off"
"splin" = "off"

[match]
"*.spec.py" = { "tapify" = "on" }
```

`ignore` is a list of globs. A file that matches is not linted. The default ignores the fixtures. Your list replaces it:

```toml
ignore = ["**/fixture/**", "build/**"]
```

Environment:

| Variable | Meaning |
|----------|---------|
| `SPLIN_FORMATTER` | the name of the formatter |
| `SPLIN_FILES` | more paths, comma-separated |
| `SPLIN_TIME` | any value but `0` prints the time of the run |
| `SPLIN_PROGRESS_BAR` | `0` turns the bar off |
| `SPLIN_FORMATTER_MEMORY_HEAP` | `1` adds `heap used` and `heap total` to `memory`, it slows the run down |
| `CI` | the default formatter is `stream`, and the cache is off |

## Formatters

The order is: `--format`, then `SPLIN_FORMATTER`, then the CI rule, then `progress_bar`. A dash maps to an underscore, so `progress-bar` works.

| Name | Output |
|------|--------|
| `stream` | one line for each place, at once |
| `dump` | the places of each file, then a summary |
| `progress_bar` | a bar on stderr, then `dump` |
| `json` | one list at the end |
| `json_lines` | one JSON object for each file with places |
| `progress` | `.` or `x` for each file, then `dump` |
| `codeframe` | the line of each place, with a caret |
| `frame` | `codeframe`, then the summary |
| `memory` | `progress_bar` with the rss, then `dump`, then the rss and the time |
| `time` | `dump`, then the time of the run |

## Cache

The cache is the file `.splin-cache.json`. It holds the places of each file. A file is not linted again when its size, its time, and the options are the same. `--no-cache`, `--rulesdir`, `--transform` and `CI` turn it off. `--fresh` writes it again.

## Plugins

### tapify

| Rule | README | Description |
|------|--------|-------------|
| `tapify/add-t-end` | [📖](splin/plugins/tapify/add_t_end/README.md) | Add the missing `t.end()` to a test |
| `tapify/apply-assertions-order` | [📖](splin/plugins/tapify/apply_assertions_order/README.md) | Move a statement after the last assertion before `t.end()` |
| `tapify/convert-deep-equal-to-equal` | [📖](splin/plugins/tapify/convert_deep_equal_to_equal/README.md) | `t.deep_equal(a, 5)` becomes `t.equal(a, 5)` |
| `tapify/convert-equal-to-deep-equal` | [📖](splin/plugins/tapify/convert_equal_to_deep_equal/README.md) | `t.equal(a, [1])` becomes `t.deep_equal(a, [1])` |
| `tapify/convert-equal-to-not-ok` | [📖](splin/plugins/tapify/convert_equal_to_not_ok/README.md) | `t.equal(a, None)` becomes `t.not_ok(a)` |
| `tapify/convert-equal-to-ok` | [📖](splin/plugins/tapify/convert_equal_to_ok/README.md) | `t.equal(a, True)` becomes `t.ok(a)` |
| `tapify/convert-ok-to-not-ok` | [📖](splin/plugins/tapify/convert_ok_to_not_ok/README.md) | `t.ok(not a)` becomes `t.not_ok(a)` |
| `tapify/extract-result-from-assertion` | [📖](splin/plugins/tapify/extract_result_from_assertion/README.md) | `t.equal(f(1), 2)` becomes `result = f(1)` and `t.equal(result, 2)` |
| `tapify/remove-default-messages` | [📖](splin/plugins/tapify/remove_default_messages/README.md) | `t.ok(a, 'should be truthy')` becomes `t.ok(a)` |
| `tapify/remove-only` | [📖](splin/plugins/tapify/remove_only/README.md) | `@test.only('a: b')` becomes `@test('a: b')` |
| `tapify/remove-skip` | [📖](splin/plugins/tapify/remove_skip/README.md) | `@test.skip('a: b')` becomes `@test('a: b')` |
| `tapify/remove-useless-condition` | [📖](splin/plugins/tapify/remove_useless_condition/README.md) | `t.ok(a != None)` becomes `t.ok(a)` |
| `tapify/remove-useless-prefix` | [📖](splin/plugins/tapify/remove_useless_prefix/README.md) | `tapify.test(...)` becomes `test(...)` |
| `tapify/remove-useless-t-end` | [📖](splin/plugins/tapify/remove_useless_t_end/README.md) | Remove the second `t.end()` of a test |
| `tapify/switch-expected-with-result` | [📖](splin/plugins/tapify/switch_expected_with_result/README.md) | `t.equal(expected, a)` becomes `t.equal(a, expected)` |

### splin

The rules of this plugin are off by default.

| Rule | README | Default | Description |
|------|--------|---------|-------------|
| `splin/remove-comments` | [📖](splin/plugins/splin/remove_comments/README.md) | off | Delete every comment |

splin lints itself. The `.splin.toml` of this repository turns the `splin` plugin on, and the default config turns `tapify` on for `*.spec.py`. `poe lint` runs `python -m splin .` before `ruff`. `poe fix:lint` runs `python -m splin --fix .` first.

## Write a rule

A rule is a directory with `__init__.py`, `README.md`, `__init__.spec.py` and `fixture/`.
A Replacer exports `report()`, `replace()` and optional `match()`:

```py
def report():
    return '"result" should be before "expected"'


def replace():
    return {"t.equal(expected, __a)": "t.equal(__a, expected)"}
```

A name that starts with `__` is a placeholder. `match()` gives a guard for a template. The guard gets the values of the placeholders and the path, as in putout:

```py
from splin.plugins.tapify._guards import is_collection


def match():
    return {
        "t.equal(__a, __b)": lambda variables, path: is_collection(variables["__b"]),
    }
```

A template can be a statement. `__body` in the place of a statement matches any count of statements and gives the list of them. A template with `async def` does not match a `def`:

```py
TEMPLATE = "@test(__args)\ndef __name(t):\n    __body"
```

A replacement can be a function. It gets the values and the path. It changes the path in place, or it returns a node that replaces the path. This keeps the blank lines and the comments around the node:

```py
from splin import template


def match():
    return {TEMPLATE: lambda variables, path: not any(map(is_t_end, variables["__body"]))}


def replace():
    return {TEMPLATE: transform}


def transform(variables, path):
    block = path.get("body")
    block.node.body = [*block.node.body, template("t.end()", statement=True)]
```

An Includer exports `report()`, `include()`, optional `filter(path)` and `fix(path)`, as in putout. `include()` gives node names or templates. `filter(path)` keeps the nodes that the rule reports. `fix(path)` changes the node in fix mode:

```py
from splin import template
from splin.plugins.tapify._statements import is_t_end


def report():
    return "'t.end()' is missing at the end of the test"


def include():
    return ["FunctionDef"]


def filter(path):
    return not any(is_t_end(statement) for statement in path.node.body.body)


def fix(path):
    block = path.get("body")
    block.node.body = [*block.node.body, template("t.end()", statement=True)]
```

`splin.operator` has the same functions as `putout.operator`: `compare(path, template)` gives `True` or `False`, and `get_template_values(path, template)` gives a dict with the nodes of the placeholders, or `None` when the template does not match.

Test it with `splin.test`, which uses [tapify](https://github.com/coderaiser/tapify):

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
