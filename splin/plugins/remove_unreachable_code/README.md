# remove-unreachable-code

> Remove code after `return`, `raise`, `break` or `continue`. Code with `yield`, `global` or a binding that is read stays, because it changes the function even when it never runs.

### ❌ Incorrect

```py
return 1
call()
```

### ✅ Correct

```py
return 1
```
