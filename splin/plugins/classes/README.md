# classes

## apply-super

> `super()` knows the class and the instance.

See [New super](https://peps.python.org/pep-3135/).

### ❌ Incorrect

```py
class A(B):
    def f(self):
        super(A, self).f()

    @classmethod
    def g(cls):
        return super(A, cls).g()
```

### ✅ Correct

```py
class A(B):
    def f(self):
        super().f()

    @classmethod
    def g(cls):
        return super().g()
```

## remove-useless-object

> Every class is a subclass of `object`.

See [New-style classes](https://docs.python.org/3/glossary.html#term-new-style-class).

### ❌ Incorrect

```py
class A(object):
    pass


class B(C, object):
    pass
```

### ✅ Correct

```py
class A:
    pass


class B(C):
    pass
```

## remove-useless-constructor

> Remove an `__init__` that only calls the parent with the same arguments.

See [object.__init__](https://docs.python.org/3/reference/datamodel.html#object.__init__).

### ❌ Incorrect

```py
class A(B):
    def __init__(self, a, b):
        super().__init__(a, b)


class C(B):
    x = 1

    def __init__(self):
        super().__init__()
```

### ✅ Correct

```py
class A(B):
    pass


class C(B):
    x = 1
```

## apply-dot-notation

> A constant name needs no `getattr()`.

See [getattr](https://docs.python.org/3/library/functions.html#getattr).

### ❌ Incorrect

```py
a = getattr(x, 'name')
b = getattr(self.x, 'y')
```

### ✅ Correct

```py
a = x.name
b = self.x.y
```

## apply-str-enum

> `str()` of a `StrEnum` member gives its value, not `A.X`, so check the code that relies on it.

See [StrEnum](https://docs.python.org/3/library/enum.html#enum.StrEnum).

### ❌ Incorrect

```py
from enum import Enum


class A(str, Enum):
    X = 'x'


class B(str, Enum):
    Y = 'y'
```

### ✅ Correct

```py
from enum import Enum
from enum import StrEnum


class A(StrEnum):
    X = 'x'


class B(StrEnum):
    Y = 'y'
```
