# type-checker

Rules for `createTypeChecker` of `splin.operator`. The plugin is off by default:

```toml
[rules]
"type-checker" = "on"
```

## add-missing-arrow

Add `->` before a type name.

### ❌ Incorrect

```py
createTypeChecker([
    '+: Name',
])
```

### ✅ Correct

```py
createTypeChecker([
    '+: -> Name',
])
```

## add-missing-colon

Add `:` after the sign.

### ❌ Incorrect

```py
createTypeChecker([
    ('- parent ->', isA),
])
```

### ✅ Correct

```py
createTypeChecker([
    ('-: parent ->', isA),
])
```

## add-missing-spaces

Add spaces around `->` and after `:`.

### ❌ Incorrect

```py
createTypeChecker([
    ('-:->!', isA),
])
```

### ✅ Correct

```py
createTypeChecker([
    ('-: -> !', isA),
])
```

## add-missing-tuples

Use tuples for all rules of a mixed type checker: tuples, DSL strings and functions must not be mixed.

### ❌ Incorrect

```py
createTypeChecker([
    '+: -> Name',
    isA,
])
```

### ✅ Correct

```py
createTypeChecker([
    ('+: -> Name',),
    ('+', isA),
])
```

## apply-boolean-operator

Use `-> +` and `-> -` instead of `bool` and `not_`.

### ❌ Incorrect

```py
createTypeChecker([
    ('-: node.value', bool),
])
```

### ✅ Correct

```py
createTypeChecker([
    '-: node.value -> +',
])
```

## apply-type-checker

Convert a function which only checks types to a type checker.

### ❌ Incorrect

```py
def _is_droppable(arg):
    return type_of(arg.value) in ('Float', 'Integer')
```

### ✅ Correct

```py
_is_droppable = createTypeChecker(
    [
        '+: value -> Float',
        '+: value -> Integer',
    ]
)
```

`isinstance()` with a node type of `ast`, `cst` or `libcst` is converted too.

### ❌ Incorrect

```py
def is_target(node):
    return isinstance(node.func, (ast.Name, ast.Attribute))
```

### ✅ Correct

```py
is_target = createTypeChecker(
    [
        '+: func -> Name',
        '+: func -> Attribute',
    ]
)
```

## check-if-success-possible

A type checker without a `+` route always fails. No autofix.

### ❌ Incorrect

```py
createTypeChecker([
    '-: -> Name',
])
```

## check-inline-function

Declare a function of a type checker outside of `createTypeChecker()`, with a name. No autofix.

### ❌ Incorrect

```py
createTypeChecker([
    ('-: path', lambda path, options: options['path'] not in (None, path)),
    '+: -> +',
])
```

### ✅ Correct

```py
def is_other_path(path, options):
    return options['path'] not in (None, path)


createTypeChecker([
    ('-: path', is_other_path),
    '+: -> +',
])
```

## check-type-passed

Report a type name that is not a `libcst` node. No autofix.

### ❌ Incorrect

```py
createTypeChecker([
    '+: -> Unknown',
])
```

## convert-if-to-checker

Convert a chain of `if` with `return` to a type checker.

### ❌ Incorrect

```py
def isSupported(path):
    if isCall(path.parent):
        return False

    return isName(path.node)
```

### ✅ Correct

```py
isSupported = createTypeChecker([
    '-: parent -> Call',
    '+: node -> Name',
])
```

## convert-lambda-to-checker

Use a selector instead of a `lambda`. In 🐊 it is `convert-arrow-to-checker`.

### ❌ Incorrect

```py
createTypeChecker([
    ('-', lambda path: not isA(path.node.args[0])),
])
```

### ✅ Correct

```py
createTypeChecker([
    ('-: node.args.0 -> !', isA),
])
```

## declare

Import `createTypeChecker`.

### ❌ Incorrect

```py
createTypeChecker([
    '+: -> Name',
])
```

### ✅ Correct

```py
from splin.operator import createTypeChecker

createTypeChecker([
    '+: -> Name',
])
```

## merge-tuples

Use a type name instead of a checker from `splin.types`.

### ❌ Incorrect

```py
createTypeChecker([
    ('+: parent ->', isCall),
])
```

### ✅ Correct

```py
createTypeChecker([
    '+: parent -> Call',
])
```

## remove-trailing-spaces

Remove spaces at the end.

### ❌ Incorrect

```py
createTypeChecker([
    '+: -> Name ',
])
```

### ✅ Correct

```py
createTypeChecker([
    '+: -> Name',
])
```

## remove-useless-arrow

Remove a second `->`, and `->` before a comparison.

### ❌ Incorrect

```py
createTypeChecker([
    ('-: node.a ->', '=', 1),
])
```

### ✅ Correct

```py
createTypeChecker([
    ('-: node.a', '=', 1),
])
```

## remove-useless-colon

Remove `:` without a selector.

### ❌ Incorrect

```py
createTypeChecker([
    ('+:', isA),
])
```

### ✅ Correct

```py
createTypeChecker([
    ('+', isA),
])
```

## remove-useless-not

Use `-` instead of `!+`.

### ❌ Incorrect

```py
createTypeChecker([
    '-: -> !+',
])
```

### ✅ Correct

```py
createTypeChecker([
    '-: -> -',
])
```

## remove-useless-path

A selector starts from `path`.

### ❌ Incorrect

```py
_is = createTypeChecker(['+: path.a -> +'])
_is(path)
```

### ✅ Correct

```py
_is = createTypeChecker(['+: a -> +'])
_is(path)
```

## remove-useless-spaces

Remove extra spaces.

### ❌ Incorrect

```py
createTypeChecker([
    '- : -> Name',
])
```

### ✅ Correct

```py
createTypeChecker([
    '-: -> Name',
])
```

## remove-useless-success

Invert the last fail route and remove `+ -> +`.

### ❌ Incorrect

```py
createTypeChecker([
    '-: -> !Name',
    '+: -> +',
])
```

### ✅ Correct

```py
createTypeChecker([
    '+: -> Name',
])
```

## remove-useless-tuples

Remove a tuple with one DSL string, when no other rule needs a tuple.

### ❌ Incorrect

```py
createTypeChecker([
    ('+: -> Name',),
])
```

### ✅ Correct

```py
createTypeChecker([
    '+: -> Name',
])
```

## reverse-comparison

Reverse a comparison instead of `!`.

### ❌ Incorrect

```py
createTypeChecker([
    ('-: node.a -> !', '<', 2),
])
```

### ✅ Correct

```py
createTypeChecker([
    ('-: node.a', '>=', 2),
])
```
