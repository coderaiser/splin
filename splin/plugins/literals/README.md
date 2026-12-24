# literals

## apply-literal

A literal is shorter and does not look up a name.

> A list display is a possibly empty series of expressions enclosed in square brackets.
>
> (c) [Displays](https://docs.python.org/3/reference/expressions.html#list-displays)

### ❌ Incorrect

```py
a = list()
b = dict()
c = tuple()
```

### ✅ Correct

```py
a = []
b = {}
c = ()
```

## remove-useless-spread

A display is already a new container.

> A set display is a non-empty series of expressions enclosed in curly braces.
>
> (c) [Displays](https://docs.python.org/3/reference/expressions.html#set-displays)

### ❌ Incorrect

```py
a = list([x, y])
b = set([x])
c = dict({k: v})
d = tuple((x, y))
e = list([x for x in y if x])
```

### ✅ Correct

```py
a = [x, y]
b = {x}
c = {k: v}
d = (x, y)
e = [x for x in y if x]
```

## remove-duplicate-elements

> A set keeps one copy of each value

### ❌ Incorrect

```py
a = {1, 2, 1}
b = {'x', 'x', 'y'}
```

### ✅ Correct

```py
a = {1, 2}
b = {'x', 'y'}
```
