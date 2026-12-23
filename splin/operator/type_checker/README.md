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

`poe test` and `poe coverage` set `SPLIN_INSTRUMENT=1`. When a spec uses `splin.test`, `tapify` 0.4.0 calls `when_tests_ends` after the tests: a checker that no test reaches fails the run.
