# type-checker

`createTypeChecker` with the DSL of [@putout/operator-type-checker](https://github.com/coderaiser/putout/tree/master/packages/operator-type-checker#readme).

```py
from splin.operator import createTypeChecker

isSupported = createTypeChecker(
    [
        '-: parent -> !Call',
        ('-: node.args.length', '!=', 1),
        '+: node.args.0.value -> Name',
    ]
)
```

A type name is the name of a `libcst` node. `parentPath` is the same as `parent`.

## Coverage

Set `SPLIN_INSTRUMENT=1` and call `when_tests_ends()` from `splin.operator.type_checker.when_tests_ends` after the specs, in the same process.
