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
- `rules` turns a rule on or off and gives it options, as in putout. A key is a plugin name or `plugin/rule`. A value is `'on'`, `'off'`, `True`, `False` or `['on', {options}]`. The config of a rule wins over the config of its plugin, and their options merge.
- A place is `Place(rule, message, position)`. `position` has `line` and `column`.

Type helpers live in `splin.types`. The root does not export them:

```py
from splin.types import isCall, isName
```

Rules take options:

```py
from splin import splin
from splin.plugins import boundaries

options = {"package": "splin", "layer": "cli", "allowed": {"cli": {""}}, "external": {}, "public": {}}
rules = {"boundaries": ["on", options]}
code, places = splin(source, fix=False, plugins=[boundaries], rules=rules)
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
| `--fix-count` | 10 | count of fix rounds |
| `--plugins` | none | more plugins, comma-separated |
| `--fresh` | off | write a fresh cache |
| `--no-cache` | off | turn off the cache |
| `--enable`, `--disable` | none | turn a rule on or off in the config |
| `--enable-all` | off | turn on the rules that are off or report |
| `--disable-all` | off | turn off the rules that report |
| `--match` | none | move the rules of the config to `match` for a glob |
| `-i`, `--interactive` | off | choose the formatter |
| `--no-worker` | off | accepted, splin has no worker |
| `--no-config` | off | do not read the config |
| `--no-ci` | off | turn off the CI detection |
| `--raw` | off | print the errors without the `🐊` prefix and color |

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
| `10` | a toggle with `--fix` |
| `11` | `--enable-all` or `--disable-all` with no path |
| `12` | invalid config |
| `13` | unhandled error |
| `14` | cannot read the staged files |
| `15` | `--interactive` was canceled |

The table of all codes is in `splin/exit_codes.py`.

## Config

Put the config in `.splin.toml`, or in `[tool.splin]` of `pyproject.toml`. The default turns `tapify` on for `*.spec.py`, and `imports/apply-all` on for `__init__.py`, where imports are re-exports:

```toml
plugins = ["tapify", "splin", "remove_useless_comments", "remove_breakpoint", "remove_useless_continue", "imports", "arguments", "variables", "for_in", "declare_before_reference", "asyncio", "conditions", "returns", "remove_unreachable_code", "merge_duplicate_functions", "types", "classes", "errors", "dicts", "strings", "functions", "files", "literals", "transformers", "huggingface_hub", "fastapi", "django", "unittest", "datetime", "subprocess", "numpy", "torch", "pandas", "type_checker", "logical_expressions", "assignment", "math", "remove_print", "regexp"]
ignore = ["**/fixture/**", "**/venv/**", "**/env/**", "**/node_modules/**", "**/build/**", "**/dist/**", "**/site-packages/**"]

[rules]
"tapify" = "off"
"splin" = "off"
"imports/apply-all" = "off"
"types/apply-isinstance" = "off"
"remove-print" = "off"

