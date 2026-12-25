# splin

Rules for the code of splin.

## Rules

- ✅ [add-path-arg-to-filter](#add-path-arg-to-filter)
- ✅ [add-path-arg-to-fix](#add-path-arg-to-fix)
- ✅ [add-path-arg-to-match](#add-path-arg-to-match)
- ✅ [add-path-arg-to-visitors](#add-path-arg-to-visitors)
- ✅ [add-push-arg](#add-push-arg)
- ✅ [add-test-args](#add-test-args)
- ✅ [add-traverse-args](#add-traverse-args)
- ✅ [apply-camel-case](#apply-camel-case)
- ✅ [apply-compare-any](#apply-compare-any)
- ✅ [apply-declare](#apply-declare)
- ✅ [apply-fixture-name-to-message](#apply-fixture-name-to-message)
- ✅ [apply-insert-after](#apply-insert-after)
- ✅ [apply-plugin-order](#apply-plugin-order)
- ✅ [apply-remove](#apply-remove)
- ✅ [apply-type-check](#apply-type-check)
- ✅ [apply-transform-with-options](#apply-transform-with-options)
- ✅ [check-match](#check-match)
- ✅ [check-replace-code](#check-replace-code)
- ✅ [convert-include-to-traverse](#convert-include-to-traverse)
- ✅ [convert-match-to-function](#convert-match-to-function)
- ✅ [convert-replace-to-function](#convert-replace-to-function)
- ✅ [convert-replace-to-traverse](#convert-replace-to-traverse)
- ✅ [convert-replace-with](#convert-replace-with)
- ✅ [convert-replacer-to-includer](#convert-replacer-to-includer)
- ✅ [convert-report-to-function](#convert-report-to-function)
- ✅ [convert-traverse-to-include](#convert-traverse-to-include)
- ✅ [convert-traverse-to-replace](#convert-traverse-to-replace)
- ✅ [declare](#declare)
- ✅ [includer](#includer)
- ✅ [remove-empty-object-from-transform](#remove-empty-object-from-transform)
- ✅ [remove-useless-match](#remove-useless-match)
- ✅ [replace-test-message](#replace-test-message)
- ✅ [shorten-path-get](#shorten-path-get)
- ✅ [simplify-replace-template](#simplify-replace-template)
- ✅ [apply-report](#apply-report);
- ✅ [check-declare](#check-declare);
- ✅ [declare-path-variable](#declare-path-variable);
- ✅ [apply-name-to-is-identifier](#apply-name-to-is-identifier);
- ✅ [apply-rename](#apply-rename);

## convert-report-to-function

> 'report' should be a function

### ❌ Incorrect

```py
report = 'Remove the comment'
```

### ✅ Correct

```py
def report():
    return 'Remove the comment'
```

## convert-match-to-function

> 'match' should be a function

### ❌ Incorrect

```py
match = {'t.end()': is_last}
```

### ✅ Correct

```py
def match():
    return {'t.end()': is_last}
```

## convert-replace-to-function

> 'replace' should be a function

### ❌ Incorrect

```py
replace = {'t.end()': 'x'}
```

### ✅ Correct

```py
def replace():
    return {'t.end()': 'x'}
```

## includer

> Includer functions should return an array

### ❌ Incorrect

```py
include = ['FunctionDef']
```

### ✅ Correct

```py
def include():
    return ['FunctionDef']
```

## declare

> Declare a name the code references but never defines: insert the import for it

### ❌ Incorrect

```py
def match():
    return {'x': lambda path: compare(path.node, 'y')}
```

### ✅ Correct

```py
from splin.operator import compare
def match():
    return {'x': lambda path: compare(path.node, 'y')}
```

## shorten-path-get

> Shorten `path.get()`: it takes a dotted path

### ❌ Incorrect

```py
block = path.get('body').get('body')
```

### ✅ Correct

```py
block = path.get('body.body')
```

## add-path-arg-to-filter

> Add the `path` argument to `filter()`: the runner calls it with the path of the node

### ❌ Incorrect

```py
def filter():
    return True
```

### ✅ Correct

```py
def filter(path):
    return True
```

## add-path-arg-to-fix

> Add the `path` argument to `fix()` when it uses `path`: the runner calls it with the path of the node

### ❌ Incorrect

```py
def fix():
    path.remove()
```

### ✅ Correct

```py
def fix(path):
    path.remove()
```

## add-path-arg-to-match

> Add `variables` and `path` arguments to the functions of `match()` and `replace()`: the runner calls them with both

### ❌ Incorrect

```py
def match():
    return {'t.end()': lambda variables: True}
```

### ✅ Correct

```py
def match():
    return {'t.end()': lambda variables, path: True}
```

## add-path-arg-to-visitors

> Add the `path` argument to the visitors of `traverse()` when they use `path`: the runner calls them with the path of the node

### ❌ Incorrect

```py
def traverse(*, push):
    return {'Call': lambda: print(path)}
```

### ✅ Correct

```py
def traverse(*, push):
    return {'Call': lambda path: print(path)}
```

## apply-fixture-name-to-message

> Apply the name of the fixture to the title of the test: the title ends with `: <fixture>`

### ❌ Incorrect

```py
@test('flatlint: convert-comma-to-semicolon: no report: xxx')
def _(t):
    t.no_report('array')
    t.end()
```

### ✅ Correct

```py
@test('flatlint: convert-comma-to-semicolon: no report: array')
def _(t):
    t.no_report('array')
    t.end()
```

## apply-type-check

Use a checker from `splin.types` instead of a comparison of `type_of()` with a string, as [putout/apply-type-check](https://github.com/coderaiser/putout/tree/master/packages/plugin-putout) does

### ❌ Incorrect

```py
type_of(node) == "ImportStar"
babel.type_of(node) == "Expr"
```

### ✅ Correct

```py
isImportStar(node)
isExpr(node)
```

## apply-plugin-order

The functions of the plugin come first, utilities come below them. Constants stay at the top. A utility that the module calls on import stays too.

### ❌ Incorrect

```py
def _is_name(node):
    return node.value == 'a'


def report():
    return 'Use call'
```

### ✅ Correct

```py
def report():
    return 'Use call'


def _is_name(node):
    return node.value == 'a'
```

## apply-remove

> Use `remove(path)` instead of `path.remove()`: the function from `splin.operator` works in the same way for all plugins

### ❌ Incorrect

```py
def fix(path):
    path.remove()
```

### ✅ Correct

```py
def fix(path):
    remove(path)
```

## apply-transform-with-options

> Use `t.transform_with_options()` instead of `t.transform()`

When the options dict is not empty and its first value is a literal, the call has options. Without options, `t.transform_with_options()` is just `t.transform()`.

### ❌ Incorrect

```py
t.transform('xxx', {'a': 'b'})
t.transform_with_options('xxx')
```

### ✅ Correct

```py
t.transform_with_options('xxx', {'a': 'b'})
t.transform('xxx')
```

## check-match

> Check that every template of `match()` is in `replace()`

### ❌ Incorrect

```py
def match():
    return {'t.end()': is_last}


def replace():
    return {'t.equal(__a)': transform}
```

### ✅ Correct

```py
def match():
    return {'t.end()': is_last}


def replace():
    return {'t.end()': transform}
```

## add-push-arg

> Add the `push` argument to `traverse()` when it uses `push`

### ❌ Incorrect

```py
def traverse():
    return {'Call': lambda path: push(path)}
```

### ✅ Correct

```py
def traverse(*, push):
    return {'Call': lambda path: push(path)}
```

## add-traverse-args

> Add `push`, `store`, `list_store`, `path_store` or `options` to `traverse()` when it uses one of them without declaring it

### ❌ Incorrect

```py
def traverse():
    def visit(path):
        push(path)

    return {'Call': visit}
```

### ✅ Correct

```py
def traverse(*, push):
    def visit(path):
        push(path)

    return {'Call': visit}
```

## convert-replace-to-traverse

> Use `traverse` instead of `replace` when using `fix`

### ❌ Incorrect

```py
def replace():
    return {'t.end()': 'x'}


def fix(path):
    path.remove()
```

### ✅ Correct

```py
def traverse():
    return {'t.end()': 'x'}


def fix(path):
    path.remove()
```

## apply-compare-any

> Use `compare_any()` instead of `or` with `compare()`

The rule joins calls of `compare()` on the same node. It adds one more template to an existing `compare_any()` that has a list of templates.

### ❌ Incorrect

```py
compare(path, 'const __a = __b') or compare(path, 'let __a = __b')
```

### ✅ Correct

```py
compare_any(path, ['const __a = __b', 'let __a = __b'])
```

## apply-declare

> Use `Declarator` instead of `operator.declare()`

The rule works when the module imports `declare` with `from splin.operator import declare`, and the module assigns `report`, `traverse` and `fix` from the same rule. It removes the import and the assignments.

### ❌ Incorrect

```py
from splin.operator import declare

DECLARATIONS = {'compare': 'from splin.operator import compare'}

_rule = declare(DECLARATIONS)

report = _rule.report
traverse = _rule.traverse
fix = _rule.fix
```

### ✅ Correct

```py
DECLARATIONS = {'compare': 'from splin.operator import compare'}


def declare():
    return DECLARATIONS
```

## remove-empty-object-from-transform

> Avoid useless empty dict passed to `t.transform()`

### ❌ Incorrect

```py
t.transform('xxx', {})
```

### ✅ Correct

```py
t.transform('xxx')
```

## remove-useless-match

> Avoid useless `match()`

### ❌ Incorrect

```py
def match():
    return {
        't.end()': lambda variables, path: True,
        't.ok(__a)': is_ok,
    }
```

### ✅ Correct

```py
def match():
    return {
        't.ok(__a)': is_ok,
    }
```

## simplify-replace-template

> Simplify replace template

### ❌ Incorrect

```py
def replace():
    return {
        't.end()': lambda variables, path: 'x()',
    }
```

### ✅ Correct

```py
def replace():
    return {
        't.end()': 'x()',
    }
```

## convert-traverse-to-replace

> Use `replace` instead of `traverse` when it only replaces templates

The rule works when every entry of `traverse()` is a template with a string for the replacement, and the module has no `fix`. A visitor function takes `path`, but a replacer function takes `variables` and `path`, so the rule leaves the functions as they are.

### ❌ Incorrect

```py
def traverse():
    return {'f(__a)': 'g(__a)'}
```

### ✅ Correct

```py
def replace():
    return {'f(__a)': 'g(__a)'}
```

## convert-replacer-to-includer

> Use `includer` instead of `replacer`

The rule works when `replace()` only returns a dict, and every key is a string that equals its value. Such a replacer changes nothing, so it only finds nodes. The rule moves the keys to `include()` and adds an empty `fix()`, unless the module has one.

### ❌ Incorrect

```py
def replace():
    return {
        'f(__a)': 'f(__a)',
    }
```

### ✅ Correct

```py
def fix(path):
    pass


def include():
    return ['f(__a)']
```

## ❌ Incorrect

```py
DECLARATIONS = {
    'compare': 'from splin.operator import',
}
```

### ✅ Correct

```py
DECLARATIONS = {
    'compare': 'from splin.operator import compare',
}
```

## check-replace-code

> Check that the templates of `replace()` are valid

The rule checks every entry of `replace()` where the key and the value are strings. It reports:

- a key or a value that is not valid Python, with the position of the error;
- a variable of the value that the key does not have: `__b` in `'x = __a': 'y = __b'`. The replacer fails on it when it fixes.

The variables are valid names, so a template parses as code. That is why the rule does not run the transform to compare the result, as putout does. It skips a module with `match()`, a value that is a function, and a key that is not a string.

### ❌ Incorrect

```py
def replace():
    return {
        'x = __a': 'y = __b',
    }
```

### ✅ Correct

```py
def replace():
    return {
        'x = __a': 'y = __a',
    }
```

## convert-replace-with

> Use `replace_with(path, node)` instead of `path.replace_with(node)`: the function from `splin.operator` works in the same way for all plugins

### ❌ Incorrect

```py
def fix(path):
    path.replace_with(node)
```

### ✅ Correct

```py
def fix(path):
    replace_with(path, node)
```

## replace-test-message

> Use the kind of the call in the title of the test: `: report`, `: no transform with options` and so on

The rule looks at the title of the test, the segments split by `: `. When a segment names another kind than the call of the test, the rule replaces it.

### ❌ Incorrect

```py
@test('splin/convert-report-to-function: transform: xxx')
def _(t):
    t.report('xxx', 'message')
    t.end()
```

### ✅ Correct

```py
@test('splin/convert-report-to-function: report: xxx')
def _(t):
    t.report('xxx', 'message')
    t.end()
```

## convert-include-to-traverse

> Use `traverse` instead of `include`

`include()` lists node types, so when it returns a dict, it is a `traverse()`.

### ❌ Incorrect

```py
def include():
    return {'ClassDef': visit}
```

### ✅ Correct

```py
def traverse():
    return {'ClassDef': visit}
```

## convert-traverse-to-include

> Use `include` instead of `traverse`

The rule works on `def traverse(*, push)` in two cases.

When every entry of the dict is `push` or `lambda path: push(path)`, `include()` returns the keys.

When there is one visitor function with a guard, `include()` returns its key and the body of the visitor becomes `filter(path)`. The rule needs the call `push(path)` as the last statement and no other `push`. It changes `return` to `return False`, and the last `push(path)` to `return True`. It skips a visitor with `return value`, because `filter()` can not give a value back.

### ❌ Incorrect

```py
def traverse(*, push):
    def visit(path):
        if not isName(path.node.left):
            return
        push(path)

    return {'Assign': visit}
```

### ✅ Correct

```py
def include():
    return ['Assign']


def filter(path):
    if not isName(path.node.left):
        return False
    return True
```

## apply-insert-after

> Use `insert_after(path, node)` from `splin.operator`: the path has no `insert_after()` method. Import it when the file does not do it yet.

### ❌ Incorrect

```py
def fix(path):
    path.insert_after(node)
```

### ✅ Correct

```py
from splin.operator import insert_after


def fix(path):
    insert_after(path, node)
```

## add-test-args

> Add the `t` argument to a test when it uses `t`: tapify passes it to the function.

### ❌ Incorrect

```py
@test('sum')
def _():
    t.end()
```

### ✅ Correct

```py
@test('sum')
def _(t):
    t.end()
```

## apply-insert-before

> Use the `insert_before` operator.

### ❌ Incorrect

```py
path.insert_before(node)
```

### ✅ Correct

```py
insert_before(path, node)
```

## convert-replace-with-multiple

Put several statements in the place of one with the operator.

### ❌ Incorrect

```py
def fix(path):
    statements = path.parent.node.body
    index = statements.index(path.node)
    path.parent.node.body = [*statements[:index], *path.node.body.body, *statements[index + 1 :]]
```

### ✅ Correct

```py
def fix(path):
    replace_with_multiple(path, path.node.body.body)
```

## convert-to-no-transform-code

The test says that the code stays.

### ❌ Incorrect

```py
def _(t):
    t.transform_code('a()\n', 'a()\n')
    t.end()
```

### ✅ Correct

```py
def _(t):
    t.no_transform_code('a()\n')
    t.end()
```

## remove-useless-type-check-declaration

A checker of `splin.types` needs no copy. The rule `splin/declare` adds the import.

### ❌ Incorrect

```py
def _is_name(node):
    return type_of(node) == 'Name'


def isCall(node):
    return isCall(node)


def filter(path):
    return _is_name(path.node) and isCall(path.node)
```

### ✅ Correct

```py
def filter(path):
    return isName(path.node) and isCall(path.node)
```

## apply-camel-case

The checkers of `splin.types` are in camelCase, as in `@babel/types`

### ❌ Incorrect

```py
from splin.types import is_name

is_name(node)
```

### ✅ Correct

```py
from splin.types import isName

isName(node)
```

## apply-report

> `t.no_report()` takes no message

### ❌ Incorrect

```py
t.no_report('a', 'Use b')
t.no_report_after_transform('a', 'Use b')
t.no_transform('a', 'Use b')
```

### ✅ Correct

```py
t.no_report('a')
t.no_report_after_transform('a')
t.no_transform('a')
```

## check-declare

> The code of a declaration binds its name

### ❌ Incorrect

```py
def declare():
    return {
        'is_hello': 'def is_hello(): pass',
        'is_world': 'def is_hello(): pass',
    }
```

### ✅ Correct

```py
def declare():
    return {
        'is_hello': 'def is_hello(): pass',
        'is_world': 'def is_world(): pass',
    }
```

## declare-path-variable

> A guard that reads `path` must take it

### ❌ Incorrect

```py
def match():
    return {'a = __a': lambda variables: path.parent}
```

### ✅ Correct

```py
def match():
    return {'a = __a': lambda variables, path: path.parent}
```

## apply-name-to-is-identifier
> Use `value=` in 'isName()'

### ❌ Incorrect

```py
isName(node, 'push')
```

### ✅ Correct

```py
isName(node, value='push')
```

## apply-rename
> Use 'rename(path, old, new)' instead of 'path.scope.rename(old, new)'

### ❌ Incorrect

```py
path.scope.rename('a', 'b')
```

### ✅ Correct

```py
rename(path, 'a', 'b')
```
