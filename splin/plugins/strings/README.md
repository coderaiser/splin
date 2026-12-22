# strings

## apply-f-string

Put the values in the string.

> F-strings provide a way to embed expressions inside string literals, using a minimal syntax.
>
> (c) [Formatted string literals](https://peps.python.org/pep-0498/)

### ❌ Incorrect

```py
a = 'hello {} and {}'.format(x, y.z)
b = "{{}} {}".format(x)
```

### ✅ Correct

```py
a = f'hello {x} and {y.z}'
b = f"{{}} {x}"
```

## apply-starts-with

Only for a value that is known to be a string.

> Return `True` if string starts with the `prefix`, otherwise return `False`.
>
> (c) [str.startswith](https://docs.python.org/3/library/stdtypes.html#str.startswith)

### ❌ Incorrect

```py
def f(s: str):
    a = s[:2] == 'ab'
    b = s[-2:] == 'cd'
    t = s.lower()
    return t[:1] != 'x'
```

### ✅ Correct

```py
def f(s: str):
    a = s.startswith('ab')
    b = s.endswith('cd')
    t = s.lower()
    return not t.startswith('x')
```

## apply-in

Only for a value that is known to be a string.

> The operators `in` and `not in` test for membership.
>
> (c) [Membership test operations](https://docs.python.org/3/reference/expressions.html#membership-test-operations)

### ❌ Incorrect

```py
s = 'hello'
a = s.find('l') != -1
b = s.find('z') == -1
c = s.find(s) >= 0
```

### ✅ Correct

```py
s = 'hello'
a = 'l' in s
b = 'z' not in s
c = s in s
```

## remove-useless-escape

A quote of the other kind needs no escape. An unknown escape keeps the backslash and warns, so it is written as two.

> all unrecognized escape sequences are left in the string unchanged
>
> (c) [Escape sequences](https://docs.python.org/3/reference/lexical_analysis.html#escape-sequences)

### ❌ Incorrect

```py
a = 'say \"hi\"'
b = "it\'s \n"
c = '\.py \\ \d'
```

### ✅ Correct

```py
a = 'say "hi"'
b = "it's \n"
c = '\\.py \\ \\d'
```

## apply-negative-index

A negative index counts from the end.

> If `i` or `j` is negative, the index is relative to the end of sequence `s`
>
> (c) [Sequence types](https://docs.python.org/3/library/stdtypes.html#common-sequence-operations)

### ❌ Incorrect

```py
a = items[len(items) - 1]
b = self.items[len(self.items) - 2]
```

### ✅ Correct

```py
a = items[-1]
b = self.items[-2]
```

`apply-f-string` also takes numbered and named fields, `%s` and `+` with `str()`:

```py
'{name}'.format(name=x)
'%s and %s' % (x, y)
'id: ' + str(x)
```

## remove-useless-f-string

A string without values needs no `f`.

### ❌ Incorrect

```py
a = f'abc'
b = rf"\d{{1}}"
```

### ✅ Correct

```py
a = 'abc'
b = r"\d{1}"
```
