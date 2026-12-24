# conditions

## merge-if-statements

> Merge an `if` that only holds another `if`, with no `else`.

### ❌ Incorrect

```py
if a:
    if b:
        c()
```

### ✅ Correct

```py
if a and b:
    c()
```

## remove-useless-else

> `else` is not needed after `return`, `raise`, `break` or `continue`.

### ❌ Incorrect

```py
if a:
    return 1
else:
    b()
```

### ✅ Correct

```py
if a:
    return 1
b()
```

## merge-if-with-else

> Merge `if` and `elif` that have the same body.

### ❌ Incorrect

```py
if a:
    f()
elif b:
    f()
```

### ✅ Correct

```py
if a or b:
    f()
```

## simplify

> Remove equal branches, when the condition is a name.

### ❌ Incorrect

```py
if a:
    f()
else:
    f()
```

### ✅ Correct

```py
f()
```

## remove-constant

> Remove `if True` and `if False`. A block with `yield`, `global` or a local assignment stays.

### ❌ Incorrect

```py
if False:
    f()
else:
    g()
```

### ✅ Correct

```py
g()
```

## apply-comparison-order

> Put the value on the right side.

### ❌ Incorrect

```py
3 < b
```

### ✅ Correct

```py
b > 3
```

## remove-boolean

> Remove a comparison of a `bool` with `True` or `False`.

### ❌ Incorrect

```py
isinstance(x, int) == True
```

### ✅ Correct

```py
isinstance(x, int)
```

## remove-zero

> Use truthiness, when the value is known to be a container.

### ❌ Incorrect

```py
def f(xs: list):
    if len(xs) == 0:
        g()
```

### ✅ Correct

```py
def f(xs: list):
    if not xs:
        g()
```

## convert-equal-to-strict-equal

> Use `is` to compare with `None` in a condition. A query as `filter(a == None)` stays.

### ❌ Incorrect

```py
if a == None:
    f()
```

### ✅ Correct

```py
if a is None:
    f()
```

## apply-in

Use `in` when one value is compared with many literals.

