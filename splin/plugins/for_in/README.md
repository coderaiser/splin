# for-in

## remove-useless-variables

> Unpack in the `for` itself

The rule works when the first line of the loop unpacks the loop variable, and nothing else reads or changes it.

### ❌ Incorrect

```py
for a in b:
    c, d = a
    f(c, d)
```

### ✅ Correct

```py
for c, d in b:
    f(c, d)
```

## for-entries

> Use `enumerate()` when the loop needs the index and the item.

### ❌ Incorrect

```py
for i in range(len(xs)):
    x = xs[i]
    f(i, x)
```

### ✅ Correct

```py
for i, x in enumerate(xs):
    f(i, x)
```

## for-length

> Loop over the items, not over the indexes.

### ❌ Incorrect

```py
for i in range(len(xs)):
    x = xs[i]
    f(x)
```

### ✅ Correct

```py
for x in xs:
    f(x)
```

## for-n

> The same, when a variable holds the length.

### ❌ Incorrect

```py
n = len(xs)
for i in range(n):
    x = xs[i]
    f(x)
```

### ✅ Correct

```py
for x in xs:
    f(x)
```

## from-while

> Use `for` instead of a `while` with a counter.

### ❌ Incorrect

```py
i = 0
while i < len(xs):
    x = xs[i]
    f(x)
    i += 1
```

### ✅ Correct

```py
for x in xs:
    f(x)
```

## remove-useless

> Remove a loop over one item. A loop with `break`, `continue` or `else` stays.

### ❌ Incorrect

```py
for a in ['hello']:
    print(a)
```

### ✅ Correct

```py
a = 'hello'
print(a)
```

## remove-useless-array-from

> Remove `list()` around the name that the loop does not use.

### ❌ Incorrect

```py
for x in list(ys):
    f(x)
```

### ✅ Correct

```py
for x in ys:
    f(x)
```

## apply-unpacking

> Use `*` and `**` in a comprehension instead of a second `for`.

See [PEP 798](https://peps.python.org/pep-0798/) and [unpacking in comprehensions](https://docs.python.org/3.15/whatsnew/3.15.html).

### ❌ Incorrect

```py
flat = [x for row in rows for x in row]
merged = {k: v for d in ds for k, v in d.items()}
```

### ✅ Correct

```py
flat = [*row for row in rows]
merged = {**d for d in ds}
```

## apply-comprehension

> Build the list with a comprehension. Only inside a function.

See [List comprehensions](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions).

### ❌ Incorrect

```py
def f(xs):
    # squares
    result = []
    for x in xs:
        result.append(x * x)

    odd = []
    for y in xs:
        if y % 2:
            odd.append(y)

    return result, odd
```

### ✅ Correct

```py
def f(xs):
    # squares
    result = [x * x for x in xs]

    odd = [y for y in xs if y % 2]

    return result, odd
```

## apply-zip

> Loop over two lists together. `strict=True` raises when the lengths differ.

See [zip() with strict](https://peps.python.org/pep-0618/).

### ❌ Incorrect

```py
def f(xs, ys):
    for i in range(len(xs)):
        x = xs[i]
        y = ys[i]
        g(x, y)
```

### ✅ Correct

```py
def f(xs, ys):
    for x, y in zip(xs, ys, strict=True):
        g(x, y)
```

## remove-useless-keys

> A loop over a dict gives its keys.

See [Dictionary view objects](https://docs.python.org/3/library/stdtypes.html#dictionary-view-objects).

### ❌ Incorrect

```py
for k in d.keys():
    g(k)

a = [k for k in self.d.keys()]
```

### ✅ Correct

```py
for k in d:
    g(k)

a = [k for k in self.d]
```

## remove-useless-comprehension

> Pass the iterable to `list()` or `set()`.

See [list](https://docs.python.org/3/library/stdtypes.html#list).

### ❌ Incorrect

```py
a = [x for x in xs]
b = {y for y in f()}
```

### ✅ Correct

```py
a = list(xs)
b = set(f())
```

## apply-sorted

> `sorted()` makes the list and sorts it.

See [sorted](https://docs.python.org/3/howto/sorting.html).

### ❌ Incorrect

```py
a = list(x)
a.sort()

b = list(y)
b.sort(key=len, reverse=True)
```

### ✅ Correct

```py
a = sorted(x)

b = sorted(y, key=len, reverse=True)
```

## apply-sum

> Add up with `sum()`. Only inside a function.

See [sum](https://docs.python.org/3/library/functions.html#sum).

### ❌ Incorrect

```py
def f(xs):
    total = 0
    for x in xs:
        total += x.size

    count = 0
    for x in xs:
        if x:
            count += 1
    return total, count
```

### ✅ Correct

```py
def f(xs):
    total = sum(x.size for x in xs)

    count = sum(1 for x in xs if x)
    return total, count
```