[match]
"*.spec.py" = { "tapify" = "on" }
"__init__.py" = { "imports/apply-all" = "on", "imports/remove-unused" = "off", "imports/remove-useless-alias" = "off" }
```

`ignore` is a list of globs. A file that matches is not linted. A `**/` at the start also matches the root, as in putout. The default ignores the fixtures, virtual environments, dependencies and build output at any depth. Your list replaces it:

```toml
ignore = ["**/fixture/**", "**/venv/**", "gen/**"]
```

splin reads the configs of all parent directories of a file. A nearer config wins, its tables merge with the parent ones. A glob with `/` is relative to the directory of its config. An unknown key is an error.

The options of a rule can hold `exclude`: a node type or a template, or a list of them. A node that matches is not reported and not fixed:

```toml
[rules]
"conditions/apply-in" = ["on", { exclude = "x == 1 or x == 2" }]
```

Environment:

| Variable | Meaning |
|----------|---------|
| `SPLIN_FORMATTER` | the name of the formatter |
| `SPLIN_FILES` | more paths, comma-separated |
| `SPLIN_TIME` | any value but `0` prints the time of each rule and of the run |
| `DEBUG` | `splin:runner` prints the time of each rule for each file |
| `SPLIN_PROGRESS_BAR` | `0` turns the bar off |
| `SPLIN_FORMATTER_MEMORY_HEAP` | `1` adds `heap used` and `heap total` to `memory`, it slows the run down |
| `CI` | the default formatter is `stream`, and the cache is off |

## Plugins

- 🌱[tapify](https://github.com/coderaiser/splin/tree/master/splin/plugins/tapify#readme)
- 🌱[splin](https://github.com/coderaiser/splin/tree/master/splin/plugins/splin#readme)
- 🌱[remove_useless_comments](https://github.com/coderaiser/splin/tree/master/splin/plugins/remove_useless_comments#readme)
- 🌱[remove_breakpoint](https://github.com/coderaiser/splin/tree/master/splin/plugins/remove_breakpoint#readme)
- 🌱[remove_useless_continue](https://github.com/coderaiser/splin/tree/master/splin/plugins/remove_useless_continue#readme)
- 🌱[imports](https://github.com/coderaiser/splin/tree/master/splin/plugins/imports#readme)
- 🌱[arguments](https://github.com/coderaiser/splin/tree/master/splin/plugins/arguments#readme)
- 🌱[variables](https://github.com/coderaiser/splin/tree/master/splin/plugins/variables#readme)
- 🌱[for_in](https://github.com/coderaiser/splin/tree/master/splin/plugins/for_in#readme)
- 🌱[declare_before_reference](https://github.com/coderaiser/splin/tree/master/splin/plugins/declare_before_reference#readme)
- 🌱[asyncio](https://github.com/coderaiser/splin/tree/master/splin/plugins/asyncio#readme)
- 🌱[conditions](https://github.com/coderaiser/splin/tree/master/splin/plugins/conditions#readme)
- 🌱[returns](https://github.com/coderaiser/splin/tree/master/splin/plugins/returns#readme)
- 🌱[remove_unreachable_code](https://github.com/coderaiser/splin/tree/master/splin/plugins/remove_unreachable_code#readme)
- 🌱[merge_duplicate_functions](https://github.com/coderaiser/splin/tree/master/splin/plugins/merge_duplicate_functions#readme)
- 🌱[types](https://github.com/coderaiser/splin/tree/master/splin/plugins/types#readme)
- 🌱[type-checker](https://github.com/coderaiser/splin/tree/master/splin/plugins/type_checker#readme)
- 🌱[classes](https://github.com/coderaiser/splin/tree/master/splin/plugins/classes#readme)
- 🌱[errors](https://github.com/coderaiser/splin/tree/master/splin/plugins/errors#readme)
- 🌱[dicts](https://github.com/coderaiser/splin/tree/master/splin/plugins/dicts#readme)
- 🌱[strings](https://github.com/coderaiser/splin/tree/master/splin/plugins/strings#readme)
- 🌱[functions](https://github.com/coderaiser/splin/tree/master/splin/plugins/functions#readme)
- 🌱[files](https://github.com/coderaiser/splin/tree/master/splin/plugins/files#readme)
- 🌱[literals](https://github.com/coderaiser/splin/tree/master/splin/plugins/literals#readme)
- 🌱[transformers](https://github.com/coderaiser/splin/tree/master/splin/plugins/transformers#readme)
- 🌱[huggingface_hub](https://github.com/coderaiser/splin/tree/master/splin/plugins/huggingface_hub#readme)
- 🌱[fastapi](https://github.com/coderaiser/splin/tree/master/splin/plugins/fastapi#readme)
- 🌱[django](https://github.com/coderaiser/splin/tree/master/splin/plugins/django#readme)
- 🌱[unittest](https://github.com/coderaiser/splin/tree/master/splin/plugins/unittest#readme)
- 🌱[datetime](https://github.com/coderaiser/splin/tree/master/splin/plugins/datetime#readme)
- 🌱[subprocess](https://github.com/coderaiser/splin/tree/master/splin/plugins/subprocess#readme)
- 🌱[numpy](https://github.com/coderaiser/splin/tree/master/splin/plugins/numpy#readme)
- 🌱[torch](https://github.com/coderaiser/splin/tree/master/splin/plugins/torch#readme)
- 🌱[pandas](https://github.com/coderaiser/splin/tree/master/splin/plugins/pandas#readme)
- 🌱[logical-expressions](https://github.com/coderaiser/splin/tree/master/splin/plugins/logical_expressions#readme)
- 🌱[assignment](https://github.com/coderaiser/splin/tree/master/splin/plugins/assignment#readme)
- 🌱[math](https://github.com/coderaiser/splin/tree/master/splin/plugins/math#readme)
- 🌱[remove-print](https://github.com/coderaiser/splin/tree/master/splin/plugins/remove_print#readme)
- 🌱[regexp](https://github.com/coderaiser/splin/tree/master/splin/plugins/regexp#readme)

Not default. Import it and pass it to `splin(source, plugins=[...])`:

- 🌱[boundaries](https://github.com/coderaiser/splin/tree/master/splin/plugins/boundaries#readme)

## External plugins

A name in `plugins` or `--plugins` is searched in this order: `splin.plugins`, the entry points of the group `splin.plugins`, the package `splin_plugin_<name>`, and the codemods of `~/.splin`. A codemod is `~/.splin/<name>.py` with one rule, or `~/.splin/<name>/__init__.py` with a plugin.

## Formatters

After `--fix`, splin runs `ruff format` one time on the changed files, when the project has a ruff config and `ruff` is installed.

The order is: `--format`, then `SPLIN_FORMATTER`, then the CI rule, then `progress_bar`. A dash maps to an underscore, so `progress-bar` works.

| Name | Output |
|------|--------|
| `stream` | as `dump`, each file at once |
| `dump` | the places of each file, then a summary |
| `progress_bar` | a bar on stderr in a terminal, for more than 10 files, then `dump` |
| `json` | `errors`, `filesCount` and `errorsCount` at the end |
| `json_lines` | one JSON object for each file |
| `progress` | the percent, then `dump` |
| `codeframe` | the lines around each place, with a caret, then the summary |
| `frame` | the percent, then `codeframe` |
| `memory` | `progress_bar` with the rss, then `dump`, then the rss and the time |
| `time` | `dump`, then the time of the run |

## Cache

The cache is the directory `.splin_cache`, it ignores itself for git. It holds the places of each file. A file is not linted again when its size, its time, and the options are the same. `--no-cache`, `--rulesdir`, `--transform` and `CI` turn it off. `--fresh` writes it again. `--fix` and a plain run share the cache: a run with `--fix` leaves the places of the fixed file, and a plain run right after it does not lint the file again. A run with `--fix` takes from the cache only a file with no places, because the places of a plain run can be fixed.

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

`__args` in the place of call arguments matches any count of them and gives the list of them. A replacement string can use it again, and it puts the arguments back, with the keywords:

```py
def replace():
    return {"t.equal(__args, None)": "t.not_ok(__args)"}