> The operators `in` and `not in` test for membership.
>
> (c) [Membership test operations](https://docs.python.org/3/reference/expressions.html#membership-test-operations)

### ❌ Incorrect

```py
a = x == 1 or x == 2
if y.z == 'a' or y.z == 'b' or y.z == 'c':
    pass
```

### ✅ Correct

```py
a = x in (1, 2)
if y.z in ('a', 'b', 'c'):
    pass
```

## apply-chain-comparison

Chain two comparisons that share the middle value.

> Comparisons can be chained arbitrarily, e.g., `x < y <= z` is equivalent to `x < y and y <= z`, except that `y` is evaluated only once
>
> (c) [Comparisons](https://docs.python.org/3/reference/expressions.html#comparisons)

### ❌ Incorrect

```py
x = a < b and b <= c
y = a > 1 and 1 > c
```

### ✅ Correct

```py
x = a < b <= c
y = a > 1 > c
```

## merge-isinstance

One `isinstance()` can check many classes.

> Return `True` if the `object` argument is an instance of the `classinfo` argument
>
> (c) [isinstance() with a union type](https://docs.python.org/3/library/functions.html#isinstance)

### ❌ Incorrect

```py
a = isinstance(x, int) or isinstance(x, str)
b = isinstance(x.y, Node) or isinstance(x.y, ast.Name)
```

### ✅ Correct

```py
a = isinstance(x, int | str)
b = isinstance(x.y, Node | ast.Name)
```

## apply-match

Use `match` for three or more comparisons of one name with literals.

> This PEP provides the technical specification for the match statement.
>
> (c) [Structural pattern matching](https://peps.python.org/pep-0634/)

### ❌ Incorrect

```py
def f(command):
    # choose
    if command == 'start':
        start()
    elif command == 'stop':
        stop()
        log()
    elif command == 'wait':
        wait()
    else:
        help()


if a == 1:
    b()
elif a == 2:
    c()
elif a == 3:
    d()
```

### ✅ Correct

```py
def f(command):
    # choose
    match command:
        case 'start':
            start()
        case 'stop':
            stop()
            log()
        case 'wait':
            wait()
        case _:
            help()


match a:
    case 1:
        b()
    case 2:
        c()
    case 3:
        d()
```

## simplify-ternary

Say it without the condition.

> A conditional expression (sometimes called a "ternary operator") is an alternative to the if-else statement. As it is an expression, it returns a value and can appear as a sub-expression.
>
> (c) [Conditional expressions](https://docs.python.org/3/reference/expressions.html#conditional-expressions)

### ❌ Incorrect

```py
a = x if x else y
b = True if x > 1 else False
c = False if x.y else True
d = self.a if self.a else []
```

### ✅ Correct

```py
a = x or y
b = bool(x > 1)
c = not x.y
d = self.a or []
```

## remove-duplicate-case

A branch with the same condition is never reached.

> It selects exactly one of the suites by evaluating the expressions one by one until one is found to be true
>
> (c) [The if statement](https://docs.python.org/3/reference/compound_stmts.html#the-if-statement)

### ❌ Incorrect

```py
if a == 1:
    b()
elif a == 2:
    c()
elif a == 1:
    d()
else:
    e()

match x:
    case 1:
        b()
    case 2:
        c()
    case 1:
        d()
```

### ✅ Correct

```py
if a == 1:
    b()
elif a == 2:
    c()
else:
    e()

match x:
    case 1:
        b()
    case 2:
        c()
```

## remove-empty

A branch with only `pass` does nothing.

> `pass` is a null operation --- when it is executed, nothing happens.
>
> (c) [The pass statement](https://docs.python.org/3/reference/simple_stmts.html#the-pass-statement)

### ❌ Incorrect

```py
if a:
    pass
if b == 1:
    c()
else:
    pass
```

### ✅ Correct

```py
if b == 1:
    c()
```

## apply-min-max

Bound a value with `min()` or `max()`.

> Return the smallest item in an iterable or the smallest of two or more arguments.
>
> (c) [min](https://docs.python.org/3/library/functions.html#min)

### ❌ Incorrect

```py
if a > limit:
    a = limit

if a < 0:
    a = 0

if top < size:
    size = top
```

### ✅ Correct

```py
a = min(a, limit)

a = max(a, 0)

size = min(size, top)
```

## remove-useless-operand

As in `putout/remove-useless-operand`. Only for a literal, so a list is not changed in place.

### ❌ Incorrect

```py
def f(a):
    a = a + 1
    a = a - 1.5
    a = a * 2
    a = a + 'x'
    return a
```

### ✅ Correct

```py
def f(a):
    a += 1
    a -= 1.5
    a *= 2
    a += 'x'
    return a
```

## apply-early-return

As in `putout/conditions/apply-early-return`.

### ❌ Incorrect

```py
def f(a):
    if a:
        x()
    else:
        # why
        y()
        z()
```

### ✅ Correct

```py
def f(a):
    if a:
        x()
        return

    # why
    y()
    z()
```

## reverse-condition

> Swap the branches of `if not x: ... else: ...`

### ❌ Incorrect

```py
if not a:
    f()
else:
    g()
```

### ✅ Correct

```py
if a:
    g()
else:
    f()
```

## evaluate

> A local name that is always `True` or `False` is not a condition

### ❌ Incorrect

```py
def f():
    a = True
    b = False
    if a:
        g()
    if b:
        g()
    else:
        h()
    if b:
        g()
```

### ✅ Correct

```py
def f():
    a = True
    b = False
    g()
    h()
```

## convert-comparison-to-boolean

> Compute a comparison of two literals

### ❌ Incorrect

```py
a = 2 < 3
b = 'x' == 'y'
c = 1.5 >= 1
```

### ✅ Correct

```py
a = True
b = False
c = True
```

## remove-same-values-condition

> After `if a != b: return`, the test `a == b` is always true

### ❌ Incorrect

```py
def f(a, b, items):
    for x in items:
        if x != a:
            continue
        c = 1
        if x == a:
            g()


def k(a, b):
    if a is not b:
        return
    h()
    if a is b:
        g()
```

### ✅ Correct

```py
def f(a, b, items):
    for x in items:
        if x != a:
            continue
        c = 1
        g()


def k(a, b):
    if a is not b:
        return
    h()
    g()
```

## remove-useless-loop-condition

> The first `if not x: break` of `while x:` can never run

### ❌ Incorrect

```py
while item := get():
    if not item:
        break
    use(item)

while item:
    if not item:
        break
```

### ✅ Correct

```py
while item := get():
    use(item)

while item:
    pass
```
