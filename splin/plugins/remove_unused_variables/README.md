# remove-unused-variables

> Remove a local variable that the function never reads

The rule works on `name = value` in the body of a function, when `name` is not read anywhere in that function, nested functions included. A value that can not have effects (a string, a number, a name) goes away with the variable. Any other value stays as a statement: `value = compute()` becomes `compute()`. A body that stays empty gets `pass`.

The variable stays when:

- the function has `global` or `nonlocal` for it, `x += 1` for it, or `del` of it;
- the function calls `locals()`, `vars()`, `eval()` or `exec()`;
- the name starts with `_`, as `_unused` or `_`: it says that nobody reads it;
- the assignment is at the module level or in a class body;
- the target is a tuple, there are several targets (`a = b = 1`), or the target has an annotation;
- the assignment shares a line with another statement (`x = 1; run()`).

Unused imports and arguments are not touched.

## Example

### ❌ Incorrect

```py
def run():
    count = 1
    value = compute()
    return 2
```

### ✅ Correct

```py
def run():
    compute()
    return 2
```
