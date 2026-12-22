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
