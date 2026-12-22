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
