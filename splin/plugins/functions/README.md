# functions

## remove-useless-lambda

Pass the builtin itself.

> Lambda expressions (sometimes called lambda forms) are used to create anonymous functions.
>
> (c) [Lambdas](https://docs.python.org/3/reference/expressions.html#lambda)

### ❌ Incorrect

```py
a = map(lambda x: str(x), xs)
b = sorted(xs, key=lambda x: len(x))
```

### ✅ Correct

```py
a = map(str, xs)
b = sorted(xs, key=len)
```