```

A template can be a statement. `__body` in the place of a statement matches any count of statements and gives the list of them. `*__a` in the place of a star parameter matches a `*args` parameter and gives it, and `**__b` does the same for `**kwargs`. They are separate from `__args`. A template with no star parameter also matches a function that has one, so use `exclude()` to skip it. A template with `async def` does not match a `def`:

```py
TEMPLATE = "@test(__args)\ndef __name(t):\n    __body"
```

A replacement can be a function. It gets the values and the path. It changes the path in place, or it returns a node or a template string that replaces the path. This keeps the blank lines and the comments around the node:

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

An Includer exports `report()`, `include()`, optional `exclude()`, `filter(path)` and `fix(path)`, as in putout. `include()` gives node names or templates. `exclude()` gives node names or templates too: a node that matches one of them is not reported. `filter(path)` keeps the nodes that the rule reports. `fix(path)` changes the node in fix mode:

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

A Declarator exports only `declare()`, as in putout. `declare()` gives a dict: the key is a name, the value is the code that declares it. The runner reports a name that the code uses but does not define: `Declare 'compare', it referenced but not defined`. In fix mode the runner puts the declaration at the top of the module, one time for each name:

```py
def declare():
    return {
        "compare": "from splin.operator import compare",
        "remove": "from splin.operator import remove",
    }
```

`splin.operator` has the same functions as `putout.operator`: `compare(path, template)` gives `True` or `False`, and `get_template_values(path, template)` gives a dict with the nodes of the placeholders, or `None` when the template does not match.

As in `putout.operator`: `extract(node)` gives the name, the value or the dotted name, `is_simple(node)` is true for a name, a literal and an attribute, `replace_with_multiple(path, nodes)` puts several statements in the place of one, `get_path_after_imports(body)` gives the first statement after the imports. A path has `find`, `find_parent`, `get_prev_sibling` and `get_next_sibling`, as in Babel.

Test it with `splin.test`, which uses [tapify](https://github.com/coderaiser/tapify). Install it with the `test` extra: `pip install "splin[test]"`.

```py
from splin.plugins.tapify import switch_expected_with_result as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test("tapify/switch-expected-with-result: transform")
def _(t):
    t.transform("switch")
    t.end()
```

Operators: `report`, `no_report`, `transform`, `no_transform`. A fixture pair is `fixture/<name>.py` and `fixture/<name>-fix.py`. `UPDATE=1` writes the `-fix` files again. As in `@putout/test`, `transform` fails when the code does not change: use `no_transform`.

`transform(name, output)` compares with a string, without a `-fix` file. `report`, `no_report`, `transform` and `no_transform` take a list of extra plugins as the last argument.

`no_report_after_transform(name)` checks that the rule reports nothing after the fix. `no_report_after_transform_with_options(name, options)` does the same with options.

Operators for source in a string: `report_code(source, message)`, `no_report_code(source)`, `transform_code(source, output)`, `no_transform_code(source)`.

Operators for options, as in `@putout/test`: `report_with_options(name, message, options)`, `no_report_with_options(name, options)`, `transform_with_options(name, options)`, `no_transform_with_options(name, options)`. `options` is what the rule gets in `options`. The helper sets it with `{plugin.name: ["on", options]}`, so every rule of the plugin gets it.

### Options

`traverse`, `report` and `fix` get `options` when they name it as a parameter. `report` can also name `path`:

```py
def report(path, options):
    return options["message"]


def traverse(*, push, options):
    def visit(path):
        if path.node.func.value == options["name"]:
            push(path)

    return {"Call": visit}


def fix(path, options):
    path.node.func.value = options["rename"]
```

A rule that names no `options` works as before. A rule with no `fix` reports in fix mode and keeps the code.

## Rules for the code of splin

- Only `splin.babel` imports `libcst`. The spec `boundaries.spec.py` runs the [boundaries](splin/plugins/boundaries#readme) plugin over the source with the table of layers of splin, and the ruff rule `TID251` enforces this too.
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
| `poe types` | check types for the public API |
| `poe lint` | check style and errors, change no file |
| `poe fix:lint` | fix errors, format the code |
| `poe patch` | check, then release a patch version |
| `poe minor` | check, then release a minor version |
| `poe major` | check, then release a major version |

A release task is run by [wisdom](https://github.com/coderaiser/wisdom): it runs the checks
(the `wisdom` task), bumps the version in `pyproject.toml`, updates `ChangeLog`,
runs `uv lock && uv build` (the `wisdom:build` task), commits, tags `vMAJOR.MINOR.PATCH`,
pushes and creates the GitHub Release. The tag starts the `Release` workflow, which publishes
to PyPI ([Trusted Publishing](https://docs.pypi.org/trusted-publishers/)).

Commit messages use `<type>: <scope>: <message>`. Types: `feature`, `fix`,
`performance`, `refactor`, `documentation`, `test`, `chore`.

# License

MIT
